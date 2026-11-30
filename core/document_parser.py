import os

def extract_text_from_file(file_path: str) -> str:
    """
    دالة نقية لاستخراج النص من الملفات.
    ملاحظة: في المرحلة الحالية نقرأ النصوص البسيطة، يمكن توسيعها لاحقاً لـ PDF/Markdown
    دون التأثير على باقي النظام.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"الملف غير موجود: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()
