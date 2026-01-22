"""
إعدادات pytest
"""
import pytest
import os
import sys

# إضافة مسار المشروع إلى sys.path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(project_root, 'api'))

@pytest.fixture(scope="session", autouse=True)
def setup_test_environment():
    """إعداد بيئة الاختبار"""
    # تعيين متغيرات البيئة للاختبار
    os.environ['FLASK_ENV'] = 'testing'
    os.environ['LOG_LEVEL'] = 'ERROR'  # تقليل مستوى التسجيل أثناء الاختبار
    
    yield
    
    # تنظيف بعد الاختبارات
    pass