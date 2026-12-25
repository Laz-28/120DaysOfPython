for j in range(1, 6):
    print(" " * (5-j) + "*" * (2*j-1))

# Factorial
n = 10
product = 1

for i in range (1, n+1):
  product = i * product
	
print(product)

n = 4

for k in range(1, 1+n):
   for l in range(k):
      print("*", end=" ")
   print()


