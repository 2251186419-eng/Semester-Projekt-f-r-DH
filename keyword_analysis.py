import os
import zipfile

corpus_folder = "."

all_sentences = []

for zip_file in sorted(os.listdir(corpus_folder)):

    if zip_file.endswith(".zip"):

        zip_path = os.path.join(corpus_folder, zip_file)

        with zipfile.ZipFile(zip_path) as archive:

            for document_name in archive.namelist():

                with archive.open(document_name) as file:
                    text = file.read().decode("utf-8", errors="ignore")

                sentences = text.split("<eos>")

                for sentence in sentences:

                    sentence = sentence.strip()

                    if sentence:

                        all_sentences.append({
                            "decade": zip_file,
                            "document": document_name,
                            "sentence": sentence
                        })

print("Total sentences:", len(all_sentences))

#Aufgabe 2
keyword_file = "Wortfeldliste_2.txt"

keywords = []

with open(keyword_file, encoding="utf-16") as file:
    for line in file:
        word = line.strip()

        if word:
            keywords.append(word.lower())

print("Number of keywords:", len(keywords))
print("First ten keywords:", keywords[:10])

keyword_sentences = []

for item in all_sentences:

    sentence = item["sentence"]
    sentence_lower = sentence.lower()

    for keyword in keywords:

        words_in_sentence = sentence_lower.split()

        if keyword in words_in_sentence:

            keyword_sentences.append({
                "keyword": keyword,
                "decade": item["decade"],
                "document": item["document"],
                "sentence": sentence
        })
print("\nNumber of sentences containing keywords:", len(keyword_sentences))

for item in keyword_sentences[:10]:

    print("Keyword:", item["keyword"])

    print("Decade:", item["decade"])

    print("Document:", item["document"])

    print(item["sentence"])

    print("-----")


#Aufgabe 3
keyword_counts = {}

for keyword in keywords:
    keyword_counts[keyword] = 0

for item in all_sentences:

    sentence = item["sentence"]
    sentence_lower = sentence.lower()
    words_in_sentence = sentence_lower.split()

    for keyword in keywords:

        count = words_in_sentence.count(keyword)

        if count > 0:
            keyword_counts[keyword] += count

print("\nKeyword frequencies:\n")

for keyword, count in keyword_counts.items():
    print(keyword, count)


#Aufgabe 4
from collections import Counter

target_keyword = "oft"

context_words = []

for item in all_sentences:

    sentence = item["sentence"]

    words = []

    for line in sentence.splitlines():
        parts = line.split()

        if len(parts) >= 1:
            token = parts[0].lower()
            words.append(token)

    for i, word in enumerate(words):

        if word == target_keyword:

            start = max(0, i - 5)
            end = min(len(words), i + 6)

            context = words[start:end]

            context_words.extend(context)

counter = Counter(context_words)

print("\nMost common context words:\n")

for word, count in counter.most_common(20):
    print(word, count)