def remove_elements(lst):
    return [lst[i] for i in range(len(lst)) if i not in (0, 4, 5)]

sample = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
print(remove_elements(sample))  # ['Green', 'White', 'Black']
