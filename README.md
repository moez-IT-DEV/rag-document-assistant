# 🏗️ Local RAG Document & Architecture Assistant

![CI/CD](https://github.com/moez-IT-DEV/rag-document-assistant/actions/workflows/ci.yml/badge.svg)

نظام وكلاء ذكاء اصطناعي محلي (Local AI Agents) مصمم لمراجعة الأكواد والوثائق المعمارية والفواتير بدقة عالية، مع التركيز على **الأمن السيبراني** و**جودة الكود** و**الهندسة المعمارية**، مع ضمان خصوصية البيانات بنسبة 100% وتكلفة تشغيل صفرية.

## 🎯 لماذا هذا المشروع؟ (The "Anti-Obsolescence" Approach)

معظم مشاريع الذكاء الاصطناعي تفشل في الإنتاج بسبب الاعتماد الكلي على إطارات عمل هشة (مثل LangChain) أو نماذج سحابية مكلفة وغير آمنة. هذا المشروع يبني على 3 ركائز:

1. **فك الارتباط (Loose Coupling)**: منطق العمل (Business Logic) مكتوب بـ Python نقي ومعزول تماماً عن أي مكتبة AI.
2. **الخصوصية أولاً (Local First)**: يعمل بالكامل على نماذج مفتوحة المصدر (Qwen 2.5 / DeepSeek) عبر Ollama، بدون إرسال أي بيانات للخارج.
3. **الإنسان في الحلقة (HITL)**: النظام يقترح، لكن المطور البشري يقرر. لا أتمتة عمياء.

## 🛠️ البنية التقنية (Tech Stack)

- **النموذج المحلي**: Qwen 2.5-Coder (عبر Ollama)
- **قاعدة البيانات المتجهة**: ChromaDB (محلي)
- **الواجهة الخلفية**: FastAPI (Python)
- **إدارة الحالة**: Pure Python State Machine
- **التشغيل**: Docker & Docker Compose (اختياري)
- **الاختبارات**: pytest + GitHub Actions CI/CD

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

### 4. مراجعة العقود والفواتير (Compliance & Auditing)
- يتحقق من الامتثال للسياسات المالية والقانونية
- يكتشف البنود المخالفة في العقود
- يقترح تعديلات فورية

## 🚀 بدء التشغيل السريع (Quick Start)

لا حاجة لإعدادات معقدة. النظام مصمم ليعمل بأمر واحد:

```bash
# 1. استنساخ المستودع
git clone https://github.com/moez-IT-DEV/rag-document-assistant.git
cd rag-document-assistant

# 2. تثبيت المتطلبات
pip install -r requirements.txt
pip install -e .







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
# 3. التأكد من تثبيت Ollama وتشغيل نموذج Qwen محلياً
ollama pull qwen2.5-coder:7b
ollama pull nomic-embed-text

# 4. تشغيل المثال التوضيحي
python -m examples.demo
