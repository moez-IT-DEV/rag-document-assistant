import pytest
from core.models import ArchitectureRule
from core.rule_checker import check_architecture_rules

def test_rule_checker_detects_violations():
    # 1. Arrange (التجهيز)
    sample_text = "هذا النظام يستخدم قاعدة بيانات خارجية بدون تشفير، ولا يوجد جدار حماية."
    rules = [
        ArchitectureRule(
            rule_id="SEC-01",
            description="يجب تشفير جميع قواعد البيانات الخارجية",
            keywords_to_check=["قاعدة بيانات خارجية", "بدون تشفير"]
        ),
        ArchitectureRule(
            rule_id="SEC-02",
            description="يجب وجود جدار حماية",
            keywords_to_check=["جدار حماية"]
        )
    ]
    
    # 2. Act (التنفيذ)
    result = check_architecture_rules(sample_text, rules, "test_doc.md")
    
    # 3. Assert (التحقق)
    assert result.extracted_text_length > 0
    assert len(result.violations) == 2
    assert result.risk_level.value == "high"
    assert result.requires_human_approval is True
