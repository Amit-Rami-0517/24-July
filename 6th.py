# Swap Two Numbers Without Third Variable

a = int(input("Value of A: "))
b = int(input("Value of B: "))

print("Before Swapping: A =", a, "B =", b)

a, b = b, a

print("After Swapping: A =", a, "B =", b)