def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

a = int(input("Первое число: "))
b = int(input("Второе число: "))

result = gcd(a, b)
print("НОД =", result)