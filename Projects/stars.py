# for j in range(1, 6):
#     print(" " * (5-j) + "*" * (2*j-1))

# # Factorial
# n = 10
# product = 1

# for i in range (1, n+1):
#   product = i * product
	
# print(product)

# n = 4

# for k in range(1, 1+n):
#    for l in range(k):
#       print("*", end=" ")
#    print()


# for a in range(n, 0, -1):
#    for b in range(n-a):
#       print(" ", end=" ")
#    for b in range(2*a - 1):
#       print("*", end=" ")
#    print()


# days = {
#       "mon": "Monday",
#       "tue": "Tuesday",
#       "wed": "Wednesday",
#       "thu": "Thursday",
#       "fri": "Friday",
#       "sat": "Saturday",
#       "sun": "Sunday"
#    }

# for day in days:
#     print(day, "stands for", days[day])


# def is_even(num):
#     if num % 2 == 0:
#         return True
#     else:
#         return False


# print(is_even(4))



def factorial(n):
    product = 1
    for i in range (1, n+1):
        product = i * product
    return product
   
print(factorial(9))