import gradio as gr
from core.models import ArchitectureRule
from agents.orchestrator import ArchitectureOrchestrator
from integrations.vector_db import VectorDatabase

def initialize_vector_db():
    """تهيئة قاعدة البيانات المتجهة بالقواعد المعمارية والأمنية"""
    vector_db = VectorDatabase()
    vector_db.clear_collection()
    
    company_rules = [
        {"id": "SEC-001", "text": "يجب تشفير جميع قواعد البيانات الخارجية باستخدام AES-256 على الأقل. لا يُسمح بتخزين البيانات الحساسة (PII) بدون تشفير.", "metadata": {"category": "security", "priority": "critical"}},
        {"id": "SEC-002", "text": "يجب وجود جدار حماية (Firewall) بين جميع الشبكات الداخلية والخارجية. يجب استخدام VPN للوصول الإداري.", "metadata": {"category": "security", "priority": "critical"}},
        {"id": "SEC-003", "text": "جميع كلمات المرور يجب أن تكون مشفرة باستخدام bcrypt أو Argon2. لا يُسمح باستخدام MD5/SHA1.", "metadata": {"category": "security", "priority": "high"}},
        {"id": "ARCH-001", "text": "التطبيقات الكبيرة يجب أن تستخدم نمط Microservices. الأنظمة Monolithic مرفوضة للتطبيقات الجديدة.", "metadata": {"category": "architecture", "priority": "high"}},
        {"id": "CODE-001", "text": "جميع الدوال العامة يجب أن تحتوي على Type Hints و Docstrings. يجب ألا تتجاوز الدالة 50 سطراً.", "metadata": {"category": "code_quality", "priority": "medium"}},
        {"id": "CODE-002", "text": "يجب استخدام Exception Handling مناسب. لا يُسمح بـ 'except:' عام. يجب تسجيل جميع الاستثناءات.", "metadata": {"category": "code_quality", "priority": "medium"}}
    ]
    
    vector_db.add_rules(company_rules)
    return vector_db

TRADITIONAL_RULES = [
    ArchitectureRule(rule_id="SEC-01", description="يجب تشفير جميع قواعد البيانات الخارجية", keywords_to_check=["mysql://", "password", "بدون تشفير"]),
    ArchitectureRule(rule_id="SEC-02", description="يجب استخدام خوارزميات تشفير قوية", keywords_to_check=["md5", "sha1", "plaintext"]),
    ArchitectureRule(rule_id="CODE-01", description="يجب تجنب SQL Injection", keywords_to_check=["f\"SELECT", "f\"INSERT", "f\"UPDATE"])
]

def analyze_document(document_text: str):
    if not document_text.strip():
        return "⚠️ الرجاء إدخال نص للتحليل", "", "", ""
    
    try:
        vector_db = initialize_vector_db()
        orchestrator = ArchitectureOrchestrator(vector_db=vector_db)
        result = orchestrator.analyze_document(document_text, "user_document.md", TRADITIONAL_RULES)
        
        core = result["core_analysis"]
        summary = f"""📄 **المستند:** {core.document_name}
🔍 **عدد المخالفات:** {len(core.violations)}
⚠️ **مستوى الخطورة:** {core.risk_level.value.upper()}
👤 **يحتاج موافقة بشرية:** {'نعم ✅' if core.requires_human_approval else 'لا ❌'}
🤖 **الحالة:** {result['status']}"""
        
        violations_text = "**🔎 المخالفات المكتشفة (Core Logic):**\n\n" + "\n".join([f"{i}. {v}" for i, v in enumerate(core.violations, 1)]) if core.violations else "✅ **لم يتم اكتشاف مخالفات في Core Logic**"
        
        rag_text = "**📚 القواعد المسترجعة من قاعدة المعرفة (RAG):**\n\n" + "\n\n".join([f"{i}. **[{rule['id']}]** ({rule.get('metadata', {}).get('category', 'unknown')})\n   {rule['text']}" for i, rule in enumerate(result["rag_context"], 1)]) if result["rag_context"] else "ℹ️ لم يتم العثور على قواعد ذات صلة."
        
        ai_text = f"**🤖 التحليل الذكي (Qwen 2.5-Coder محلياً):**\n\n{result['ai_summary']}"
        
        return summary, violations_text, rag_text, ai_text
    except Exception as e:
        return f"❌ حدث خطأ: {str(e)}", "", "", ""

def create_interface():
    sample_code = """# Pull Request: User Authentication Module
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
