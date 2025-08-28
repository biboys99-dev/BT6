def concat_list_with_range(lst, n):
    return [f"{char}{i}" for i in range(1, n+1) for char in lst]

print(concat_list_with_range(['p', 'q'], 5))
