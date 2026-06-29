# Square
square = lambda x: x ** 2

# Cube
cube = lambda x: x ** 3

# Maximum of two numbers
maximum = lambda a, b: a if a > b else b

# Even or Odd
even_odd = lambda n: "Even" if n % 2 == 0 else "Odd"

# Celsius to Fahrenheit
c_to_f = lambda c: (c * 9/5) + 32


# Examples
print("Square of 5:", square(5))
print("Cube of 3:", cube(3))
print("Maximum of 10 and 20:", maximum(10, 20))
print("7 is", even_odd(7))
print("25°C =", c_to_f(25), "°F")