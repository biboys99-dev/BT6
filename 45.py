def unique_sorted_array(pairs):
    return sorted(set().union(*pairs))

print(unique_sorted_array([(1, 3), (2, 1), (5, 3)]))  # Output: [1, 2, 3, 5]
