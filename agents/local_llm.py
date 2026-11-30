import ollama
from typing import Optional, List

class LocalLLM:

    
    def __init__(self, model_name: str = "qwen2.5-coder:7b"):
        self.model_name = model_name
    
    def generate_analysis(self, prompt: str) -> str:
       
        try:
            response = ollama.chat(
                model=self.model_name,
                messages=[
                    {
                        'role': 'system',
                        'content': 'أنت مساعد هندسي متخصص في مراجعة الوثائق المعمارية. أجب بدقة واختصار.'
                    },
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ]
            )
            return response['message']['content']
        except Exception as e:
            return f"خطأ في التواصل مع النموذج المحلي: {str(e)}"
    
    def summarize_violations(self, violations: List[str], document_name: str) -> str:
     
        if not violations:
            return f"المستند '{document_name}' لا يحتوي على مخالفات معمارية."
        
        violations_text = "\n".join([f"- {v}" for v in violations])
        prompt = f"""
المستند: {document_name}
عدد المخالفات المكتشفة: {len(violations)}

المخالفات:
{violations_text}

المطلوب:
1. لخص هذه المخالفات في 2-3 جمل واضحة.
2. اقترح إجراءً واحداً فورياً لمعالجتها.
"""
        return self.generate_analysis(prompt)
    
    def analyze_with_context(self, document_text: str, similar_rules: List[dict]) -> str:
      
        if not similar_rules:
            return "لم يتم العثور على قواعد معمارية ذات صلة في قاعدة المعرفة."
        
        # بناء السياق من القواعد المسترجعة
        context_rules = "\n\n".join([
            f"القاعدة {i+1} ({rule['id']}):\n{rule['text']}"
            for i, rule in enumerate(similar_rules)
        ])
        
        prompt = f"""
أنت مساعد هندسي متخصص في مراجعة الوثائق المعمارية.

القواعد المعمارية ذات الصلة بالمستند:
{context_rules}

المستند المراد تحليله:
{document_text}

المطلوب:
1. قارن المستند بالقواعد المعمارية أعلاه.
2. حدد أي مخالفات أو نقاط ضعف.
3. إذا لم توجد مخالفات، اذكر ذلك بوضوح.
4. قدم توصية واحدة محددة للتحسين.

أجب بدقة واختصار باللغة العربية.
"""
        return self.generate_analysis(prompt)
