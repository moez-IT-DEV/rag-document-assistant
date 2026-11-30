from typing import List, Optional
from core.models import ArchitectureRule, DocumentAnalysisResult
from core.rule_checker import check_architecture_rules
from agents.local_llm import LocalLLM
from integrations.vector_db import VectorDatabase

class ArchitectureOrchestrator:
    """
    المنسّق الذكي الذي يجمع بين:
    1. Core Logic (قواعد التحقق النقية)
    2. Vector DB (RAG - استرجاع القواعد ذات الصلة)
    3. Local LLM (التحليل الذكي المحلي)
    """
    
    def __init__(
        self, 
        llm: Optional[LocalLLM] = None,
        vector_db: Optional[VectorDatabase] = None
    ):
        self.llm = llm or LocalLLM()
        self.vector_db = vector_db or VectorDatabase()
    
    def analyze_document(
        self, 
        document_text: str, 
        document_name: str,
        rules: List[ArchitectureRule]
    ) -> dict:
        """
        يحلل المستند باستخدام:
        1. Core Logic (كلمات مفتاحية)
        2. RAG (بحث دلالي في قاعدة المعرفة)
        3. LLM (تحليل ذكي)
        """
        # 1. تشغيل Core Logic (بدون AI)
        core_result = check_architecture_rules(document_text, rules, document_name)
        
        # 2. استرجاع القواعد ذات الصلة من Vector DB (RAG)
        similar_rules = self.vector_db.search_similar_rules(document_text, n_results=3)
        
        # 3. تشغيل LLM مع السياق المسترجع
        if similar_rules:
            ai_summary = self.llm.analyze_with_context(document_text, similar_rules)
        else:
            ai_summary = self.llm.summarize_violations(core_result.violations, document_name)
        
        # 4. تجميع النتيجة النهائية
        return {
            "core_analysis": core_result,
            "rag_context": similar_rules,
            "ai_summary": ai_summary,
            "requires_human_approval": core_result.requires_human_approval,
            "status": "pending_approval" if core_result.requires_human_approval else "approved"
        }
