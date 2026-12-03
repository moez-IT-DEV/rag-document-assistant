import gradio as gr
from core.models import ArchitectureRule
from agents.orchestrator import ArchitectureOrchestrator
from integrations.vector_db import VectorDatabase

# ============================================================
# 1. تهيئة قاعدة البيانات المتجهة مع قواعد الشركة
# ============================================================
def initialize_vector_db():
    """تهيئة قاعدة البيانات المتجهة بالقواعد المعمارية والأمنية"""
    vector_db = VectorDatabase()
    vector_db.clear_collection()
    
    company_rules = [
        {
            "id": "SEC-001",
            "text": "يجب تشفير جميع قواعد البيانات الخارجية باستخدام AES-256 على الأقل. لا يُسمح بتخزين البيانات الحساسة (PII) بدون تشفير.",
            "metadata": {"category": "security", "priority": "critical"}
        },
        {
            "id": "SEC-002",
            "text": "يجب وجود جدار حماية (Firewall) بين جميع الشبكات الداخلية والخارجية. يجب استخدام VPN للوصول الإداري.",
            "metadata": {"category": "security", "priority": "critical"}
        },
        {
            "id": "SEC-003",
            "text": "جميع كلمات المرور يجب أن تكون مشفرة باستخدام bcrypt أو Argon2. لا يُسمح باستخدام MD5/SHA1.",
            "metadata": {"category": "security", "priority": "high"}
        },
        {
            "id": "ARCH-001",
            "text": "التطبيقات الكبيرة يجب أن تستخدم نمط Microservices. الأنظمة Monolithic مرفوضة للتطبيقات الجديدة.",
            "metadata": {"category": "architecture", "priority": "high"}
        },
        {
            "id": "CODE-001",
            "text": "جميع الدوال العامة يجب أن تحتوي على Type Hints و Docstrings. يجب ألا تتجاوز الدالة 50 سطراً.",
            "metadata": {"category": "code_quality", "priority": "medium"}
        },
        {
            "id": "CODE-002",
            "text": "يجب استخدام Exception Handling مناسب. لا يُسمح بـ 'except:' عام. يجب تسجيل جميع الاستثناءات.",
            "metadata": {"category": "code_quality", "priority": "medium"}
        }
    ]
    
    vector_db.add_rules(company_rules)
    return vector_db

# ============================================================
# 2. تعريف القواعد التقليدية (Core Logic)
# ============================================================
TRADITIONAL_RULES = [
    ArchitectureRule(
        rule_id="SEC-01",
        description="يجب تشفير جميع قواعد البيانات الخارجية",
        keywords_to_check=["mysql://", "password", "بدون تشفير"]
    ),
    ArchitectureRule(
        rule_id="SEC-02",
        description="يجب استخدام خوارزميات تشفير قوية",
        keywords_to_check=["md5", "sha1", "plaintext"]
    ),
    ArchitectureRule(
        rule_id="CODE-01",
        description="يجب تجنب SQL Injection",
        keywords_to_check=["f\"SELECT", "f\"INSERT", "f\"UPDATE"]
    )
]

# ============================================================
# 3. دالة التحليل الرئيسية
# ============================================================
def analyze_document(document_text: str):
    """تحليل المستند وإرجاع النتائج بتنسيق جميل"""
    if not document_text.strip():
        return "⚠️ الرجاء إدخال نص للتحليل", "", "", ""
    
    try:
        # تهيئة قاعدة البيانات
        vector_db = initialize_vector_db()
        
        # تشغيل Orchestrator
        orchestrator = ArchitectureOrchestrator(vector_db=vector_db)
        result = orchestrator.analyze_document(
            document_text, 
            "user_document.md", 
            TRADITIONAL_RULES
        )
        
        # 1. ملخص عام
        core = result["core_analysis"]
        summary = f"""📄 **المستند:** {core.document_name}
🔍 **عدد المخالفات المكتشفة:** {len(core.violations)}
⚠️ **مستوى الخطورة:** {core.risk_level.value.upper()}
👤 **يحتاج موافقة بشرية:** {'نعم ✅' if core.requires_human_approval else 'لا ❌'}
🤖 **الحالة:** {result['status']}
"""
        
        # 2. المخالفات المكتشفة (Core Logic)
        if core.violations:
            violations_text = "**🔎 المخالفات المكتشفة (Core Logic):**\n\n"
            for i, v in enumerate(core.violations, 1):
                violations_text += f"{i}. {v}\n"
        else:
            violations_text = "✅ **لم يتم اكتشاف مخالفات في Core Logic**"
        
        # 3. القواعد المسترجعة من RAG
        if result["rag_context"]:
            rag_text = "**📚 القواعد المسترجعة من قاعدة المعرفة (RAG):**\n\n"
            for i, rule in enumerate(result["rag_context"], 1):
                category = rule.get('metadata', {}).get('category', 'unknown')
                rag_text += f"{i}. **[{rule['id']}]** ({category})\n   {rule['text']}\n\n"
        else:
            rag_text = "ℹ️ لم يتم العثور على قواعد ذات صلة في قاعدة المعرفة."
        
        # 4. التحليل الذكي من Qwen
        ai_text = f"**🤖 التحليل الذكي (Qwen 2.5-Coder محلياً):**\n\n{result['ai_summary']}"
        
        return summary, violations_text, rag_text, ai_text
    
    except Exception as e:
        return f"❌ حدث خطأ: {str(e)}", "", "", ""

# ============================================================
# 4. بناء واجهة Gradio
# ============================================================
def create_interface():
    # نص تجريبي (Pull Request حقيقي)
    sample_code = """# Pull Request: User Authentication Module

## الوصف:
تم إضافة وحدة مصادقة المستخدمين الجديدة.

## الكود:
```python
import hashlib
from database import get_connection

def register_user(username, password, email):
    conn = get_connection("mysql://admin:password123@db.example.com/users")
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    query = f"INSERT INTO users (username, password, email) VALUES ('{username}', '{hashed_password}', '{email}')"
    conn.execute(query)
    return {"status": "success"}

def login_user(username, password):
    conn = get_connection("mysql://admin:password123@db.example.com/users")
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{hashed_password}'"
    user = conn.execute(query).fetchone()
    if user:
        return {"status": "success", "token": "hardcoded_token_12345"}
    return {"status": "failed"}
    with gr.Blocks(
    title="🏗️ Local RAG Security & Architecture Reviewer",
    theme=gr.themes.Soft()
) as demo:
    gr.Markdown(
        """
        # 🏗️ Local RAG Security & Architecture Reviewer
        ### نظام ذكاء اصطناعي محلي لمراجعة الأكواد والوثائق المعمارية
        
        🔒 **الخصوصية 100%**: يعمل بالكامل على Qwen 2.5-Coder محلياً عبر Ollama  
        🎯 **يكتشف**: SQL Injection, Weak Encryption, Hardcoded Credentials, Architectural Violations  
        👤 **Human-in-the-Loop**: يقترح، لكن المطور البشري يقرر
        """
    )
    
    with gr.Row():
        with gr.Column(scale=2):
            input_box = gr.Textbox(
                label="📝 أدخل الكود أو المستند للمراجعة",
                placeholder="الصق هنا Pull Request، كود، أو وثيقة معمارية...",
                lines=15,
                value=sample_code
            )
            analyze_btn = gr.Button("🚀 بدء التحليل الذكي", variant="primary", size="lg")
        
        with gr.Column(scale=3):
            summary_box = gr.Markdown(label="📊 الملخص العام")
            violations_box = gr.Markdown(label="🔎 المخالفات")
            rag_box = gr.Markdown(label="📚 القواعد المسترجعة (RAG)")
            ai_box = gr.Markdown(label="🤖 التحليل الذكي")
    
    analyze_btn.click(
        fn=analyze_document,
        inputs=[input_box],
        outputs=[summary_box, violations_box, rag_box, ai_box]
    )
    
    gr.Markdown(
        """
        ---
        ### 🏗️ البنية المعمارية
        ```
        Core Logic (Python نقي) → Vector DB (ChromaDB) → Local Qwen → Human Approval
        ```
        
        ### 💡 جرب هذه الأمثلة:
        - كود يحتوي على SQL Injection
        - وثيقة معمارية تستخدم نمط Monolithic
        - كود يخزن كلمات المرور بـ MD5
        
        🔗 [المستودع على GitHub](https://github.com/moez-IT-DEV/rag-document-assistant)
        """
    )

return demo
