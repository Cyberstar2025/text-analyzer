import sys
from collections import Counter
import re

# Daftar kata positif dan negatif sederhana
POSITIVE_WORDS = {"good", "happy", "great", "excellent", "love", "nice", "positive"}
NEGATIVE_WORDS = {"bad", "sad", "terrible", "hate", "awful", "negative", "poor"}

def analyze(filename):
    with open(filename, encoding='utf-8') as f:
        text = f.read().lower()

    words = re.findall(r"\b[a-z0-9']+\b", text)
    total_words = len(words)
    freq = Counter(words)

    # === Fitur tambahan ===
    # Persentase kemunculan kata
    print("=== Word Frequency Percentage ===")
    for word, count in freq.most_common(10):
        percent = (count / total_words) * 100
        print(f"{word}: {count} ({percent:.2f}%)")
    
    # Cari kata tertentu
    search_word = input("\nMasukkan kata yang ingin dicari: ").lower()
    occurrences = freq[search_word]
    print(f"'{search_word}' ditemukan sebanyak {occurrences} kali.\n")

    # Analisis sentimen sederhana
    positive_count = sum(freq[w] for w in POSITIVE_WORDS if w in freq)
    negative_count = sum(freq[w] for w in NEGATIVE_WORDS if w in freq)

    if positive_count > negative_count:
        sentiment = "Positif 😊"
    elif negative_count > positive_count:
        sentiment = "Negatif 😞"
    else:
        sentiment = "Netral 😐"

    print("Analisis sentimen sederhana:", sentiment)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 analyzer_plus2.py file.txt")
    else:
        analyze(sys.argv[1])
