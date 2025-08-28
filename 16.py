def square_numbers():
    squares = [x**2 for x in range(1, 31)]
    return squares[:5] + squares[-5:]

print(square_numbers())
