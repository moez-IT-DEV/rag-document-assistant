from typing import List
from .models import DocumentAnalysisResult, ArchitectureRule, RiskLevel

# قائمة بالكلمات المفتاحية التي تشير إلى مخاطر أمنية عالية
SECURITY_KEYWORDS = ["تشفير", "جدار حماية", "بدون تشفير", "أمان", "security", "encryption", "firewall"]

def check_architecture_rules(text: str, rules: List[ArchitectureRule], doc_name: str) -> DocumentAnalysisResult:
    """
    دالة نقية تتحقق من النصوص بناءً على قواعد محددة مسبقاً.
    تضيف مخالفة واحدة فقط لكل قاعدة، وترفع مستوى الخطورة إذا وجدت كلمات أمنية.
    """
    violations = []
    max_risk = RiskLevel.LOW
    
    text_lower = text.lower()
    
    for rule in rules:
        # نتحقق مما إذا كانت أي كلمة مفتاحية موجودة في النص
        rule_violated = any(keyword.lower() in text_lower for keyword in rule.keywords_to_check)
        
        if rule_violated:
            violations.append(f"مخالفة محتملة للقاعدة ({rule.rule_id}): {rule.description}")
            
            # منطق محسّن لتحديد مستوى الخطورة:
            # نرفع الخطورة إلى HIGH إذا وجدت كلمات أمنية في النص أو في وصف القاعدة
            has_security_context = (
                any(sec_word in text_lower for sec_word in SECURITY_KEYWORDS) or
                "أمان" in rule.description or 
                "security" in rule.description.lower()
            )
            
            if has_security_context:
                max_risk = RiskLevel.HIGH
            elif max_risk == RiskLevel.LOW:
                max_risk = RiskLevel.MEDIUM

    return DocumentAnalysisResult(
        document_name=doc_name,
        extracted_text_length=len(text),
        violations=violations,
        risk_level=max_risk,
        requires_human_approval=(max_risk in [RiskLevel.MEDIUM, RiskLevel.HIGH])
    )
