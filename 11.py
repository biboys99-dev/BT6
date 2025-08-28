def has_common_member(list1, list2):
    return any(elem in list2 for elem in list1)

print(has_common_member([1, 2, 3], [4, 5, 3]))  # True
