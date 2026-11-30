import chromadb
from typing import List, Dict, Optional

class VectorDatabase:
    """
    طبقة معزولة للتفاعل مع قاعدة البيانات المتجهة (ChromaDB محلياً).
    هذا الكلاس لا يعرف شيئاً عن Qwen أو LangChain.
    """
    
    def __init__(self, collection_name: str = "architecture_rules", persist_directory: str = "./chroma_db"):
        # عميل ChromaDB محلي (يُحفظ على القرص)
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"description": "قواعد الهندسة المعمارية للشركة"}
        )
    
    def add_rules(self, rules: List[Dict]) -> None:
        """
        يضيف قواعد معمارية إلى قاعدة البيانات المتجهة.
        كل قاعدة يجب أن تحتوي على: id, text, metadata
        """
        if not rules:
            return
        
        ids = [rule["id"] for rule in rules]
        documents = [rule["text"] for rule in rules]
        metadatas = [rule.get("metadata", {}) for rule in rules]
        
        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )
    
    def search_similar_rules(self, query: str, n_results: int = 3) -> List[Dict]:
        """
        يبحث عن القواعد الأكثر تشابهاً مع الاستعلام.
        يُرجع قائمة من القواميس تحتوي على: id, text, distance
        """
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        # تحويل النتائج إلى صيغة أبسط
        formatted_results = []
        if results and results['documents']:
            for i, doc in enumerate(results['documents'][0]):
                formatted_results.append({
                    "id": results['ids'][0][i],
                    "text": doc,
                    "metadata": results['metadatas'][0][i] if results['metadatas'] else {},
                    "distance": results['distances'][0][i] if results['distances'] else None
                })
        
        return formatted_results
    
    def clear_collection(self) -> None:
        """يمسح جميع البيانات في المجموعة (للاختبار فقط)."""
        self.client.delete_collection(self.collection.name)
        self.collection = self.client.get_or_create_collection(name=self.collection.name)
