def odd_index_items(lst):
    return [lst[i] for i in range(len(lst)) if i % 2 == 1]

print(odd_index_items([10, 20, 30, 40, 50]))
