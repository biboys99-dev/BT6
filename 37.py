def common_items(list1, list2):
    return list(set(list1) & set(list2))

print(common_items([1, 2, 3], [2, 3, 4]))
