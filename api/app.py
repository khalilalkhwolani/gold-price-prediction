# --- 1. استيراد المكتبات ---
from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import numpy as np
import tensorflow as tf
import joblib
import pandas as pd
import yfinance as yf
import requests
import logging
import os
from datetime import datetime
from functools import wraps
import time
from dotenv import load_dotenv

# تحميل متغيرات البيئة
load_dotenv()

# --- 2. إعداد نظام Logging ---
def setup_logging():
    """إعداد نظام تسجيل الأحداث"""
    log_dir = 'logs'
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    log_level = os.getenv('LOG_LEVEL', 'INFO')
    log_file = os.getenv('LOG_FILE', 'logs/app.log')
    
    logging.basicConfig(
        level=getattr(logging, log_level),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

logger = setup_logging()

# --- 3. تهيئة التطبيق وتفعيل CORS ---
app = Flask(__name__)
CORS(app)

# إعداد التطبيق من متغيرات البيئة
app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'

# --- 4. Rate Limiting Decorator ---
request_times = {}

def rate_limit(max_requests=10, window=60):
    """محدد معدل الطلبات"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            client_ip = request.remote_addr
            current_time = time.time()
            
            if client_ip not in request_times:
                request_times[client_ip] = []
            
            # تنظيف الطلبات القديمة
            request_times[client_ip] = [
                req_time for req_time in request_times[client_ip]
                if current_time - req_time < window
            ]
            
            if len(request_times[client_ip]) >= max_requests:
                logger.warning(f"Rate limit exceeded for IP: {client_ip}")
                return jsonify({
                    "error": "تم تجاوز الحد المسموح من الطلبات. حاول مرة أخرى لاحقاً.",
                    "retry_after": window
                }), 429
            
            request_times[client_ip].append(current_time)
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# --- 5. تحميل النموذج والمكونات ---
class ModelManager:
    """مدير النماذج والمكونات"""
    def __init__(self):
        self.model = None
        self.scaler_X = None
        self.scaler_y = None
        self.TIME_STEPS = int(os.getenv('TIME_STEPS', 10))
        self.NUM_FEATURES = int(os.getenv('NUM_FEATURES', 18))
        self.load_components()
    
    def load_components(self):
        """تحميل النموذج والمكونات"""
        try:
            model_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models')
            model_path = os.getenv('MODEL_PATH', os.path.join(model_dir, 'best_gold_model.keras'))
            scaler_x_path = os.getenv('SCALER_X_PATH', os.path.join(model_dir, 'scaler_X.pkl'))
            scaler_y_path = os.getenv('SCALER_Y_PATH', os.path.join(model_dir, 'scaler_y.pkl'))
            
            self.model = tf.keras.models.load_model(model_path)
            self.scaler_X = joblib.load(scaler_x_path)
            self.scaler_y = joblib.load(scaler_y_path)
            
            logger.info("✅ النموذج والمكونات تم تحميلها بنجاح.")
        except Exception as e:
            logger.error(f"❌ خطأ في تحميل النموذج أو المكونات: {e}")
            raise

model_manager = ModelManager()

# --- 6. دالة جلب بيانات الذهب (محسنة) ---
def get_latest_gold_data_sequence(time_steps=10):
    """جلب وتجهيز أحدث بيانات الذهب"""
    try:
        logger.info("🔄 جاري جلب أحدث بيانات الذهب من Yahoo Finance...")
        gold_data = yf.download("GC=F", period="60d", interval="1d")
        
        if len(gold_data) < time_steps + 10:
            raise ValueError("لا توجد بيانات كافية من المصدر.")
        
        logger.info("✅ تم جلب البيانات.")
        data = gold_data.copy()
        
        # هندسة الميزات
        feature_engineering_steps = [
            ('Close_lag_1', lambda df: df['Close'].shift(1)),
            ('Close_roll_max_10', lambda df: df['Close'].shift(1).rolling(window=10).max()),
            ('Close_roll_min_10', lambda df: df['Close'].shift(1).rolling(window=10).min()),
            ('Close_lag_2', lambda df: df['Close'].shift(2)),
            ('Close_roll_mean_10', lambda df: df['Close'].shift(1).rolling(window=10).mean()),
            ('Close_lag_3', lambda df: df['Close'].shift(3)),
            ('Close_lag_5', lambda df: df['Close'].shift(5)),
            ('Close_lag_10', lambda df: df['Close'].shift(10)),
            ('Close_lag_20', lambda df: df['Close'].shift(20)),
            ('Close_roll_std_10', lambda df: df['Close'].shift(1).rolling(window=10).std()),
            ('Close_diff20', lambda df: df['Close'].diff(20)),
            ('Close_diff10', lambda df: df['Close'].diff(10)),
            ('Close_diff5', lambda df: df['Close'].diff(5)),
            ('Close_diff', lambda df: df['Close'].diff(1))
        ]
        
        for feature_name, feature_func in feature_engineering_steps:
            data[feature_name] = feature_func(data)
        
        feature_columns = [
            'High', 'Low', 'Open', 'Close_lag_1', 'Close_roll_max_10',
            'Close_roll_min_10', 'Close_lag_2', 'Close_roll_mean_10', 'Close_lag_3',
            'Close_lag_5', 'Close_lag_10', 'Close_lag_20', 'Close_roll_std_10',
            'Close_diff20', 'Close_diff10', 'Close_diff5', 'Close_diff', 'Volume'
        ]
        
        data.dropna(inplace=True)
        final_sequence_df = data[feature_columns].tail(time_steps)
        
        if len(final_sequence_df) < time_steps:
            raise ValueError("بيانات غير كافية بعد المعالجة.")
        
        logger.info(f"✅ تم تجهيز تسلسل آخر {time_steps} يوم.")
        return final_sequence_df.values
        
    except Exception as e:
        logger.error(f"❌ خطأ في جلب بيانات الذهب: {e}")
        raise

# --- 7. دالة جلب أسعار الصرف (محسنة) ---
def get_exchange_rates():
    """جلب أسعار الصرف مع معالجة محسنة للأخطاء"""
    try:
        logger.info("🔄 جاري جلب أسعار الصرف...")
        api_url = os.getenv('EXCHANGE_RATE_API_URL', 'https://api.exchangerate-api.com/v4/latest/USD')
        
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        rates = response.json()['rates']
        
        yer_rate_market = float(os.getenv('YER_EXCHANGE_RATE', 560))
        
        exchange_info = {
            "USD_SAR": rates.get('SAR', 3.75),
            "USD_YER": yer_rate_market
        }
        
        logger.info(f"✅ أسعار الصرف المستخدمة: {exchange_info}")
        return exchange_info
        
    except requests.RequestException as e:
        logger.warning(f"⚠️ فشل جلب أسعار الصرف من API: {e}")
        fallback_rates = {"USD_SAR": 3.75, "USD_YER": 560}
        logger.info(f"📌 استخدام أسعار احتياطية: {fallback_rates}")
        return fallback_rates
    except Exception as e:
        logger.error(f"❌ خطأ غير متوقع في جلب أسعار الصرف: {e}")
        return {"USD_SAR": 3.75, "USD_YER": 560}

# --- 8. دالة التحقق من صحة المدخلات ---
def validate_prediction_request(data):
    """التحقق من صحة طلب التنبؤ"""
    if not data:
        raise ValueError("لم يتم إرسال بيانات في الطلب")
    
    days = data.get('days')
    if days is None:
        raise ValueError("حقل 'days' مطلوب")
    
    if not isinstance(days, int):
        try:
            days = int(days)
        except (ValueError, TypeError):
            raise ValueError("حقل 'days' يجب أن يكون رقم صحيح")
    
    if not (1 <= days <= 30):
        raise ValueError("عدد الأيام يجب أن يكون بين 1 و 30")
    
    return days

# --- 9. دالة حساب الأسعار ---
def calculate_gold_prices(predicted_price_ounce_usd, exchange_rates):
    """حساب أسعار الذهب بالعيارات والعملات المختلفة"""
    try:
        OUNCE_TO_GRAM = 31.1035
        price_gram_24_usd = predicted_price_ounce_usd / OUNCE_TO_GRAM
        
        # حساب أسعار العيارات المختلفة بالدولار
        karats = {
            "24": price_gram_24_usd,
            "22": price_gram_24_usd * (22 / 24),
            "21": price_gram_24_usd * (21 / 24),
            "18": price_gram_24_usd * (18 / 24),
        }
        
        # حساب سعر الجنيه الذهب (يزن 8 جرامات من عيار 21)
        gold_pound_price_usd = karats["21"] * 8
        
        return {
            "karats_sar": {k: v * exchange_rates['USD_SAR'] for k, v in karats.items()},
            "karats_yer": {k: v * exchange_rates['USD_YER'] for k, v in karats.items()},
            "gold_pound_sar": gold_pound_price_usd * exchange_rates['USD_SAR'],
            "gold_pound_yer": gold_pound_price_usd * exchange_rates['USD_YER'],
        }
    except Exception as e:
        logger.error(f"❌ خطأ في حساب الأسعار: {e}")
        raise

# --- 10. نقاط النهاية ---
@app.route('/')
def home():
    """الصفحة الرئيسية"""
    try:
        return render_template('index.html')
    except Exception as e:
        logger.error(f"❌ خطأ في تحميل الصفحة الرئيسية: {e}")
        return jsonify({"error": "خطأ في تحميل الصفحة"}), 500

@app.route('/health')
def health_check():
    """فحص صحة النظام"""
    try:
        status = {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "model_loaded": model_manager.model is not None,
            "scalers_loaded": all([
                model_manager.scaler_X is not None,
                model_manager.scaler_y is not None
            ])
        }
        return jsonify(status)
    except Exception as e:
        logger.error(f"❌ خطأ في فحص الصحة: {e}")
        return jsonify({"status": "unhealthy", "error": str(e)}), 500
@app.route('/predict', methods=['POST'])
@rate_limit(max_requests=int(os.getenv('RATE_LIMIT_PER_MINUTE', 10)))
def predict():
    """نقطة النهاية الرئيسية للتنبؤ"""
    if model_manager.model is None:
        logger.error("❌ النموذج غير محمل")
        return jsonify({"error": "النموذج غير متاح حالياً"}), 500
    
    try:
        # التحقق من صحة الطلب
        request_data = request.get_json()
        future_steps = validate_prediction_request(request_data)
        
        logger.info(f"🔮 بدء التنبؤ لـ {future_steps} أيام من IP: {request.remote_addr}")
        
        # جلب البيانات والأسعار
        exchange_rates = get_exchange_rates()
        initial_sequence = get_latest_gold_data_sequence(model_manager.TIME_STEPS)
        current_sequence_scaled = model_manager.scaler_X.transform(initial_sequence)
        
        future_predictions_detailed = []
        
        logger.info(f"🔮 بدء حلقة التنبؤ لـ {future_steps} أيام...")

        for i in range(future_steps):
            try:
                # التنبؤ
                input_reshaped = current_sequence_scaled.reshape(1, model_manager.TIME_STEPS, model_manager.NUM_FEATURES)
                prediction_scaled = model_manager.model.predict(input_reshaped, verbose=0)
                predicted_price_ounce_usd = float(model_manager.scaler_y.inverse_transform(prediction_scaled)[0][0])
                
                # حساب الأسعار
                prices = calculate_gold_prices(predicted_price_ounce_usd, exchange_rates)
                
                # تجميع البيانات
                day_prediction = {
                    "day": f"اليوم +{i+1}",
                    "price_ounce_usd": predicted_price_ounce_usd,
                    **prices
                }
                future_predictions_detailed.append(day_prediction)
                
                # تحديث التسلسل للخطوة التالية
                new_day_features = initial_sequence[-1].copy()
                new_day_features[0] = predicted_price_ounce_usd  # High
                new_day_features[1] = predicted_price_ounce_usd  # Low
                new_day_features[2] = predicted_price_ounce_usd  # Open
                
                initial_sequence = np.vstack([initial_sequence[1:], new_day_features])
                current_sequence_scaled = model_manager.scaler_X.transform(initial_sequence)
                
                logger.debug(f"    التنبؤ لليوم {i+1}/{future_steps} مكتمل.")
                
            except Exception as e:
                logger.error(f"❌ خطأ في التنبؤ لليوم {i+1}: {e}")
                raise

        logger.info(f"✅ اكتمل التنبؤ لـ {future_steps} أيام بنجاح")
        
        return jsonify({
            "status": "success",
            "predictions": future_predictions_detailed,
            "metadata": {
                "timestamp": datetime.now().isoformat(),
                "days_predicted": future_steps,
                "exchange_rates_used": exchange_rates
            }
        })

    except ValueError as e:
        logger.warning(f"⚠️ خطأ في التحقق من البيانات: {e}")
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        logger.error(f"❌ خطأ غير متوقع في التنبؤ: {e}")
        return jsonify({"error": "حدث خطأ في النظام. حاول مرة أخرى لاحقاً."}), 500

# --- 11. معالج الأخطاء العام ---
@app.errorhandler(404)
def not_found(error):
    """معالج خطأ 404"""
    return jsonify({"error": "الصفحة المطلوبة غير موجودة"}), 404

@app.errorhandler(500)
def internal_error(error):
    """معالج خطأ 500"""
    logger.error(f"خطأ داخلي في الخادم: {error}")
    return jsonify({"error": "خطأ داخلي في الخادم"}), 500

@app.errorhandler(429)
def rate_limit_handler(error):
    """معالج تجاوز حد الطلبات"""
    return jsonify({
        "error": "تم تجاوز الحد المسموح من الطلبات",
        "message": "حاول مرة أخرى بعد دقيقة"
    }), 429

# --- 12. تشغيل الخادم ---
if __name__ == '__main__':
    host = os.getenv('FLASK_HOST', '127.0.0.1')
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    logger.info(f"🚀 بدء تشغيل الخادم على {host}:{port}")
    logger.info(f"🔧 وضع التطوير: {'مفعل' if debug else 'معطل'}")
    
    app.run(host=host, port=port, debug=debug)
