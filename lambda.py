# f=lambda a,b:a+b
# print(type(f))
# print(f(a=45,b=12))

# numbers=[54,32,5,6]

# def fun(num):
#     return num*2

# print(list(map(fun,numbers)))

# numbers=[54,32,5,6]
# print(list(map(lambda x:x*2,numbers)))

# numbers=[32,23,6]
# def is_even(num):
    
# print(list(filter(lambda num:true if num%2==0 else false,numbers)))


# lambda function of square number
# square=lambda x:x*x
# print(square(4))

#odd or even
# odd_even=lambda x:"even"if x%2==0 else"odd"
# print(odd_even(5))

# def palindrome(num):
#     temp=num
#     rev=0
#     while num>0:
#         digit=num%10
#         rev=rev*10+digit
#         num=num//10
#     if temp==rev:
#         print("The number is palindrome")
#     else:
#         print("The number is not palindrome")
# palindrome(300)

# maximum of two numbers
# maximum=lambda a,b:a if a>b else b 
# print(maximum(10,8))

#string starts with A
# letter_check=lambda s: s.startswith('A')
# print(letter_check("Banana"))
# print(letter_check("Apple"))