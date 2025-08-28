def circularly_identical(list1, list2):
    return len(list1) == len(list2) and any(
        list1 == list2[i:] + list2[:i] for i in range(len(list2))
    )

print(circularly_identical([10, 20, 30], [20, 30, 10]))  # True
