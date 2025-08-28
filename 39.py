def list_to_integer(lst):
    return int(''.join(map(str, lst)))

print(list_to_integer([11, 33, 50]))  # 113350
