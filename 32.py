def contains_sublist(main, sub):
    for i in range(len(main) - len(sub) + 1):
        if main[i:i+len(sub)] == sub:
            return True
    return False

print(contains_sublist([1, 2, 3, 4, 5], [2, 3]))  # True
