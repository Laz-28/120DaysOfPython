# #Vowel counter
# def count_vowels(text):
#     count = 0
#     for i in text:
#         count = count + 1
#     return count

# print(count_vowels("Omwami"))

# #Palindrome checker
# def is_palindrome(word: str) -> bool:
#     return word == word[::-1]

# print(is_palindrome("racecar"))


###Getting average
def average(*numbers):
    total = 0
    for n in numbers:
        total +=  n

    return total/len(numbers)

print(average(1,2,3,4)) 


        
