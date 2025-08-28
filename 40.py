from collections import defaultdict

def split_by_first_char(words):
    result = defaultdict(list)
    for word in words:
        result[word[0]].append(word)
    return dict(result)

print(split_by_first_char(["apple", "banana", "apricot", "blueberry", "cherry"]))
