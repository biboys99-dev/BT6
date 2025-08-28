def generate_groups(start, count):
    return [list(range(i, i+5)) for i in range(start, start + count * 5, 5)]

print(generate_groups(1, 3))  # [[1,2,3,4,5], [6,7,8,9,10], [11,12,13,14,15]]
