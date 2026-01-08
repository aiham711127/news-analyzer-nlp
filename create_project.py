import os

project_name = "news-analyzer-nlp"

structure = [
    f"{project_name}/data",
    f"{project_name}/src",
]

files = [
    f"{project_name}/data/news_story.txt",
    f"{project_name}/src/__init__.py",
    f"{project_name}/src/loader.py",
    f"{project_name}/src/processor.py",
    f"{project_name}/main.py",
    f"{project_name}/requirements.txt",
    f"{project_name}/README.md",
]

# إنشاء المجلدات
for folder in structure:
    os.makedirs(folder, exist_ok=True)

# إنشاء الملفات
for file in files:
    if not os.path.exists(file):
        with open(file, "w", encoding="utf-8") as f:
            f.write("")

print("✅ Project structure created successfully!")
