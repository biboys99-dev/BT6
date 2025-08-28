import random

def shuffle_list(lst):
    random.shuffle(lst)
    return lst

sample = [1, 2, 3, 4, 5]
print(shuffle_list(sample))
