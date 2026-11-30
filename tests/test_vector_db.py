import pytest
from integrations.vector_db import VectorDatabase

def test_vector_db_add_and_search():
    # 1. Arrange
    db = VectorDatabase(collection_name="test_collection", persist_directory="./test_chroma_db")
    db.clear_collection()  # تنظيف قبل الاختبار
    
    rules = [
        {
            "id": "rule_1",
            "text": "يجب تشفير جميع قواعد البيانات الخارجية باستخدام AES-256",
            "metadata": {"category": "security"}
        },
        {
            "id": "rule_2",
            "text": "يجب استخدام نمط Microservices للتطبيقات الكبيرة",
            "metadata": {"category": "architecture"}
        },
        {
            "id": "rule_3",
            "text": "يجب وجود جدار حماية بين الشبكات الداخلية والخارجية",
            "metadata": {"category": "security"}
        }
    ]
    
    # 2. Act - إضافة القواعد
    db.add_rules(rules)
    
    # 3. Act - البحث عن قواعد متعلقة بالتشفير
    results = db.search_similar_rules("كيف نحمي قاعدة البيانات؟", n_results=2)
    
    # 4. Assert
    assert len(results) > 0
    assert len(results) <= 2
    # يجب أن تكون القواعد الأمنية في النتائج
    assert any("تشفير" in r['text'] or "جدار حماية" in r['text'] for r in results)
    
    # تنظيف بعد الاختبار
    db.clear_collection()
