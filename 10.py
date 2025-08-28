def long_words(words, n):
    return [word for word in words if len(word) > n]

print(long_words(['hello', 'hi', 'Python', 'code'], 3))
