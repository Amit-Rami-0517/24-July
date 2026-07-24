# Compound Interest Program

p = float(input("Enter Principal Amount: "))
r = float(input("Enter Rate of Interest (%): "))
t = float(input("Enter Time (in years): "))
n = int(input("Enter Number of times interest is compounded per year: "))

amount = p * (1 + r / (100 * n)) ** (n * t)
ci = amount - p

print("Compound Interest =", ci)
print("Total Amount =", amount)
