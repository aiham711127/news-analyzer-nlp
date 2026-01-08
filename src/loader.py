import spacy
import os

def load_nlp_model(model_name="en_core_web_sm"):
    """تحميل موديل spaCy مع معالجة الأخطاء"""
    try:
        return spacy.load(model_name)
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return None

def read_file(file_path):
    
    # الحصول على المسار المطلق لمجلد المشروع الحالي
    current_dir = os.path.dirname(os.path.abspath(__file__)) # مسار src
    project_root = os.path.dirname(current_dir) # العودة للمجلد الرئيسي
    
    full_path = os.path.join(project_root, file_path)
    
    """قراءة نص من ملف مع التأكد من وجوده"""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"❌ File not found: {file_path}")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


