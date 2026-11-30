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
    
    # Mock للـ LLM (لا نريد استدعاء Ollama الحقيقي في الاختبار)
    mock_llm = Mock()
    mock_llm.summarize_violations.return_value = "تم اكتشاف مخالفة أمنية خطيرة."
    
    orchestrator = ArchitectureOrchestrator(llm=mock_llm)
    
    # 2. Act
    result = orchestrator.analyze_document(sample_text, "test.md", rules)
    
    # 3. Assert
    assert result["core_analysis"].violations is not None
    assert len(result["core_analysis"].violations) > 0
    assert result["ai_summary"] == "تم اكتشاف مخالفة أمنية خطيرة."
    assert result["requires_human_approval"] is True
    assert result["status"] == "pending_approval"
    
    # التحقق من أن LLM تم استدعاؤه
    mock_llm.summarize_violations.assert_called_once()
