# 📰 News Text Analyzer (NLP)
An industrial-strength NLP pipeline to analyze news stories using **spaCy**.
This project extracts meaningful insights like nouns, financial figures, and organizations from raw text.

نظام قوي لتحليل الأخبار باستخدام تقنيات معالجة اللغة الطبيعية NLP عبر مكتبة **spaCy**.
يقوم هذا المشروع باستخراج معلومات مهمة مثل الأسماء (NOUNS) والبيانات المالية (MONEY) والمنظمات (ORG) من نصوص الأخبار الخام.


## 🚀 Key Features |المميزات

- **POS Tagging**: Detailed grammatical analysis.

- **Entity Recognition (NER)**: Identify companies (ORG) and monetary values (MONEY).

- **Text Normalization**:: Professional lemmatization and noise removal.

- **Modular Design**:Clean, scalable architecture.

- **تحليل نحوي POS**: استخراج الأنواع النحوية للكلمات (اسم، فعل، صفة...).

- **التعرف على الكيانات NER**: اكتشاف المنظمات ORG والقيم المالية MONEY والأشخاص PERSON.

- **تنظيف النصوص**: استخلاص الجذور  والتخلص من الضجيج اللغوي 
- **هيكلية احترافية**: تصميم برمجي نظيف قابل للتطوير بسهولة 

## 📁 Project Structure | هيكل المشروع

news-analyzer-nlp/
│
├── data/
│   ├── news_story.txt      # النص الأصلي
│   └── results.json        # نتائج التحليل
│
├── src/
│   ├── loader.py           # تحميل النموذج والملفات
│   ├── processor.py        # تنفيذ المعالجة اللغوية
│   └── __init__.py
│
├── main.py                 # نقطة بدء تشغيل البرنامج
├── requirements.txt        # المكتبات المطلوبة
└── README.md               # ملف التوثيق الحالي


## 🛠️ Installation | التثبيت
1. Clone the repo:
```bash
   git clone [https://github.com/your-username/news-analyzer-nlp.git]
```
2. Install dependencies:     
```bash
    pip install -r requirements.txt
```
3. Download spaCy model:
```bash
    python -m spacy download en_core_web_sm
```

## ▶️ Usage | طريقة الاستخدام
```bash
python main.py
```
- This will generate a JSON file containing:
extracted nouns
organizations
lemmas
sentence segmentation

Stored in:
```bash
data/results.json
```