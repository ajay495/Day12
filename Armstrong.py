def is_armstrong(num):
    digits = len(str(num))
    total = sum(int(digit) ** digits for digit in str(num))

    return total == num


# Examples
numbers = [153, 370, 123]

for n in numbers:
    if is_armstrong(n):
        print(f"{n} is an Armstrong Number")
    else:
        print(f"{n} is Not an Armstrong Number")