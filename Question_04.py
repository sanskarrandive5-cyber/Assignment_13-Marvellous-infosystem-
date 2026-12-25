num = int(input("Enter number: "))
b = 0
p = 1

while num > 0:
    b = b + (num % 2) * p
    num = num // 2
    p = p * 10

print(b)