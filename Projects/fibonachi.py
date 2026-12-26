n=10

a = 0
b = 1

while a <= n:
    print(a)
    c = a+b
    a = b
    b = c

#Counter

n = 4356

result = 0

while n > 0:

    n = n // 10
    result += 1

print("The number of digits are: ",result)
