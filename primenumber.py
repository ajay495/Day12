def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True


# Calling function for five different numbers
numbers = [2, 7, 10, 13, 25]

for n in numbers:
    if is_prime(n):
        print(f"{n} is Prime")
    else:
        print(f"{n} is Not Prime")