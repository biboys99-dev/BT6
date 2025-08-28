def swap_adjacent(lst):
    for i in range(0, len(lst)-1, 2):
        lst[i], lst[i+1] = lst[i+1], lst[i]
    return lst

print(swap_adjacent([0, 1, 2, 3, 4, 5]))
