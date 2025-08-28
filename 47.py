def insert_before_each(lst, element):
    result = []
    for item in lst:
        result.append(element)
        result.append(item)
    return result

print(insert_before_each([1, 2, 3], 0))  # [0,1,0,2,0,3]
