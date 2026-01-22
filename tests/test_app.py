"""
اختبارات التطبيق الأساسية
"""
import pytest
import json
import sys
import os

# إضافة مسار api إلى sys.path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'api'))

from app import app, validate_prediction_request, calculate_gold_prices

@pytest.fixture
def client():
    """إنشاء عميل اختبار Flask"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    """اختبار نقطة فحص الصحة"""
    response = client.get('/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'status' in data
    assert 'timestamp' in data

def test_home_endpoint(client):
    """اختبار الصفحة الرئيسية"""
    response = client.get('/')
    assert response.status_code == 200

def test_validate_prediction_request():
    """اختبار دالة التحقق من طلب التنبؤ"""
    # اختبار بيانات صحيحة
    valid_data = {'days': 5}
    result = validate_prediction_request(valid_data)
    assert result == 5
    
    # اختبار بيانات فارغة
    with pytest.raises(ValueError, match="لم يتم إرسال بيانات في الطلب"):
        validate_prediction_request(None)
    
    # اختبار عدم وجود حقل days
    with pytest.raises(ValueError, match="حقل 'days' مطلوب"):
        validate_prediction_request({})
    
    # اختبار قيمة خارج النطاق
    with pytest.raises(ValueError, match="عدد الأيام يجب أن يكون بين 1 و 30"):
        validate_prediction_request({'days': 35})

def test_calculate_gold_prices():
    """اختبار دالة حساب أسعار الذهب"""
    predicted_price = 2000.0  # دولار للأونصة
    exchange_rates = {'USD_SAR': 3.75, 'USD_YER': 560}
    
    result = calculate_gold_prices(predicted_price, exchange_rates)
    
    # التحقق من وجود المفاتيح المطلوبة
    assert 'karats_sar' in result
    assert 'karats_yer' in result
    assert 'gold_pound_sar' in result
    assert 'gold_pound_yer' in result
    
    # التحقق من وجود العيارات
    for karat in ['24', '22', '21', '18']:
        assert karat in result['karats_sar']
        assert karat in result['karats_yer']
    
    # التحقق من أن الأسعار موجبة
    assert all(price > 0 for price in result['karats_sar'].values())
    assert all(price > 0 for price in result['karats_yer'].values())
    assert result['gold_pound_sar'] > 0
    assert result['gold_pound_yer'] > 0

def test_predict_endpoint_validation(client):
    """اختبار التحقق من صحة البيانات في نقطة التنبؤ"""
    # اختبار بدون بيانات
    response = client.post('/predict', 
                          data=json.dumps({}),
                          content_type='application/json')
    assert response.status_code == 400
    
    # اختبار بقيمة خارج النطاق
    response = client.post('/predict', 
                          data=json.dumps({'days': 50}),
                          content_type='application/json')
    assert response.status_code == 400

def test_rate_limiting(client):
    """اختبار محدد معدل الطلبات"""
    # إرسال عدة طلبات متتالية
    for i in range(12):  # أكثر من الحد المسموح (10)
        response = client.post('/predict', 
                              data=json.dumps({'days': 1}),
                              content_type='application/json')
        if i >= 10:  # بعد تجاوز الحد
            assert response.status_code == 429
            break

def test_404_handler(client):
    """اختبار معالج خطأ 404"""
    response = client.get('/nonexistent-page')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert 'error' in data