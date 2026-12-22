from collections import Counter

sentence = "python is easy python is powerful"

word_count = Counter(sentence.split())

print(word_count)