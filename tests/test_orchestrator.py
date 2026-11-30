import pytest
from unittest.mock import Mock
from core.models import ArchitectureRule
from agents.orchestrator import ArchitectureOrchestrator

def test_orchestrator_combines_core_and_llm():
    # 1. Arrange
    sample_text = "هذا النظام يستخدم قاعدة بيانات خارجية بدون تشفير."
    rules = [
        ArchitectureRule(
            rule_id="SEC-01",
            description="يجب تشفير جميع قواعد البيانات الخارجية",
            keywords_to_check=["قاعدة بيانات خارجية", "بدون تشفير"]
        )
    ]
    
    # Mock للـ LLM (نضع Mock لكلا الدالتين)
    mock_llm = Mock()
    mock_llm.summarize_violations.return_value = "تم اكتشاف مخالفة أمنية خطيرة."
    mock_llm.analyze_with_context.return_value = "تم اكتشاف مخالفة أمنية خطيرة."
    
    # Mock للـ Vector DB (لتجنب استخدام ChromaDB حقيقي في الاختبار)
    mock_vector_db = Mock()
    mock_vector_db.search_similar_rules.return_value = []  # لا توجد قواعد مسترجعة
    
    orchestrator = ArchitectureOrchestrator(llm=mock_llm, vector_db=mock_vector_db)
    
    # 2. Act
    result = orchestrator.analyze_document(sample_text, "test.md", rules)
    
    # 3. Assert
    assert result["core_analysis"].violations is not None
    assert len(result["core_analysis"].violations) > 0
    assert result["ai_summary"] == "تم اكتشاف مخالفة أمنية خطيرة."
    assert result["requires_human_approval"] is True
    assert result["status"] == "pending_approval"
    
    # التحقق من أن LLM تم استدعاؤه (summarize_violations لأن similar_rules فارغة)
    mock_llm.summarize_violations.assert_called_once()
