### 🏗️ المخطط المعماري (Architecture Diagram)

```mermaid
graph TD
    A[مستند معماري / PR] --> B(Orchestrator)
    B -->|1. فحص نقى| C[Core: Rule Checker]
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
