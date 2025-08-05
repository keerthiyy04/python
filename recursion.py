# recursive function of first n  natural numbers
# def sum(num):
#     sm=0
#     while num>0:
#         digit=num%10
#         sm+=digit
#         num=num//10
#     return sm
# print(sum(25))


#sum of digits#
# def sum(num):
#     if num==0:
#         return 0
#     else:
#         return num%10+sum(num//10)
# print(sum(45))


    
#print numbers from n to 1#
# def print_numbers(n):
#     if n==1:
#         print(1)
#     else:
#         print(n)
#         n-=1
#         print_numbers(n)
# print_numbers(4) 


# #sum of n natural numbers#
# def sum(n):
#     if n==1:
#         return 1
#     return n+sum(n-1)
# print(sum(5))



#reverse string#
# def rev_string(s):
#     if s=="":
#         return s
#     else:
#         return rev_string(s[1:])+s[0]
# print(rev_string("keerthi"))

