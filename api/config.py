"""
إعدادات التطبيق
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """الإعدادات الأساسية"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # إعدادات Flask
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    DEBUG = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    HOST = os.getenv('FLASK_HOST', '127.0.0.1')
    PORT = int(os.getenv('FLASK_PORT', 5000))
    
    # إعدادات النموذج
    MODEL_PATH = os.getenv('MODEL_PATH', 'models/best_gold_model.keras')
    SCALER_X_PATH = os.getenv('SCALER_X_PATH', 'models/scaler_X.pkl')
    SCALER_Y_PATH = os.getenv('SCALER_Y_PATH', 'models/scaler_y.pkl')
    TIME_STEPS = int(os.getenv('TIME_STEPS', 10))
    NUM_FEATURES = int(os.getenv('NUM_FEATURES', 18))
    
    # إعدادات API الخارجية
    EXCHANGE_RATE_API_URL = os.getenv('EXCHANGE_RATE_API_URL', 'https://api.exchangerate-api.com/v4/latest/USD')
    YER_EXCHANGE_RATE = float(os.getenv('YER_EXCHANGE_RATE', 560))
    
    # إعدادات Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'logs/app.log')
    
    # إعدادات Rate Limiting
    RATE_LIMIT_PER_MINUTE = int(os.getenv('RATE_LIMIT_PER_MINUTE', 10))

class DevelopmentConfig(Config):
    """إعدادات التطوير"""
    DEBUG = True
    LOG_LEVEL = 'DEBUG'

class ProductionConfig(Config):
    """إعدادات الإنتاج"""
    DEBUG = False
    HOST = '127.0.0.1'
    LOG_LEVEL = 'WARNING'
    RATE_LIMIT_PER_MINUTE = 5

class TestingConfig(Config):
    """إعدادات الاختبار"""
    TESTING = True
    DEBUG = True

# قاموس الإعدادات
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}