import re

def count_words(text):
    words = re.findall(r"\w+(?:['’ʼ-]\w+)*", text.lower())
    result = {}
    for word in words:
        result[word] = result.get(word, 0) + 1
    return result

text = input("Введіть текст: ")

counts = count_words(text)
frequent = [word for word, count in counts.items() if count > 3]

print("Словник:", counts)
print("Слова, що зустрічаються більше 3 разів:", frequent)