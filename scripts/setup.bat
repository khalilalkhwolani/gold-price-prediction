@echo off
REM سكريپت إعداد المشروع لـ Windows
REM Setup script for Gold Price Prediction System (Windows)

echo 🚀 بدء إعداد نظام التنبؤ بأسعار الذهب...

REM التحقق من وجود Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python غير مثبت. يرجى تثبيت Python 3.8 أو أحدث.
    pause
    exit /b 1
)

echo ✅ Python متوفر

REM إنشاء البيئة الافتراضية
echo 📦 إنشاء البيئة الافتراضية...
python -m venv venv

REM تفعيل البيئة الافتراضية
echo 🔧 تفعيل البيئة الافتراضية...
call venv\Scripts\activate.bat

REM ترقية pip
echo ⬆️ ترقية pip...
python -m pip install --upgrade pip

REM تثبيت المتطلبات
echo 📚 تثبيت المتطلبات...
pip install -r requirements.txt

REM تثبيت متطلبات التطوير إذا تم تمرير المعامل --dev
if "%1"=="--dev" (
    echo 🛠️ تثبيت متطلبات التطوير...
    pip install -r requirements-dev.txt
    
    echo 🪝 إعداد pre-commit hooks...
    pre-commit install
)

REM إنشاء ملف البيئة
if not exist .env (
    echo ⚙️ إنشاء ملف البيئة...
    copy .env.example .env
    echo 📝 تم إنشاء ملف .env - يرجى تحديث القيم حسب الحاجة
)

REM إنشاء مجلد logs
echo 📁 إنشاء مجلد السجلات...
if not exist logs mkdir logs

REM التحقق من وجود النماذج
if not exist "api\models\best_gold_model.keras" (
    echo ⚠️ تحذير: ملفات النماذج غير موجودة في api\models\
    echo    تأكد من وجود الملفات التالية:
    echo    - best_gold_model.keras
    echo    - scaler_X.pkl
    echo    - scaler_y.pkl
)

echo.
echo 🎉 تم إعداد المشروع بنجاح!
echo.
echo الخطوات التالية:
echo 1. تفعيل البيئة الافتراضية: venv\Scripts\activate
echo 2. تحديث ملف .env حسب الحاجة
echo 3. تشغيل التطبيق: cd api ^&^& python app.py
echo 4. فتح المتصفح على: http://localhost:5000
echo.
echo للمساعدة: make help
pause