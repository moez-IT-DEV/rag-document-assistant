# 🏗️ Local RAG Security & Architecture Reviewer

![CI/CD](https://github.com/moez-IT-DEV/rag-document-assistant/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Ollama](https://img.shields.io/badge/Ollama-Qwen%202.5--Coder-orange)

نظام ذكاء اصطناعي **محلي بالكامل** لمراجعة الأكواد والوثائق المعمارية، مع التركيز على **الأمن السيبراني** و**جودة الكود** و**الهندسة المعمارية**.

🔒 **الخصوصية 100%**: يعمل بالكامل على نموذج Qwen 2.5-Coder محلياً عبر Ollama و ChromaDB. لا تُرسل أي بيانات إلى السحابة.  
🎯 **يكتشف**: SQL Injection, Weak Encryption (MD5/SHA1), Hardcoded Credentials, RCE (eval/pickle), Architectural Violations  
👤 **Human-in-the-Loop**: النظام يقترح، لكن المطور البشري يقرر. لا أتمتة عمياء.

---

## 🌟 الميزات الرئيسية

- ✅ **فك الارتباط التام (Loose Coupling)**: منطق العمل (Business Logic) مكتوب بـ Python نقي ومعزول تماماً عن أي مكتبة AI.
- ✅ **الخصوصية أولاً (Local First)**: يعمل بالكامل على نماذج مفتوحة المصدر (Qwen 2.5 / DeepSeek) عبر Ollama.
- ✅ **نظام RAG حقيقي**: يستخدم ChromaDB لاسترجاع قواعد الشركة المعمارية والأمنية.
- ✅ **اختبارات آلية (CI/CD)**: GitHub Actions يضمن استقرار الكود عند كل تحديث.
- ✅ **واجهة تفاعلية (Gradio)**: جرب النظام مباشرة في المتصفح.
- ✅ **قابل للتوسع**: بنية معمارية نظيفة تسمح بإضافة ميزات جديدة بسهولة.

---

## 🎯 حالات الاستخدام (Use Cases)

### 1. مراجعة Pull Requests (Code Review)
- يكتشف الثغرات الأمنية (SQL Injection, Weak Encryption, Hardcoded Credentials)
- يتحقق من جودة الكود (Type Hints, Docstrings, Function Length)
- يقترح تحسينات معمارية

### 2. مراجعة الوثائق المعمارية (Architecture Review)
- يتحقق من توافق المعمارية مع معايير الشركة
- يكتشف المخالفات في تصميم النظام
- يقترح أنماط تصميم أفضل

### 3. فحص الأمان السيبراني (Security Audit)
- يكتشف مشاكل التشفير (Weak Hashing, Plaintext Storage)
- يتحقق من سياسات الشبكة (Firewall Rules, VPN Requirements)
- يراجع سياسات المصادقة (Password Policies, Token Management)

---

## 🛠️ البنية التقنية (Tech Stack)

| المكون | التقنية | الوصف |
|--------|---------|-------|
| **النموذج المحلي** | Qwen 2.5-Coder | نموذج ذكاء اصطناعي مفتوح المصدر عبر Ollama |
| **قاعدة البيانات المتجهة** | ChromaDB | تخزين واسترجاع القواعد المعمارية |
| **الواجهة الخلفية** | Python 3.11+ | منطق العمل النقي |
| **الواجهة الأمامية** | Gradio | واجهة ويب تفاعلية |
| **الاختبارات** | pytest + GitHub Actions | اختبارات وحدوية وأتمتة |

---

## 🏗️ المخطط المعماري (Architecture Diagram)

```mermaid
graph TD
    A[كود / مستند / فاتورة] --> B(Orchestrator)
    B -->|1. فحص نقي| C[Core: Rule Checker]
    B -->|2. بحث دلالي| D[Integration: ChromaDB]
    D -->|سياق مسترجع| E[Agent: Local Qwen via Ollama]
    C --> F[تجميع النتائج]
    E --> F
    F --> G{Human-in-the-Loop}
    G -->|موافقة| H[تقرير نهائي / دمج]
    G -->|رفض| I[تعديل يدوي]
    
    style C fill:#d4edda,stroke:#28a745
    style E fill:#cce5ff,stroke:#007bff
    style G fill:#fff3cd,stroke:#ffc107
```

*ملاحظة: هذا المخطط يوضح فصل المنطق النقي (الأخضر) عن الذكاء الاصطناعي (الأزرق)، مع إلزامية الموافقة البشرية (الأصفر).*

---

## 🚀 البدء السريع (Quick Start)

### المتطلبات المسبقة (Prerequisites)

قبل البدء، تأكد من تثبيت:

1. **Python 3.11 أو أحدث**: [تحميل Python](https://www.python.org/downloads/)
2. **Ollama**: [تحميل Ollama](https://ollama.com/download)
3. **Git**: [تحميل Git](https://git-scm.com/downloads)

### خطوات التثبيت (Installation)

#### 1. استنساخ المستودع (Clone the Repository)

```bash
git clone https://github.com/moez-IT-DEV/rag-document-assistant.git
cd rag-document-assistant
```

#### 2. إنشاء بيئة افتراضية (Virtual Environment) - *موصى به*

**على Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**على Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

#### 3. تثبيت المتطلبات (Install Dependencies)

```bash
pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

#### 4. تحميل النماذج المحلية (Download Local Models)

```bash
# تحميل نموذج Qwen 2.5-Coder (للنص والتحليل)
ollama pull qwen2.5-coder:7b

# تحميل نموذج التضمين (Embedding) لـ ChromaDB
ollama pull nomic-embed-text
```

#### 5. التحقق من التثبيت (Verify Installation)

```bash
# تشغيل الاختبارات
pytest tests/ -v

# يجب أن ترى: 4 passed
```

---

## 💡 الاستخدام (Usage)

### الطريقة 1: سطر الأوامر (Command Line)

```bash
# تشغيل المثال التوضيحي
python -m examples.demo
```

**النتيجة المتوقعة:**
```
🚀 بدء تشغيل نظام RAG لمراجعة الأكواد والأمن السيبراني...
✅ تم إضافة 8 قاعدة معمارية وأمنية إلى قاعدة المعرفة

======================================================================
📊 نتيجة مراجعة الكود والأمن السيبراني باستخدام RAG
======================================================================

📄 المستند: pull_request_auth_module.md
🔍 عدد المخالفات (Core Logic): 3
⚠️ مستوى الخطورة: HIGH
👤 يحتاج موافقة بشرية: نعم

📋 المخالفات المكتشفة (Core Logic):
  1. مخالفة محتملة للقاعدة (SEC-01): يجب تشفير جميع قواعد البيانات الخارجية
  2. مخالفة محتملة للقاعدة (SEC-02): يجب استخدام خوارزميات تشفير قوية
  3. مخالفة محتملة للقاعدة (CODE-01): يجب تجنب SQL Injection

🔎 القواعد المسترجعة من RAG:
  1. [SEC-001] (security) يجب تشفير جميع قواعد البيانات الخارجية باستخدام AES-256...
  2. [SEC-003] (security) جميع كلمات المرور يجب أن تكون مشفرة باستخدام bcrypt...
  3. [SEC-006] (security) يجب استخدام Parameterized Queries أو ORM لمنع SQL Injection...

🤖 التحليل الذكي (Qwen محلياً + RAG):
  🔴 المخالفات الحرجة:
  - استخدام MD5 لتشفير كلمات المرور (ضعيف جداً)
  - بيانات الاعتماد في الكود (Credentials in Code)
  - SQL Injection محتمل (استخدام f-strings في SQL)
  
  💡 التوصيات:
  - استبدال MD5 بـ bcrypt أو Argon2
  - استخدام Environment Variables للبيانات الحساسة
  - استخدام Parameterized Queries لمنع SQL Injection
======================================================================
```

### الطريقة 2: واجهة الويب التفاعلية (Interactive Web UI)

```bash
# تشغيل واجهة Gradio
python app.py
```

**النتيجة المتوقعة:**
```
🚀 جاري تشغيل الواجهة...
Running on local URL:  http://127.0.0.1:7860
Running on public URL: https://xxxxx.gradio.live  ← رابط عام يمكنك مشاركته!
```

افتح المتصفح على `http://127.0.0.1:7860` وجرب:
1. اختيار مثال جاهز من القائمة المنسدلة
2. الضغط على "🚀 بدء التحليل"
3. مشاهدة النتائج في 4 صناديق أنيقة

---

## 📁 هيكل المشروع (Project Structure)

```text
rag-document-assistant/
├── core/                       # منطق العمل النقي (معزول عن AI)
│   ├── __init__.py
│   ├── models.py              # تعريفات البيانات (Pydantic)
│   ├── document_parser.py     # استخراج النصوص
│   └── rule_checker.py        # التحقق من القواعد
├── agents/                     # طبقة التوجيه (Orchestration)
│   ├── __init__.py
│   ├── orchestrator.py        # المنسّق الذكي
│   └── local_llm.py           # غلاف Qwen المحلي
├── integrations/               # التكامل مع الخارج
│   ├── __init__.py
│   └── vector_db.py           # ChromaDB محلي
├── tests/                      # اختبارات وحدوية
│   ├── __init__.py
│   ├── test_core.py
│   ├── test_orchestrator.py
│   └── test_vector_db.py
├── examples/                   # أمثلة عملية
│   ├── __init__.py
│   └── demo.py
├── .github/workflows/          # CI/CD Pipeline
│   └── ci.yml
├── app.py                      # واجهة الويب التفاعلية (Gradio)
├── requirements.txt            # المتطلبات
├── pyproject.toml              # إعدادات الحزمة
└── README.md                   # هذا الملف
```

---

## 🧪 الاختبارات (Testing)

المشروع يحتوي على اختبارات وحدوية شاملة تعمل تلقائياً عبر GitHub Actions:

```bash
# تشغيل جميع الاختبارات
pytest tests/ -v

# تشغيل اختبارات Core Logic فقط
pytest tests/test_core.py -v

# تشغيل اختبارات Orchestrator
pytest tests/test_orchestrator.py -v

# تشغيل اختبارات Vector DB
pytest tests/test_vector_db.py -v
```

---

## 🤝 المساهمة (Contributing)

المساهمات مرحب بها! إذا كان لديك اقتراحات لتحسين النظام:

1. Fork المستودع
2. أنشئ فرعاً جديداً (`git checkout -b feature/AmazingFeature`)
3. Commit التغييرات (`git commit -m 'Add some AmazingFeature'`)
4. Push إلى الفرع (`git push origin feature/AmazingFeature`)
5. افتح Pull Request

---

## 📄 الترخيص (License)

هذا المشروع مفتوح المصدر تحت رخصة MIT. راجع ملف `LICENSE` لمزيد من المعلومات.

---

## 💡 الدروس المستفادة (Key Takeaways)

1. **القيمة في التكامل، ليس في النموذج**: الشركات لا تشتري "شات بوت ذكي"، بل تشتري "حل مشكلة مؤلمة".
2. **فك الارتباط يحمي من التقادم**: إذا تغيرت مكتبات الـ AI، لن يتأثر منطق العمل.
3. **الخصوصية ميزة تنافسية**: الحلول المحلية تتفوق على الحلول السحابية في البيئات الحساسة.
4. **Human-in-the-Loop يبني الثقة**: الأنظمة التي تعمل 99% من الوقت مع إشراف بشري بسيط، هي التي تسيطر على السوق.

---

## 🐛 استكشاف الأخطاء وإصلاحها (Troubleshooting)

### المشكلة: `ModuleNotFoundError: No module named 'core'`
**الحل:** شغّل الملف كـ Module:
```bash
python -m examples.demo
```
أو ثبّت المشروع كحزمة:
```bash
pip install -e .
```

### المشكلة: `ollama: command not found`
**الحل:** ثبّت Ollama من [الموقع الرسمي](https://ollama.com/download).

### المشكلة: `Error: model 'qwen2.5-coder:7b' not found`
**الحل:** حمّل النموذج:
```bash
ollama pull qwen2.5-coder:7b
```

### المشكلة: `pytest: command not found`
**الحل:** ثبّت pytest:
```bash
pip install pytest
```

---

## 📞 التواصل (Contact)

للاستفسارات أو الاقتراحات:
- GitHub Issues: [افتح تذكرة جديدة](https://github.com/moez-IT-DEV/rag-document-assistant/issues)
- LinkedIn: [Moez IT DEV](https://www.linkedin.com/in/moez-it-dev)

---

## 🙏 شكر وتقدير (Acknowledgments)

- [Ollama](https://ollama.com/) - لتشغيل النماذج المحلية
- [ChromaDB](https://www.trychroma.com/) - لقاعدة البيانات المتجهة
- [Gradio](https://gradio.app/) - للواجهة التفاعلية
- [Qwen](https://qwenlm.github.io/) - لنموذج الذكاء الاصطناعي

---

*تم بناء هذا المشروع كإثبات لمفهوم "الهندسة المقاومة للتقادم" (Anti-Obsolescence Engineering).*
