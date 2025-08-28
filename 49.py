names = ["Black", "Red", "Maroon", "Yellow"]
codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]
result = [{'color_name': n, 'color_code': c} for n, c in zip(names, codes)]
print(result)
