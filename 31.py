def count_in_range(lst, min_val, max_val):
    return len([x for x in lst if min_val <= x <= max_val])

print(count_in_range([1, 5, 10, 15, 20], 5, 15))
