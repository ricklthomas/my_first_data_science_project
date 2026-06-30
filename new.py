# def add(x,y):
#     return x + y
# print(add(1,2))
# def mult(x,y):
#     return x*y
#     mult(3,4)
# print(mult(3,4)) 
    
#     mult(3,4)
# print(mult(3,4))

# More function stuff L7 

# def is_triangular(n):
#     total = 0
#     for i in range(n+1):
        
#         total += i
        
#         if total == n:
#             return (True)
        
#     return (False)
# print(is_triangular(4))
 

# def bisection_root(x):
#     epsilon = .01
#     high = x
#     low = 0
#     ans = (high + low)/2.0
#     while abs(ans**2 - x) >= epsilon:
#         if ans**2 < x:
#             low = ans
#         else:
#             high = ans
#         ans = (high + low)/2.0
#     # print(ans, 'is close to the root of', x)
#     return ans
# # # print(bisection_root(25)) 
# # print(bisection_root(144)) 
# def count_sqrt_close_to(n,epsilon):
#     count = 0
#     for i in range(n**3):
        
#         sqrt = bisection_root(i)
#         if abs(sqrt- n):
#             print(i,sqrt)
#             count += 1
#     return count
# print(count_sqrt_close_to(10,.01))
# print(count_sqrt_close_to(10,1))





