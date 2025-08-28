def compare_lists(list1, list2):
    missing = set(list1) - set(list2)
    additional = set(list2) - set(list1)
    return list(missing), list(additional)

l1 = ['a', 'b', 'c', 'd', 'e', 'f']
l2 = ['d', 'e', 'f', 'g', 'h']
missing, additional = compare_lists(l1, l2)
print("Missing in second list:", missing)
print("Additional in second list:", additional)
