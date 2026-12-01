from core.models import ArchitectureRule
from agents.orchestrator import ArchitectureOrchestrator
from integrations.vector_db import VectorDatabase

def main():
    print("🚀 بدء تشغيل نظام RAG لمراجعة الأكواد والأمن السيبراني...")
    
    # 1. تهيئة قاعدة البيانات المتجهة وإضافة قواعد الشركة
    vector_db = VectorDatabase()
    vector_db.clear_collection()  # تنظيف للعرض التوضيحي
    
    company_rules = [
        {
            "id": "SEC-001",
            "text": "يجب تشفير جميع قواعد البيانات الخارجية باستخدام AES-256 على الأقل. لا يُسمح بتخزين البيانات الحساسة (PII) بدون تشفير. يجب تدوير المفاتيح كل 90 يوماً.",
            "metadata": {"category": "security", "priority": "critical", "type": "data_protection"}
        },
        {
            "id": "SEC-002",
            "text": "يجب وجود جدار حماية (Firewall) بين جميع الشبكات الداخلية والخارجية. لا اتصال مباشر مسموح به من الإنترنت إلى قواعد البيانات. يجب استخدام VPN للوصول الإداري.",
            "metadata": {"category": "security", "priority": "critical", "type": "network_security"}
        },
        {
            "id": "SEC-003",
            "text": "جميع كلمات المرور يجب أن تكون مشفرة باستخدام bcrypt أو Argon2. لا يُسمح بتخزين كلمات المرور كنص صريح (plaintext) أو باستخدام MD5/SHA1.",
            "metadata": {"category": "security", "priority": "high", "type": "authentication"}
        },
        {
            "id": "ARCH-001",
            "text": "التطبيقات الكبيرة يجب أن تستخدم نمط Microservices. الأنظمة Monolithic مرفوضة للتطبيقات الجديدة. يجب فصل طبقة العرض عن طبقة الأعمال عن طبقة البيانات.",
            "metadata": {"category": "architecture", "priority": "high", "type": "design_pattern"}
        },
        {
            "id": "ARCH-002",
            "text": "يجب استخدام Dependency Injection لجميع الخدمات الخارجية. لا يُسمح بإنشاء dependencies مباشرة داخل الكلاس. يجب استخدام Interface Segregation Principle.",
            "metadata": {"category": "architecture", "priority": "medium", "type": "code_structure"}
        },
        {
            "id": "CODE-001",
            "text": "جميع الدوال العامة (public functions) يجب أن تحتوي على Type Hints و Docstrings. يجب ألا تتجاوز الدالة 50 سطراً. يجب تجنب التداخل (nesting) أكثر من 3 مستويات.",
            "metadata": {"category": "code_quality", "priority": "medium", "type": "code_review"}
        },
        {
            "id": "CODE-002",
            "text": "يجب استخدام Exception Handling مناسب. لا يُسمح بـ 'except:' عام. يجب تسجيل جميع الاستثناءات في نظام مركزي (Centralized Logging).",
            "metadata": {"category": "code_quality", "priority": "medium", "type": "error_handling"}
        },
        {
            "id": "PERF-001",
            "text": "يجب استخدام Cache (Redis أو Memcached) لجميع الاستعلامات المتكررة. الاستعلامات المباشرة لقاعدة البيانات في loops ممنوعة. يجب استخدام Connection Pooling.",
            "metadata": {"category": "performance", "priority": "medium", "type": "optimization"}
        }
    ]
    
    vector_db.add_rules(company_rules)
    print(f"✅ تم إضافة {len(company_rules)} قاعدة معمارية وأمنية إلى قاعدة المعرفة")
    
    # 2. تعريف القواعد التقليدية (للمقارنة مع RAG)
    traditional_rules = [
        ArchitectureRule(
            rule_id="SEC-01",
            description="يجب تشفير جميع قواعد البيانات الخارجية",
            keywords_to_check=["قاعدة بيانات خارجية", "بدون تشفير", "mysql://", "password"]
        ),
        ArchitectureRule(
            rule_id="SEC-02",
            description="يجب استخدام خوارزميات تشفير قوية",
            keywords_to_check=["md5", "sha1", "plaintext"]
        ),
        ArchitectureRule(
            rule_id="CODE-01",
            description="يجب تجنب SQL Injection",
            keywords_to_check=["f\"SELECT", "f\"INSERT", "f\"UPDATE", "f\"DELETE"]
        )
    ]
    
    # 3. نص المستند/الكود المراد تحليله (محاكاة Pull Request حقيقي)
    document_text = """
# Pull Request: User Authentication Module

## الوصف:
تم إضافة وحدة مصادقة المستخدمين الجديدة.

## الكود:
```python
import hashlib
from database import get_connection

def register_user(username, password, email):
    # حفظ المستخدم في قاعدة البيانات
    conn = get_connection("mysql://admin:password123@db.example.com/users")
    
    # تشفير كلمة المرور
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    
    # حفظ البيانات
    query = f"INSERT INTO users (username, password, email) VALUES ('{username}', '{hashed_password}', '{email}')"
    conn.execute(query)
    
    return {"status": "success", "user_id": conn.last_insert_id()}

def login_user(username, password):
    conn = get_connection("mysql://admin:password123@db.example.com/users")
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{hashed_password}'"
    user = conn.execute(query).fetchone()
    
    if user:
        return {"status": "success", "token": "hardcoded_token_12345"}
    else:
        return {"status": "failed"}
