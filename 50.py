data = [
    {'name': 'John', 'age': 25},
    {'name': 'Alice', 'age': 30},
    {'name': 'Bob', 'age': 20}
]

sorted_data = sorted(data, key=lambda x: x['age'])
print(sorted_data)
