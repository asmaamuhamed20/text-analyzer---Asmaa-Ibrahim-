import re                          # ٍRegular Expressions library
from collections import Counter

def analyze_text(text):
    words = re.findall(r'\b\w+\b', text.lower())
    sentences = re.split(r'[.!?]+', text)
    sentences = [s for s in sentences if s.strip()]

    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "top_10_words": Counter(words).most_common(10)
    }

if __name__ == "__main__":
    with open("sample_text.txt", "r", encoding="utf-8") as file:
        text = file.read()

    stats = analyze_text(text)

    print("Word Count:", stats["word_count"])
    print("Sentence Count:", stats["sentence_count"])
    print("Top 10 Words:")
    for word, count in stats["top_10_words"]:
        print(f"{word}: {count}")
