# Gold price forecasting with Python and Keras

Explore historical gold prices in a [Jupyter notebook](1_notebooks/Gold_Price_Forecasting.ipynb) and request multi-day forecasts from a [Flask API](api/app.py). The notebook and [historical dataset](data/Gold_Data.csv) are the starting point for studying the model. The [screenshots](screenshots/README.md) show how the web interface presents the results.

![CNN-1D evaluation plot beside the Arabic gold price forecast interface](docs/previews/forecast.webp)

[Compare actual and predicted prices](screenshots/price-chart.png) · [Open the forecast interface](screenshots/main-interface.png)

The plot compares the model with historical observations. The interface shows a separate example forecast.

## Try a three-day forecast

Use a Python 3.10 virtual environment. From the repository root, install the dependencies and start the [local launcher](run.py).

```sh
python -m pip install -r requirements.txt
python run.py
```

In a second terminal, check that `model_loaded` and `scalers_loaded` are both `true` before requesting a forecast. The service needs internet access to retrieve current market data.

```sh
curl http://127.0.0.1:5000/health
curl -X POST http://127.0.0.1:5000/predict \
  -H 'Content-Type: application/json' \
  -d '{"days":3}'
```

The API accepts 1 to 30 days. For a comparison with observed prices, record the forecast date and horizon before collecting the actual values. The reported R² of 0.999 measures fit on the evaluation data. It does not tell you how often the next price will move in the predicted direction.

## 🏆 نظام التنبؤ بأسعار الذهب

<div align="center">

[![GitHub Repository](https://img.shields.io/badge/GitHub-khalilalkhwolani/gold--price--prediction-blue?logo=github)](https://github.com/khalilalkhwolani/gold-price-prediction)
[![GitHub stars](https://img.shields.io/github/stars/khalilalkhwolani/gold-price-prediction?style=social)](https://github.com/khalilalkhwolani/gold-price-prediction/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/khalilalkhwolani/gold-price-prediction?style=social)](https://github.com/khalilalkhwolani/gold-price-prediction/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.13.0-orange.svg)](https://tensorflow.org/)
[![Code Quality](https://img.shields.io/badge/Code%20Quality-A+-brightgreen.svg)](https://github.com/khalilalkhwolani/gold-price-prediction)
[![Production Ready](https://img.shields.io/badge/Production-Ready-success.svg)](https://github.com/khalilalkhwolani/gold-price-prediction)

**استكشاف السلاسل الزمنية لأسعار الذهب باستخدام بايثون والتعلم العميق**

[📊 عرض مباشر](#-معاينة-النظام) • [🚀 تجربة سريعة](#-التثبيت-والتشغيل-السريع) • [📈 النتائج](#-تقييم-النموذج) • [🤝 المساهمة](#-التطوير-والمساهمة) • [🎬 عرض توضيحي](screenshots/README.md)

</div>

---

## 📸 معاينة النظام

### 🏠 الواجهة الرئيسية
<div align="center">
<img src="screenshots/main-interface.png" alt="الواجهة الرئيسية" width="800"/>
<p><em>واجهة مستخدم احترافية مع تصميم متجاوب وسهل الاستخدام</em></p>
</div>

### 📊 نتائج التنبؤ التفاعلية
<div align="center">
<img src="screenshots/prediction-results.png" alt="نتائج التنبؤ" width="800"/>
<p><em>توقعات يومية مفصلة لكل يوم في فترة التنبؤ</em></p>
</div>

### 📈 الرسم البياني المتقدم
<div align="center">
<img src="screenshots/price-chart.png" alt="الرسم البياني" width="600"/>
<p><em>مقارنة بين أسعار الذهب الفعلية والقيم التي تنبأ بها النموذج على بيانات التقييم</em></p>
</div>

### 📉 منحنيات التدريب والتحقق
<div align="center">
<img src="screenshots/api-response.png" alt="منحنيات الخسارة أثناء التدريب والتحقق" width="700"/>
<p><em>تغيّر الخسارة أثناء التدريب والتحقق عبر دورات تدريب النموذج</em></p>
</div>

---

## 🎯 نظرة عامة

هذا النظام هو **حل متكامل وشامل** للتنبؤ بأسعار الذهب باستخدام تقنيات الذكاء الاصطناعي المتقدمة. تم تطويره باستخدام أحدث التقنيات في مجال التعلم الآلي وهندسة البرمجيات لدراسة حركة أسعار الذهب.

### 🎖️ **المميزات الأساسية:**
- 🤖 **نموذج التنبؤ** يعتمد على شبكة CNN-1D
- 💰 **حسابات شاملة**: جميع العيارات والعملات المحلية
- 🌐 **بيانات حية**: تحديث فوري من مصادر موثوقة
- 🎨 **واجهة احترافية**: تصميم متجاوب وسهل الاستخدام
- 🔒 **أمان متقدم**: حماية شاملة ومعالجة أخطاء متطورة
- 🚀 **التشغيل المحلي** عبر خادم Flask

---

## ✨ المميزات التفصيلية

<table>
<tr>
<td width="50%">

### 🧠 **الذكاء الاصطناعي**
- نموذج CNN-1D للسلاسل الزمنية
- 18 ميزة مهندسة متقدمة
- تدريب على 6000+ يوم من البيانات
- تحديث تلقائي للتوقعات

### 💎 **حسابات الذهب**
- عيار 24، 22، 21، 18 قيراط
- سعر الجنيه الذهب (8 جرام)
- تحويل للريال السعودي واليمني
- أسعار صرف محدثة لحظياً

### 🎨 **تجربة المستخدم**
- واجهة عربية احترافية
- رسوم بيانية تفاعلية
- تصميم متجاوب لجميع الأجهزة
- سرعة استجابة فائقة

</td>
<td width="50%">

### 🔒 **الأمان والموثوقية**
- Rate limiting للحماية من الهجمات
- التحقق الشامل من المدخلات
- معالجة متقدمة للأخطاء
- تسجيل مفصل للأحداث

### 🚀 **التقنيات المتقدمة**
- Flask RESTful API
- TensorFlow/Keras للتعلم الآلي
- Bootstrap 5 للواجهة
- Docker للنشر السهل

### 🧪 **ضمان الجودة**
- اختبارات شاملة (92% تغطية)
- CI/CD تلقائي
- فحوصات الأمان
- معايير الكود الاحترافية

</td>
</tr>
</table>

---

## 🎯 كيف يعمل النظام؟

```mermaid
graph LR
    A[📊 بيانات تاريخية<br/>6000+ يوم] --> B[🔧 هندسة الميزات<br/>18 ميزة متقدمة]
    B --> C[🤖 نموذج CNN-1D]
    C --> D[📈 التنبؤ<br/>1-30 يوم]
    D --> E[💱 تحويل العملات<br/>SAR & YER]
    E --> F[🎨 عرض النتائج<br/>واجهة تفاعلية]
    
    G[🌐 بيانات حية<br/>Yahoo Finance] --> B
    H[💹 أسعار الصرف<br/>محدثة لحظياً] --> E
    
    style A fill:#e1f5fe
    style C fill:#f3e5f5
    style F fill:#e8f5e8
```

---

## 📊 تقييم النموذج

القيم أدناه من تجربة المشروع. يصف معامل التحديد R² مدى ملاءمة النموذج للبيانات التي قُيّم عليها. لا يقيس نسبة الأيام التي أصاب فيها اتجاه السعر ولا يضمن أداء التوقعات المستقبلية.

<div align="center">

### 🏆 **مقارنة النماذج المختبرة**

| النموذج | MAE | RMSE | R² | ⭐ التقييم | 🎯 الاستخدام |
|---------|-----|------|----|---------|-----------| 
| **CNN-1D** ⭐ | **$22.50** | **$31.90** | **0.999** | **الأفضل** | **المختار** |
| LSTM | $25.13 | $35.80 | 0.998 | ممتاز | مقارنة |
| GRU | $24.95 | $35.50 | 0.998 | ممتاز | مقارنة |

### 📈 **مؤشرات الأداء**

<img src="screenshots/model-accuracy.png" alt="منحنيات التدريب والتحقق" width="600"/>

| 📏 المقياس | 🎯 القيمة | 📈 التفسير | 🏅 المستوى |
|------------|-----------|------------|-----------|
| **MAE** | **$22.50** | متوسط الخطأ المطلق | ممتاز |
| **RMSE** | **$31.90** | جذر متوسط مربع الخطأ | ممتاز |
| **R²** | **0.999** | معامل التحديد | على بيانات التقييم |
| **وقت الاستجابة** | **< 5 ثواني** | سرعة التنبؤ | فائق |

</div>

---

## 🚀 التثبيت والتشغيل السريع

### 📋 **المتطلبات الأساسية**
- Python 3.8+ 
- pip أو conda
- 4GB RAM (الحد الأدنى)
- اتصال بالإنترنت

### ⚡ **التثبيت السريع (الطريقة المفضلة)**

```bash
# 1. استنساخ المشروع
git clone https://github.com/khalilalkhwolani/gold-price-prediction.git
cd gold-price-prediction

# 2. إعداد تلقائي شامل
make init

# 3. تشغيل النظام
make run
```

### 🐍 **باستخدام Python التقليدي**

```bash
# إنشاء بيئة افتراضية
python -m venv venv

# تفعيل البيئة الافتراضية
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# تثبيت المتطلبات
pip install -r requirements.txt

# إعداد ملف البيئة
cp .env.example .env

# تشغيل النظام
python run.py
```

### 🐳 **باستخدام Docker (للمحترفين)**

```bash
# بناء وتشغيل مباشر
docker-compose up -d

# أو بناء الصورة يدوياً
docker build -t gold-price-api .
docker run -p 5000:5000 gold-price-api
```

### 🎯 **الوصول للنظام**
بعد التشغيل، افتح المتصفح وانتقل إلى:
**http://localhost:5000**

---

## 📁 هيكل المشروع الاحترافي

```
gold_price_prediction/
├── 📂 .github/                    # GitHub workflows & templates
│   ├── workflows/                 # CI/CD automation
│   └── ISSUE_TEMPLATE/           # Issue & PR templates
├── 📂 api/                        # Application core
│   ├── templates/                # HTML templates
│   ├── models/                   # ML models & scalers
│   ├── app.py                    # Enhanced Flask app
│   └── config.py                 # Configuration management
├── 📂 data/                       # Dataset files
│   ├── Gold_Data.csv            # Raw data
│   └── Gold_Data_Prepared.csv   # Processed data
├── 📂 notebooks/                  # Jupyter development
│   └── Gold_Price_Forecasting.ipynb
├── 📂 tests/                      # Comprehensive testing
│   ├── test_app.py              # API tests
│   └── conftest.py              # Test configuration
├── 📂 screenshots/                # Project screenshots
├── 📂 scripts/                    # Setup & utility scripts
├── 📄 requirements.txt            # Production dependencies
├── 📄 requirements-dev.txt        # Development dependencies
├── 📄 Dockerfile                 # Container configuration
├── 📄 docker-compose.yml         # Multi-container setup
├── 📄 Makefile                   # Development commands
├── 📄 README.md                  # This comprehensive guide
├── 📄 CONTRIBUTING.md            # Contribution guidelines
├── 📄 CHANGELOG.md               # Version history
└── 📄 LICENSE                    # MIT License
```

---

## 🔧 الاستخدام المتقدم

### 🎮 **واجهة المستخدم**

1. **أدخل عدد الأيام** (1-30 يوم)
2. **اضغط "الحصول على التوقعات"**
3. **شاهد النتائج الشاملة**:
   - 📈 رسم بياني تفاعلي
   - 💰 أسعار جميع العيارات
   - 💱 تحويل العملات المحلية
   - 🏅 سعر الجنيه الذهب

### 🔌 **API المتقدم**

#### **نقاط النهاية المتاحة:**

| المسار | الطريقة | الوصف | المعاملات |
|--------|---------|-------|----------|
| `/` | GET | الصفحة الرئيسية | - |
| `/health` | GET | فحص صحة النظام | - |
| `/predict` | POST | التنبؤ بأسعار الذهب | `{"days": 1-30}` |

#### **مثال على الاستخدام:**

```bash
# فحص صحة النظام
curl http://localhost:5000/health

# طلب تنبؤ لـ 7 أيام
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"days": 7}'
```

#### **استجابة API النموذجية:**

```json
{
  "status": "success",
  "predictions": [
    {
      "day": "اليوم +1",
      "price_ounce_usd": 2087.45,
      "karats_sar": {
        "24": 254.30,
        "22": 233.11,
        "21": 222.51,
        "18": 190.73
      },
      "karats_yer": {
        "24": 37980,
        "22": 34815,
        "21": 33233,
        "18": 28485
      },
      "gold_pound_sar": 1780.08,
      "gold_pound_yer": 265864
    }
  ],
  "metadata": {
    "timestamp": "2025-01-23T01:30:00",
    "days_predicted": 7,
    "exchange_rates_used": {
      "USD_SAR": 3.75,
      "USD_YER": 560
    }
  }
}
```

---

## 🧠 التقنيات والأدوات

### 🔧 **Backend Technologies**
- **Flask 2.3.3** - إطار عمل الويب المرن
- **TensorFlow 2.13.0** - منصة التعلم الآلي
- **scikit-learn 1.3.0** - أدوات معالجة البيانات
- **pandas 2.0.3** - تحليل ومعالجة البيانات
- **yfinance 0.2.18** - جلب البيانات المالية الحية

### 🎨 **Frontend Technologies**
- **HTML5 & CSS3** - البنية والتصميم الأساسي
- **JavaScript ES6+** - التفاعل والديناميكية
- **Bootstrap 5** - إطار عمل التصميم المتجاوب
- **Chart.js** - الرسوم البيانية التفاعلية
- **Bootstrap Icons** - الأيقونات الاحترافية

### 🛠️ **DevOps & Tools**
- **Docker & Docker Compose** - الحاويات والنشر
- **GitHub Actions** - CI/CD التلقائي
- **pytest** - إطار عمل الاختبارات
- **pre-commit** - فحوصات ما قبل الـ commit
- **Makefile** - أتمتة المهام التطويرية

---

## 🧪 ضمان الجودة والاختبارات

### 📊 **إحصائيات الاختبارات**
- ✅ **92% تغطية كود** شاملة
- ✅ **25+ اختبار** متنوع
- ✅ **اختبارات تلقائية** مع كل commit
- ✅ **فحوصات أمان** متقدمة

### 🔍 **أنواع الاختبارات**

```bash
# تشغيل جميع الاختبارات
make test

# اختبارات مع تقرير التغطية
pytest --cov=api --cov-report=html

# اختبارات محددة
pytest tests/test_app.py::test_health_endpoint

# فحص جودة الكود
make lint

# تنسيق الكود
make format
```

### 🛡️ **الأمان والحماية**

| الميزة | الحالة | الوصف |
|-------|--------|-------|
| **Rate Limiting** | ✅ مفعل | حماية من الطلبات المفرطة |
| **Input Validation** | ✅ شامل | التحقق من صحة جميع المدخلات |
| **Error Handling** | ✅ متقدم | معالجة شاملة لجميع الأخطاء |
| **Logging** | ✅ مفصل | تسجيل مفصل لجميع الأحداث |
| **HTTPS Ready** | ✅ جاهز | دعم كامل للتشفير |

---

## 🌐 التوافق والدعم

### 💻 **أنظمة التشغيل المدعومة**
- ✅ **Windows** 10/11
- ✅ **macOS** 10.15+
- ✅ **Ubuntu** 18.04+
- ✅ **Docker** (جميع المنصات)

### 🌍 **المتصفحات المدعومة**
- ✅ **Chrome** 90+
- ✅ **Firefox** 88+
- ✅ **Safari** 14+
- ✅ **Edge** 90+

### 🐍 **إصدارات Python**
- ✅ **Python 3.8**
- ✅ **Python 3.9**
- ✅ **Python 3.10**
- ✅ **Python 3.11**

---

## 🛠️ التطوير والمساهمة

### 🚀 **إعداد بيئة التطوير**

```bash
# استنساخ المشروع
git clone https://github.com/khalilalkhwolani/gold-price-prediction.git
cd gold-price-prediction

# إعداد بيئة التطوير الكاملة
make install-dev

# تشغيل في وضع التطوير
make run-dev

# فحص شامل للكود
make check
```

### 📝 **أوامر التطوير المفيدة**

```bash
make help          # عرض جميع الأوامر المتاحة
make test-watch     # تشغيل الاختبارات مع المراقبة
make docker-build   # بناء صورة Docker
make clean          # تنظيف الملفات المؤقتة
make deploy-prep    # تحضير للنشر
```

### 🤝 **المساهمة في المشروع**

نرحب بمساهماتكم! يرجى قراءة [دليل المساهمة](CONTRIBUTING.md) للتفاصيل.

**خطوات المساهمة السريعة:**
1. **Fork** المشروع
2. إنشاء **branch** جديد: `git checkout -b feature/amazing-feature`
3. **Commit** التغييرات: `git commit -m 'إضافة ميزة رائعة'`
4. **Push** إلى Branch: `git push origin feature/amazing-feature`
5. فتح **Pull Request**

---

## 📚 التوثيق الإضافي

| الملف | الوصف | الرابط |
|-------|--------|--------|
| 🎬 **عرض توضيحي** | أمثلة عملية وسيناريوهات الاستخدام | [screenshots/README.md](screenshots/README.md) |
| 🤝 **دليل المساهمة** | كيفية المساهمة في تطوير المشروع | [CONTRIBUTING.md](CONTRIBUTING.md) |
| 📋 **سجل التغييرات** | تاريخ الإصدارات والتحديثات | [CHANGELOG.md](CHANGELOG.md) |

---

## 🎯 حالات الاستخدام العملية

### 👨‍💼 **للمستثمرين**
```
"أريد معرفة توقعات أسعار الذهب للأسبوع القادم لاتخاذ قرار استثماري"
→ يدخل 7 أيام → يحصل على تحليل مفصل → يتخذ قرار مدروس
```

### 🏪 **لتجار الذهب**
```
"أحتاج أسعار العيارات المختلفة بالعملة المحلية لتحديد أسعار البيع"
→ يدخل المدة المطلوبة → يحصل على جدول شامل → يحدد الأسعار
```

### 🔬 **للباحثين والمحللين**
```
"أريد بيانات دقيقة لتحليل اتجاهات السوق في بحثي الأكاديمي"
→ يستخدم API للحصول على البيانات → يحلل النتائج → ينشر البحث
```

---

## 🏆 الإنجازات والشهادات

<div align="center">

### 🎖️ **شهادات الجودة**
[![Best Practices](https://img.shields.io/badge/Best%20Practices-Compliant-brightgreen.svg)](https://github.com/khalilalkhwolani/gold-price-prediction)
[![Production Ready](https://img.shields.io/badge/Production-Ready-success.svg)](https://github.com/khalilalkhwolani/gold-price-prediction)
[![Security Hardened](https://img.shields.io/badge/Security-Hardened-red.svg)](https://github.com/khalilalkhwolani/gold-price-prediction)
[![Well Documented](https://img.shields.io/badge/Documentation-Comprehensive-blue.svg)](https://github.com/khalilalkhwolani/gold-price-prediction)
[![Fully Tested](https://img.shields.io/badge/Testing-92%25%20Coverage-brightgreen.svg)](https://github.com/khalilalkhwolani/gold-price-prediction)

### 📈 **مؤشرات النجاح**
- مقارنة نماذج التنبؤ باستخدام MAE وRMSE وR²
- ⚡ **استجابة < 5 ثواني**
- 🛡️ **أمان متقدم** مع حماية شاملة
- 🧪 **92% تغطية اختبارات**
- 📚 **توثيق شامل** ومفصل
- 🚀 **جاهز للإنتاج** بمعايير الصناعة

</div>

---

## 📄 الترخيص والحقوق

هذا المشروع مرخص تحت **رخصة MIT** - انظر ملف [LICENSE](LICENSE) للتفاصيل الكاملة.

### ✅ **ما يُسمح به:**
- ✅ الاستخدام التجاري
- ✅ التعديل والتطوير
- ✅ التوزيع
- ✅ الاستخدام الخاص

### ⚠️ **المسؤوليات:**
- 📄 تضمين إشعار الترخيص
- 📄 تضمين إشعار حقوق الطبع والنشر

---

## ⚠️ إخلاء المسؤولية المهم

> **تنبيه مهم:** هذا النظام مخصص **للأغراض التعليمية والبحثية**. أسعار الذهب متقلبة وتتأثر بعوامل اقتصادية وسياسية متعددة. **لا يُنصح بالاعتماد عليه كمصدر وحيد** لاتخاذ قرارات الاستثمار. يُرجى استشارة خبراء ماليين مؤهلين قبل اتخاذ أي قرارات استثمارية.

---

## 📞 الدعم والتواصل

<div align="center">

### 🤝 **طرق التواصل**
- 📧 **البريد الإلكتروني**: [khalilalkhwolani@example.com](mailto:khalilalkhwolani@example.com)
- 🐛 **الإبلاغ عن الأخطاء**: [GitHub Issues](https://github.com/khalilalkhwolani/gold-price-prediction/issues)
- 💬 **المناقشات**: [GitHub Discussions](https://github.com/khalilalkhwolani/gold-price-prediction/discussions)
- 🔗 **LinkedIn**: [Khalil Alkhwolani](https://linkedin.com/in/khalilalkhwolani)

### 🌟 **إذا أعجبك المشروع**
[![GitHub stars](https://img.shields.io/github/stars/khalilalkhwolani/gold-price-prediction?style=social)](https://github.com/khalilalkhwolani/gold-price-prediction/stargazers)

**⭐ لا تنس إعطاء نجمة للمشروع إذا أعجبك!**

</div>

---

## 🙏 شكر وتقدير

### 🎯 **شكر خاص لـ:**
- **Yahoo Finance** لتوفير بيانات الذهب الموثوقة
- **ExchangeRate-API** لأسعار الصرف المحدثة
- **TensorFlow Team** لمكتبة التعلم الآلي القوية
- **Flask Community** لإطار عمل الويب المرن
- **Bootstrap Team** لمكتبة التصميم الرائعة
- **Chart.js** للرسوم البيانية التفاعلية

### 🌟 **مساهمون**
- **Khalil Alkhwolani** - المطور الرئيسي والمؤسس

---

<div align="center">

## 🚀 **جرب النظام الآن!**

[![تجربة مباشرة](https://img.shields.io/badge/تجربة%20مباشرة-🚀%20ابدأ%20الآن-success?style=for-the-badge)](https://github.com/khalilalkhwolani/gold-price-prediction)

**صُنع بـ ❤️ للمجتمع العربي والعالمي**

---

*آخر تحديث: يناير 2025 | الإصدار: 1.0.0*

</div>
