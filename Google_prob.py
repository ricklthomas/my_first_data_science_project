#Goal: Practice conditional logic, user input conversion, and string operations.
#Task: Write a program that asks the user for their name and their favorite number.
#● If the number is even, print the user's name repeated that many times (e.g.,
#';JohnJohnJohn';).
#● If the number is odd, print the name in all capital letters.

# name = input('Please give me your name:  ')
# #number = int(input( 'Please give me your number:  '))
# number = 5
# if number %2 == 0:
#     print(name*number)
# else:
#     print(name.upper())

# Problem 2: The Bisection Search (Mini-Homework)
# Goal: Implement a basic approximation algorithm using a while loop.
# Task: Write a program to find the cube root of a positive number cube entered by the user. Use
# a bisection search. Your answer should be within an epsilon of 0.01.

# cubic = 27
# epsi = .01
# high = cubic
# low = 0
# count = 0
# guess = (high + low)/2
# while abs(guess**3-cubic) > epsi:
#     if guess**3 > cubic:
#         high = guess
#     else:
#         low = guess
#     guess = (high + low)/2
#     count += 1
# print(count)
# print(guess)
        
# Problem 3: Decomposition &amp; Abstraction [10]
# Goal: Write a reusable function with clean documentation (docstrings).
# Task: Write a function is_palindrome(s) that takes a string s and returns True if it reads the
# same backwards and forwards, ignoring spaces and capitalization. Return False otherwise.






s = 'atoyota'
def palindrome():
    for char in s:
        if s[-1]==s[0]:
         return True


