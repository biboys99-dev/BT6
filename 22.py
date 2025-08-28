def find_index(lst, item):
    return lst.index(item) if item in lst else -1

print(find_index([10, 20, 30, 40], 30))
