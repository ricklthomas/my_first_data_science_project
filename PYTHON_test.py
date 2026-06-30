# team =[('Marta', 20, 'center'),
#        ('Ana',22,'point guard'),
#        ('gabi',22,'shooting guard')
#     ,('liz',21,'pf'),
#     ('lorena',19,'sf'),]

# def player_position(players):
#     result = []
#     for name,age,position in players:
#         result.append('name:{:>19} \nposition: {:>15}\n'.format(name,position))
#     return result
# for player in player_position(team):
#     print(player)

# for l in range(7):
#     for r in range(l, 7):
#         print(f'[{l}|{r}]', end=' ')
#     print('\n')

# dominoes = []
# for l in range(7):
#      for r in range(l,7):
#          dominoes.append((l,r))
# dominoes

# print(dominoes[4][1])

# pips_from_loop = []
# for domino in dominoes:
#     pips_from_loop.append(domino[0] + domino[1])
# print(pips_from_loop)

# pips_from_list_comp = [domino[0] + domino[1] for domino in dominoes]
# print(pips_from_list_comp)

# zoo = ('pen_1': 'penquins',
#        'pen_2': 'zebras',
#        'pen_3':'lions',))

# zoo = dict(pen_1= 'monkeys',
#            pen_2= 'zebras',
#            pen_3= 'lions',)
# print(zoo['pen_2'])
# zoo['pen_4'] = 'crocodiles'
# print(zoo)

# print('list:', dir(list))
# print('tuple:', dir(tuple))

# fruits = ['pineapple', 'banana', 'apple', 'melon']
# print(fruits)

# fruits.append('kiwi')
# print(fruits)

# fruits.insert(1, 'orange')
# print(fruits)

# fruits.insert(0, 'mango')
# print(fruits)

# fruits.remove('banana')
# print(fruits)

# fruits.pop(2)
# print(fruits)




# for i in range(1,10):
#     for j in range(1, i+1):
#         print(i, end= ' ')
#     print(' ')
    
    
# for i in range(1, 7):
#     for j in range(1,i+1):
#         print(i*j,end= ' ')
#     print(' ')

# for i in range(1,7):
#     for j in range(1,7- i+1):
#          print(end=' ')
#     for k in range(1,i+1):
        
#         print('*',end=' ' )
#     print(' ')
        
#squqre
# n = 10
# for i in range(n):
#     for j in range(n):
#         print('*', end='  ')
#     print()
#increasing triangle
# n = 10
# for i in range(n):
#     for j in range(i+1):
#         print('*', end='  ')
#     print()

# decreasing triangle
# n = 10
# for i in range(n):
#     for j in range(i,n):
#         print('*', end='  ')
#     print()
# rightsided triangle
n = 5
# for i in range(n):
#     for j in range(i,n):
#         print(' ',end=' ')
#     for j in range(i+1):
#         print('*',end=' ')
#     print()
 # hill               
# n = 5
# for i in range(n):
#     for j in range(i,n):
#         print(' ',end='  ')
#     for j in range(i):
#        print('*',end='  ')
#     for j in range(i+1):
#        print('*',end='  ')
#     print()

#reverse hill
# n = 5
# for i in range(n):
#     for j in range(i+1):
#         print(' ',end='  ')
#     for j in range(i,n-1):
#         print('*',end='  ')
#     for j in range(i,n):
#         print('*',end='  ')
#     print()             
# diamond
# for i in range(n-1):
#     for j in range(i,n):
#         print(' ',end=' ')
#     for j in range(i):
#         print('*',end=' ')
#     for j in range(i+1):
#         print('*',end=' ')
#     print()

# for i in range(n):
#     for j in range(i+1):
#         print(' ',end=' ')
#     for j in range(i,n-1):
#         print('*',end=' ')
#     for j in range(i,n):
#         print('*',end=' ')
#     print()
#number pattern
# n = 5
# for i in range(n):
#     for j in range(i+1):
#         if(i%2==0):
#             print('1',end=' ')
#         else:
#             print('2',end=' ')
#     print()
# on my own----some kind of figure

# n = 5
# for i in range(n):
#     for j in range(i,n):
#         print('*',end=' ')
#     print()

# the next experiment

# n = 10
# for i in range(n):
#     for j in range(i):
#         print('*', end=' ')
#     print()
# for i in range(n):
#     for j in range(n-i):
#         print('*', end=' ')
#     print()

# #mit l4 code
# s1 = 'mit u rock'
# s2 ='i rule mit'
# if len(s1) == len(s2):
#     for char1 in s1:
#         for char2 in s2:
#             if char1 == char2:
#                 print('common lettr')
#                 break
#mit practice code
# ev = 0
# odd = 0


# for i in range(1,11):
#     if i%2==0:
#         ev+=1
#         print(f'{i} is even')
#     else:
#         odd +=1
#         print(f' {i} is odd')

#mit string looping and counting l4 simple is shorter
# s = 'demo loops - fruit loops'
# for index in range(len(s)):
#     if s[index]== 'i' or s[index] =='u':
#         print('there is an i or u')
# for char in s:
#     if char =='i' or 'u':
#         print('there is an i or u')

# for char in s:
#     if char in 'iu':
#         print('there is an i or u')
#     break
#mit l4 character testing

# count = -1
# s ='abca'
# for u in s:
#     if s.count(u)==1:
#      print(f'char is {u}')
#     count+= 1
# print(count)

#mit her way
# s ='abca'

# seen = ''
# for char in s:
#     if char not in seen:
#         seen = seen + char
        
        
# print(len(seen))

# the calculation of the cubic root
# x = 27
# inc = .1
# tol = .01
# low = 0
# high = x
# guess = (high-low)/2

# while abs(guess**3 - x) > tol:
#     if guess**3 > x:
#         high = guess
#     else:
#         low = guess
#     guess = (high + low)/2
    
    
    
    
# print(guess)

# NEWTON-RAPHSON ROOT APPROX MIN L5
# ep = .01
# k = 54321
# guess = k/2
# num_guess = 0


# while abs(guess*guess - k)  >= ep:
#     num_guess += 1
#     guess  = guess - (((guess**2) - k)/(2*guess))
# print('num_guess =' + str(num_guess))
# print('square root of ' + str(k) + 'is about'  +  str(guess))

# Fuctions are the order of the day
# def is_even(i):
#     """Input i, is  a possitive int
#     Returns True if i is even, otherwise False
#     """
#     if i%2 == 0:
#         return True
#     else:
#         return False
# or could have just stoped at if i%2==0 and not have the rest
# def is_even(i):
#     return i%2==0
    
# is_even(3)
# print(is_even(3))

# def div_by(n,d):
#     """n an d are ints >0 Returns True id d/n evenly and False otherwise
#     """
#     return n%d==0
# div_by(10,3)
# print(div_by(10,3))
# div_by(195,13)
# print(div_by(195,13))
# Bro code random numbers 
#import random
#print(help(random))
#number = random.randint(1,20)
#print(number)
#number = random.random()
#print(number)
#options = ('rock','paper','scissors')
#option = random.choice(options)
#print(option

#cards = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
#random.shuffle(cards)
#print(cards)
# list comprehension 
# values = [x for x in range(10)]
# print(values)
# evens = [number for number in range(50) if number %2 ==0]
# print(evens)
#without list comprehension
# 
# vens = []
# for number in range(50):
#     is_even = number %2 == 0
#     if is_even:
#         evens.append(number)
# print(evens)

# options = ['any','albany','apple','world','hello',]

# valid_strings = [
#     string
#     for string in options
#     if len(string) >= 2
#     if string[0] =='a'
#     if string[-1] == 'y'
# ]
# print(valid_strings)

#nested list comprehension
# matrix = [[1,2,3], [4,5,6], [7,8,9]]
# flattened = []
# for row in matrix:
#     for num in row:
#         flattened.append(num)

# flattened = [num for row in matrix for num in row]


# print(flattened)

# even odd list comprehension

# categories = []  
# for number in range(10):
#     if number %2 == 0:
#         categories.append('Even')
#     else:
#         categories.append('Odd')


#functions

# def calculate_stats(a, b):
#     return a + b, a - b
# sun_result, diff_result = calculate_stats(10,5)

# print(sun_result, diff_result)

  ## my own function area of a circle 

# def area(pi,rad):
#     return(pi*rad**2)
    
    
# print(area(3.14159,10))

    
capitals = {'usa': 'dc', 'india':'nd','chaina': 'bg','russia':'moc'}
#print(dir(capitals))
#print(help(capitals))

# def is_even(i):
#     '''
#     Input: i, is a positive int
#     Returns True id i is even, otherwise False'''
#     return i%2 == 0
# is_even(3)
# is_even(8)
# print(is_even(3))
#mit l7 function for the bell

# def div_by(n,d):
#     '''n and d are ints > 0
#     Returns Truw id s devodes n evenly and False, otherwise'''
#     if n%d == 0:
#         print('even')
#     else:
#         print('Odd')
# div_by(195,13)
# print(div_by)
        
# def div_by(n,d):
#     if n%d == 0:
#         return True
#     else:
#         return False
    
# print(div_by(195,13))

# def is_even(i):
#     print('inside is even')
#     return i%2 == 0
# print('numbers between 1 and 10: even or odd')
# for i in range(1,100):
#     print(i,'even')
# else:
#     print(i,'odd')
    
#MIT functions l7 for loop
# def sum_odd(a,b):
#     sum_odd = 0
#     for i in range(a,b+1):
#         if i%2 == 1:
#           sum_odd += i
#           print(i,sum_odd)
#     return sum_odd 
# print(sum_odd(2,9))

#MIT functions l7 whule loop
# def sum_odd(a,b):
#     sum_odd = 0
#     i = a
#     while i<= b:
#         if i%2 == 1:
#             sum_odd += i
#             print(i,sum_odd)
#         i += 1
#     return sum_odd
# print(sum_odd(2,9))

# Functions on my own
# def sum_num(a,b):
#     sum_num = 0
#     for i in range(a,b+1):
#         sum_num += i
#     return sum_num
# print(sum_num(2,10))
# trying to prove  a palindrome, but how?
# pal = 'atoyota'
# def pal_hunter(i,j):
#   pal_hunter(pal)
#   for i in pal:
#     for j in pal:
#       if pal[i] == pal[-i-1]:
#         print('this is a pal')
#       else:
#         print('try again')

# ai's code
# def is_palindrome(word):
#     # Loop through the first half of the word using numeric indices
#     for i in range(len(word) // 2):
#         # Compare character from the front with character from the back
#         if word[i] != word[-i - 1]:
#             return "try again"
#     return "this is a pal"

# pal = 'atoyota'
# print(is_palindrome(pal))

# or another ai code just to show me that i am old and stupid
# pal = 'atoyota'

# if pal == pal[::-1]:
#     print('this is a pal')
# else:
#     print('try again')

