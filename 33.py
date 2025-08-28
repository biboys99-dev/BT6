def all_sublists(lst):
    sublists = []
    for i in range(len(lst) + 1):
        for j in range(i):
            sublists.append(lst[j:i])
    return sublists

print(all_sublists([1, 2, 3]))
