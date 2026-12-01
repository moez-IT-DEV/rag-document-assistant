
```python
import ollama
from typing import Optional, List

class LocalLLM:
    """
    غلاف (Wrapper) للتواصل مع النموذج المحلي عبر Ollama.
    هذا هو المكان الوحيد الذي يعتمد على مكتبة Ollama.
    """
    
    def __init__(self, model_name: str = "qwen2.5-coder:7b"):
        self.model_name = model_name
    
    def generate_analysis(self, prompt: str) -> str:
        """
        يرسل prompt إلى النموذج المحلي ويُرجع الرد.
        """
        try:
            response = ollama.chat(
                model=self.model_name,
                messages=[
                    {
                        'role': 'system',
                        'content': 'أنت خبير في مراجعة الأكواد والأمن السيبراني والهندسة المعمارية للبرمجيات. أجب بدقة واختصار.'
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
        """
        يلخص المخالفات المكتشفة باستخدام الذكاء الاصطناعي.
        """
        if not violations:
            return f"المستند '{document_name}' لا يحتوي على مخالفات معمارية أو أمنية."
        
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
        """
        يحلل المستند/الكود باستخدام السياق المسترجع من قاعدة البيانات المتجهة.
        يركز على: الهندسة المعمارية + الأمن السيبراني + جودة الكود.
        """
        if not similar_rules:
            return "لم يتم العثور على قواعد ذات صلة في قاعدة المعرفة."
        
        # بناء السياق من القواعد المسترجعة
        context_rules = "\n\n".join([
            f"القاعدة {i+1} ({rule['id']}) - [{rule.get('metadata', {}).get('category', 'unknown')}]:\n{rule['text']}"
            for i, rule in enumerate(similar_rules)
        ])
        
        prompt = f"""
أنت خبير في مراجعة الأكواد والأمن السيبراني والهندسة المعمارية للبرمجيات.

القواعد والمعايير ذات الصلة بالمستند/الكود:
{context_rules}

المستند/الكود المراد مراجعته:
{document_text}

المطلوب منك (بشكل منظم):

1. 🔴 المخالفات الحرجة (Critical Violations):
   - اذكر أي مخالفات أمنية أو معمارية خطيرة.
   - إذا لم توجد، اكتب "لا توجد".

2. 🟡 نقاط الضعف (Weaknesses):
   - اذكر أي مشاكل في جودة الكود أو الأداء.
   - إذا لم توجد، اكتب "لا توجد".

3. 💡 التوصيات (Recommendations):
   - قدم 2-3 توصيات محددة وقابلة للتنفيذ.
   - رتبها حسب الأولوية.

4. ✅ النقاط الإيجابية (Positives):
   - اذكر ما هو جيد في المستند/الكود (إن وجد).

أجب بدقة واختصار باللغة العربية. استخدم رموز Emoji للتنظيم.
"""
        return self.generate_analysis(prompt)
