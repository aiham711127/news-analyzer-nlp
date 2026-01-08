import json
from src.loader import load_nlp_model, read_file
from src.processor import TextProcessor

def main():

    nlp = load_nlp_model()
    text = read_file("data/news_story.txt")

    processor = TextProcessor(nlp)

    nouns = processor.get_pos_tags(text, "NOUN")
    orgs = processor.get_entities(text, "ORG")
    lemmas = processor.get_lemmas(text)
    sentences = processor.get_sentences(text)

    # طباعة نتائج سريعة
    print(f"Total Nouns: {len(nouns)}")
    print(f"Organizations: {orgs[:5]}")

    # حفظ JSON
    output = {
        "total_nouns": len(nouns),
        "nouns": nouns,
        "organizations": orgs,
        "lemmas": lemmas[:50],
        "sentences": sentences
    }

    with open("data/results.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)

    print("✅ Results saved in data/results.json")

if __name__ == "__main__":
    main()
