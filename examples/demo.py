from core.models import ArchitectureRule
from agents.orchestrator import ArchitectureOrchestrator
from integrations.vector_db import VectorDatabase

def main():
    print("🚀 بدء تشغيل نظام RAG المعماري...")
    
    # 1. تهيئة قاعدة البيانات المتجهة وإضافة قواعد الشركة
    vector_db = VectorDatabase()
    vector_db.clear_collection()  # تنظيف للعرض التوضيحي
    
    company_rules = [
        {
            "id": "SEC-001",
            "text": "يجب تشفير جميع قواعد البيانات الخارجية باستخدام AES-256 على الأقل. لا يُسمح بتخزين البيانات الحساسة بدون تشفير.",
            "metadata": {"category": "security", "priority": "high"}
        },
        {
            "id": "ARCH-001",
            "text": "التطبيقات الكبيرة يجب أن تستخدم نمط Microservices. الأنظمة Monolithic مرفوضة للتطبيقات الجديدة.",
            "metadata": {"category": "architecture", "priority": "medium"}
        },
        {
            "id": "SEC-002",
            "text": "يجب وجود جدار حماية (Firewall) بين جميع الشبكات الداخلية والخارجية. لا اتصال مباشر مسموح به.",
            "metadata": {"category": "security", "priority": "high"}
        },
        {
            "id": "PERF-001",
            "text": "يجب استخدام Cache (Redis أو Memcached) لجميع الاستعلامات المتكررة. الاستعلامات المباشرة لقاعدة البيانات ممنوعة.",
            "metadata": {"category": "performance", "priority": "medium"}
        }
    ]
    
    vector_db.add_rules(company_rules)
    print(f"✅ تم إضافة {len(company_rules)} قاعدة معمارية إلى قاعدة المعرفة")
    
    # 2. تعريف القواعد التقليدية (للمقارنة)
    traditional_rules = [
        ArchitectureRule(
            rule_id="SEC-01",
            description="يجب تشفير جميع قواعد البيانات الخارجية",
            keywords_to_check=["قاعدة بيانات خارجية", "بدون تشفير"]
        )
    ]
    
    # 3. نص المستند المراد تحليله
    document_text = """
    تقرير المعمارية الجديد:
    النظام يستخدم قاعدة بيانات خارجية بدون تشفير لتخزين بيانات المستخدمين.
    التطبيق مبني بنمط monolithic وسيتم توسيعه لاحقاً.
    لا يوجد جدار حماية بين السيرفرات.
    """
    
    # 4. تشغيل Orchestrator مع RAG
    orchestrator = ArchitectureOrchestrator(vector_db=vector_db)
    result = orchestrator.analyze_document(document_text, "architecture_report.md", traditional_rules)
    
    # 5. عرض النتائج
    print("\n" + "=" * 70)
    print("📊 نتيجة التحليل المعماري باستخدام RAG")
    print("=" * 70)
    
    print(f"\n📄 المستند: {result['core_analysis'].document_name}")
    print(f"🔍 عدد المخالفات (Core Logic): {len(result['core_analysis'].violations)}")
    print(f"⚠️ مستوى الخطورة: {result['core_analysis'].risk_level.value}")
    print(f"👤 يحتاج موافقة بشرية: {'نعم' if result['requires_human_approval'] else 'لا'}")
    
    print("\n📋 المخالفات المكتشفة (Core Logic):")
    for i, violation in enumerate(result['core_analysis'].violations, 1):
        print(f"  {i}. {violation}")
    
    print("\n🔎 القواعد المسترجعة من RAG:")
    for i, rule in enumerate(result['rag_context'], 1):
        print(f"  {i}. [{rule['id']}] {rule['text'][:80]}...")
    
    print("\n🤖 التحليل الذكي (Qwen محلياً + RAG):")
    print(f"  {result['ai_summary']}")
    print("=" * 70)

if __name__ == "__main__":
    main()
