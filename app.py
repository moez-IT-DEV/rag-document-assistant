import gradio as gr
from core.models import ArchitectureRule
from agents.orchestrator import ArchitectureOrchestrator
from integrations.vector_db import VectorDatabase

def initialize_vector_db():
    vector_db = VectorDatabase()
    vector_db.clear_collection()
    company_rules = [
        {"id": "SEC-001", "text": "يجب تشفير جميع قواعد البيانات الخارجية باستخدام AES-256 على الأقل.", "metadata": {"category": "security"}},
        {"id": "SEC-002", "text": "يجب وجود جدار حماية بين الشبكات الداخلية والخارجية.", "metadata": {"category": "security"}},
        {"id": "SEC-003", "text": "كلمات المرور يجب أن تكون مشفرة باستخدام bcrypt أو Argon2. ممنوع MD5.", "metadata": {"category": "security"}},
        {"id": "ARCH-001", "text": "التطبيقات الكبيرة يجب أن تستخدم نمط Microservices.", "metadata": {"category": "architecture"}},
        {"id": "CODE-001", "text": "الدوال العامة يجب أن تحتوي على Type Hints و Docstrings.", "metadata": {"category": "code_quality"}}
    ]
    vector_db.add_rules(company_rules)
    return vector_db

TRADITIONAL_RULES = [
    ArchitectureRule(rule_id="SEC-01", description="تشفير قواعد البيانات", keywords_to_check=["mysql://", "password"]),
    ArchitectureRule(rule_id="SEC-02", description="خوارزميات تشفير قوية", keywords_to_check=["md5", "sha1"]),
    ArchitectureRule(rule_id="CODE-01", description="تجنب SQL Injection", keywords_to_check=["f\"SELECT", "f\"INSERT"])
]

def analyze_document(document_text: str):
    if not document_text.strip():
        return "⚠️ الرجاء إدخال نص", "", "", ""
    try:
        vector_db = initialize_vector_db()
        orchestrator = ArchitectureOrchestrator(vector_db=vector_db)
        result = orchestrator.analyze_document(document_text, "user_doc.md", TRADITIONAL_RULES)
        
        core = result["core_analysis"]
        summary = f"📄 **المستند:** {core.document_name}\n🔍 **المخالفات:** {len(core.violations)}\n⚠️ **الخطورة:** {core.risk_level.value.upper()}\n👤 **موافقة بشرية:** {'نعم ✅' if core.requires_human_approval else 'لا ❌'}"
        
        violations_text = "**🔎 المخالفات (Core Logic):**\n" + "\n".join([f"{i}. {v}" for i, v in enumerate(core.violations, 1)]) if core.violations else "✅ لا توجد مخالفات"
        rag_text = "**📚 القواعد المسترجعة (RAG):**\n" + "\n".join([f"{i}. [{r['id']}] {r['text']}" for i, r in enumerate(result["rag_context"], 1)]) if result["rag_context"] else "ℹ️ لا توجد قواعد ذات صلة"
        ai_text = f"**🤖 التحليل الذكي (Qwen):**\n\n{result['ai_summary']}"
        
        return summary, violations_text, rag_text, ai_text
    except Exception as e:
        return f"❌ خطأ: {str(e)}", "", "", ""

def create_interface():
    sample_code = "def login(password):\n    hashed = hashlib.md5(password.encode()).hexdigest()\n    query = f\"SELECT * FROM users WHERE password='{hashed}'\""
    
    with gr.Blocks(title="Local RAG Reviewer", theme=gr.themes.Soft()) as demo:
        gr.Markdown("# 🏗️ Local RAG Security & Architecture Reviewer\n🔒 خصوصية 100% | يعمل محلياً عبر Qwen + Ollama")
        with gr.Row():
            with gr.Column(scale=2):
                input_box = gr.Textbox(label="📝 أدخل الكود أو المستند", lines=10, value=sample_code)
                analyze_btn = gr.Button("🚀 بدء التحليل", variant="primary")
            with gr.Column(scale=3):
                summary_box = gr.Markdown(label="📊 الملخص")
                violations_box = gr.Markdown(label="🔎 المخالفات")
                rag_box = gr.Markdown(label="📚 قواعد RAG")
                ai_box = gr.Markdown(label="🤖 تحليل Qwen")
        
        analyze_btn.click(fn=analyze_document, inputs=[input_box], outputs=[summary_box, violations_box, rag_box, ai_box])
    return demo

if __name__ == "__main__":
    print("🚀 جاري تشغيل الواجهة...")
    demo = create_interface()
    demo.launch(server_name="127.0.0.1", server_port=7860, share=True)
