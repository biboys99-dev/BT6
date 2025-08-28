def list_difference(list1, list2):
    return list(set(list1) - set(list2))

print(list_difference([1, 2, 3, 4], [2, 4]))
