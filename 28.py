def second_largest(lst):
    return sorted(set(lst))[-2]

print(second_largest([1, 2, 3, 4, 4]))
