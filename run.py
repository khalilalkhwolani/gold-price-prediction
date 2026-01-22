#!/usr/bin/env python3
"""
نقطة دخول سريعة لتشغيل التطبيق
Quick entry point to run the application
"""

import os
import sys
from pathlib import Path

# إضافة مجلد api إلى المسار
api_path = Path(__file__).parent / "api"
sys.path.insert(0, str(api_path))

# تغيير مجلد العمل إلى api
os.chdir(api_path)

if __name__ == "__main__":
    try:
        from app import app, logger
        
        # قراءة الإعدادات من متغيرات البيئة
        host = os.getenv('FLASK_HOST', '127.0.0.1')
        port = int(os.getenv('FLASK_PORT', 5000))
        debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
        
        logger.info(f"🚀 بدء تشغيل التطبيق على {host}:{port}")
        logger.info(f"🔧 وضع التطوير: {'مفعل' if debug else 'معطل'}")
        
        app.run(host=host, port=port, debug=debug)
        
    except ImportError as e:
        print(f"❌ خطأ في استيراد التطبيق: {e}")
        print("تأكد من تثبيت جميع المتطلبات: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ خطأ في تشغيل التطبيق: {e}")
        sys.exit(1)