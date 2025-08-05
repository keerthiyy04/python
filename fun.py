# def is_even(num):
#   if num%2==0:
#     print(num,"is even")
#   else:
#     print(num,"is odd")

# a=int(input("enter the number:"))
# is_even(a)

# factorial
# def factorial(num):
#     fact=1
#     for k in range(1,n+1):
#         fact=fact*k
#     return fact

# n=int(input("enter the number : "))
# f=factorial(n)
# print(f"factorial of {n} is {f}")

#leap year
# def leap(yr):
#     yr=int(yr)
#     if( yr%4==0 and yr%400==0):
#         print(" this year is the leap year ")
#     else:
#         print("this year is not leap year")

# yr=int(input("enter the year:"))
# leap(yr)
        
# def display(name,age):
#     print(f"my name is {name} i am {age} years old")

# display(name="keerthi",age=20)

# def display(**a):
#     print(f"hi{a['name']} welcome to{a['course']} course")

# display(name="keerthi",course="python")

#calculator
# def addition(x,y);
#     ans=x+y
# while True:
#     print("1 . ADDITION")
#     print("2 . SUBTRACTION")
#     print("3 . MULTIPLICATION")
#     print("4 . DIVISION")
#     print("5 . EXIT")
#     choice=int(input("Enter your choice: "))
#     if choice==1:
#         ADITTION(a,b)
#     elif choice==2:
#         print(a-b)
#     elif choice==3:
#         print(a*b)
#     elif choice==4:
#         print(a/b)
#     else:
#         print("please enter a valid input from choices given")

         
#         a=int(input("Enter the first number:"))
#         b=int(input("Enter the second number:"))
#         print("please enter your choice ")
#     elif choice==2:
#         a=int(input("Enter the first number:"))
#         b=int(input("Enter the second number:"))
#         print(a-b)
#     elif choice==3:
#         a=int(input("Enter the first number:"))
#         b=int(input("Enter the second number:"))
#         print(a*b)
#     elif choice==4:
#         a=int(input("Enter the first number:"))
#         b=int(input("Enter the second number:"))
#         if b!=0:
#             print(a/b)
#         else:
#             print("not divissible")
#     elif choice==5:
#         break


# for r in range(1,5):
#     for k in range(1,r+1):
#         print(k,end=" ")
#     print("")

# for r in range(5):
#     n=65
#     for j in range(r+1):
#         print(chr(n),end=" ")
#         n+=1
#     print(" ")

# def fact(num):
#     if num==1:
#         return num
#     else:
#         return num*fact(num-1)
    
# print(fact(5))

# def fun():
#     print("hello")
#     fun()
# fun()

# first,second=0,1
# print(first,second,end=" ")
# for j in range(8):
#     third=first+second
#     print(third,end=" ")
#     first,second=second,third

# for i in range(5):
#     n=65
#     for j in range(i+1):
#         print(chr(n),end=" ")
#         n+=1
#     print("")

# s="java"
# d=dict()
# for k in s:
#     if k.lower() in d:
#         d[k]=d[k]+1
#     else:
#         d[k]=1

# for key in d:
#     print("f{key}={d[key]}")

# function to check number is palindromde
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


# #return the maximum from a list#
# def max_(list):
#     return max(list)
# print(max_([3,4,67,88,90]))




# #reverse of a string#
# def rev(s):
#     if s=="":
#         return s
#     else:
#         return rev(s[1:])+s[0]
# print(rev("python"))




# #check vowels in a string#
# def string(s):
#     count=0
#     vowels="AEIOUaeiou"

#     for i in s:
#         if i in vowels:
#             count=count+1
#     return count
# print(string("aeiou"))



# #even number from a list#
# def even(list):
#     return[x for x in list if x%2==0]
# print(even([10,33,13,16,17]))


# #power#
# def power(a,b):
#     num=1
#     for i in range(b):
#         num=num*a
#     return num
# print(power(2,4))