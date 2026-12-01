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
    # إرجاع قائمة فارغة لتفعيل مسار summarize_violations
    mock_vector_db.search_similar_rules.return_value = []
    
    orchestrator = ArchitectureOrchestrator(llm=mock_llm, vector_db=mock_vector_db)
    
    # 2. Act
    result = orchestrator.analyze_document(sample_text, "test.md", rules)
    
    # 3. Assert
    assert result["core_analysis"].violations is not None
    assert len(result["core_analysis"].violations) > 0
    assert result["ai_summary"] == "تم اكتشاف مخالفة أمنية خطيرة."
    assert result["requires_human_approval"] is True
    assert result["status"] == "pending_approval"
    
    # التحقق من أن summarize_violations تم استدعاؤه (لأن similar_rules فارغة)
    mock_llm.summarize_violations.assert_called_once()
    mock_llm.analyze_with_context.assert_not_called()


def test_orchestrator_with_rag_context():
    """اختبار ثاني: عندما توجد قواعد مسترجعة من RAG"""
    # 1. Arrange
    sample_text = "هذا النظام يستخدم قاعدة بيانات خارجية بدون تشفير."
    rules = [
        ArchitectureRule(
            rule_id="SEC-01",
            description="يجب تشفير جميع قواعد البيانات الخارجية",
            keywords_to_check=["قاعدة بيانات خارجية", "بدون تشفير"]
        )
    ]
    
    # Mock للـ LLM
    mock_llm = Mock()
    mock_llm.analyze_with_context.return_value = "تحليل ذكي باستخدام السياق المسترجع."
    
    # Mock للـ Vector DB مع إرجاع قواعد مسترجعة
    mock_vector_db = Mock()
    mock_vector_db.search_similar_rules.return_value = [
        {
            "id": "SEC-001",
            "text": "يجب تشفير جميع قواعد البيانات الخارجية باستخدام AES-256",
            "metadata": {"category": "security"}
        }
    ]
    
    orchestrator = ArchitectureOrchestrator(llm=mock_llm, vector_db=mock_vector_db)
    
    # 2. Act
    result = orchestrator.analyze_document(sample_text, "test.md", rules)
    
    # 3. Assert
    assert result["ai_summary"] == "تحليل ذكي باستخدام السياق المسترجع."
    assert len(result["rag_context"]) == 1
    
    # التحقق من أن analyze_with_context تم استدعاؤه (لأن similar_rules غير فارغة)
    mock_llm.analyze_with_context.assert_called_once()
    mock_llm.summarize_violations.assert_not_called()
