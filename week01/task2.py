text = "Price change in Germany. Price change in France. Germany price is higher"

def word_counts(text):
    words = {}
    for w in text.split():
        word = w.lower().replace(".","")
        words[word] = words.get(word,0) + 1
    return words

def top_words(words, n=3):
    sorted_words = sorted(words.items(), key=lambda item: item[1], reverse = True)
    top3_words = sorted_words[:n]
    for word, count in top3_words:
        print(f"{word}: {count}")

words = word_counts(text)
top_words(words)