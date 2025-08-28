def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def all_primes(lst):
    return all(is_prime(n) for n in lst)

print(all_primes([0, 3, 4, 7, 9]))  # False
print(all_primes([3, 5, 7, 13]))    # True
print(all_primes([1, 5, 3]))        # False
