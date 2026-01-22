#!/bin/bash

# سكريبت إعداد المشروع
# Setup script for Gold Price Prediction System

set -e

echo "🚀 بدء إعداد نظام التنبؤ بأسعار الذهب..."

# التحقق من وجود Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 غير مثبت. يرجى تثبيت Python 3.8 أو أحدث."
    exit 1
fi

# التحقق من إصدار Python
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
REQUIRED_VERSION="3.8"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "❌ يتطلب Python 3.8 أو أحدث. الإصدار الحالي: $PYTHON_VERSION"
    exit 1
fi

echo "✅ Python $PYTHON_VERSION متوفر"

# إنشاء البيئة الافتراضية
echo "📦 إنشاء البيئة الافتراضية..."
python3 -m venv venv

# تفعيل البيئة الافتراضية
echo "🔧 تفعيل البيئة الافتراضية..."
source venv/bin/activate

# ترقية pip
echo "⬆️ ترقية pip..."
pip install --upgrade pip

# تثبيت المتطلبات
echo "📚 تثبيت المتطلبات..."
pip install -r requirements.txt

# تثبيت متطلبات التطوير
if [ "$1" = "--dev" ]; then
    echo "🛠️ تثبيت متطلبات التطوير..."
    pip install -r requirements-dev.txt
    
    # إعداد pre-commit hooks
    echo "🪝 إعداد pre-commit hooks..."
    pre-commit install
fi

# إنشاء ملف البيئة
if [ ! -f .env ]; then
    echo "⚙️ إنشاء ملف البيئة..."
    cp .env.example .env
    echo "📝 تم إنشاء ملف .env - يرجى تحديث القيم حسب الحاجة"
fi

# إنشاء مجلد logs
echo "📁 إنشاء مجلد السجلات..."
mkdir -p logs

# التحقق من وجود النماذج
if [ ! -f "api/models/best_gold_model.keras" ]; then
    echo "⚠️ تحذير: ملفات النماذج غير موجودة في api/models/"
    echo "   تأكد من وجود الملفات التالية:"
    echo "   - best_gold_model.keras"
    echo "   - scaler_X.pkl"
    echo "   - scaler_y.pkl"
fi

echo ""
echo "🎉 تم إعداد المشروع بنجاح!"
echo ""
echo "الخطوات التالية:"
echo "1. تفعيل البيئة الافتراضية: source venv/bin/activate"
echo "2. تحديث ملف .env حسب الحاجة"
echo "3. تشغيل التطبيق: make run أو cd api && python app.py"
echo "4. فتح المتصفح على: http://localhost:5000"
echo ""
echo "للمساعدة: make help"