# سجل التغييرات - Changelog

جميع التغييرات المهمة في هذا المشروع سيتم توثيقها في هذا الملف.

التنسيق مبني على [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)،
وهذا المشروع يتبع [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [غير منشور] - Unreleased

### مضاف - Added
- إعداد CI/CD pipeline مع GitHub Actions
- دعم Docker و Docker Compose
- نظام logging متقدم
- اختبارات شاملة مع pytest
- معالجة محسنة للأخطاء
- Rate limiting للحماية من الطلبات المفرطة

### محسن - Changed
- تحسين بنية المشروع
- إعادة تنظيم الكود مع فصل الاهتمامات
- تحسين واجهة المستخدم
- تحسين الأمان والاستقرار

## [1.0.0] - 2025-01-22

### مضاف - Added
- نموذج CNN-1D للتنبؤ بأسعار الذهب
- واجهة مستخدم تفاعلية مع Bootstrap 5
- API RESTful مع Flask
- دعم العيارات المختلفة (24, 22, 21, 18)
- تحويل العملات (ريال سعودي ويمني)
- حساب سعر الجنيه الذهب
- رسوم بيانية تفاعلية مع Chart.js
- جلب البيانات الحية من Yahoo Finance
- هندسة ميزات متقدمة (18 ميزة)

### التقنيات المستخدمة - Tech Stack
- Python 3.8+
- Flask 2.3.3
- TensorFlow 2.13.0
- scikit-learn 1.3.0
- pandas 2.0.3
- yfinance 0.2.18
- Bootstrap 5
- Chart.js

### دقة النموذج - Model Performance
- MAE: $22.50
- RMSE: $31.90
- R²: 0.999

---

## أنواع التغييرات - Types of Changes

- **مضاف** - Added: للميزات الجديدة
- **محسن** - Changed: للتغييرات في الميزات الموجودة
- **مهمل** - Deprecated: للميزات التي ستُزال قريباً
- **مُزال** - Removed: للميزات المُزالة
- **مُصحح** - Fixed: لإصلاح الأخطاء
- **أمان** - Security: في حالة الثغرات الأمنية