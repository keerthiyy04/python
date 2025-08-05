# x=5
# y="hello"
# try:
#     z=x+y
# except TypeError:
#     print("Error:cannot add an int and a str")

# x=5
# y="hello"
# try:
#     z=x+y
# except Exception as e:
#     print(e)
   

##Try and except##
# a=[1,2,3]
# try:
#     print("Second element=",a[0])
#     print("Fourth element=",a[3])
# except:
#     print("An error occured.")



# def fun(a):
#     if a<4:
#         b=a/(a-3)
#     print("Value of b=",b)
# try:
#     fun(3)
# except ZeroDivisionError: 
# 	  print("ZeroDivisionError Occurred and Handled")
# except NameError: 
# 	  print("NameError Occurred and Handled")



##try with else ##
# def AbyB(a , b): 
# 	try: 
# 		c = ((a+b) / (a-b)) 
# 	except ZeroDivisionError: 
# 		print ("a/b result in 0") 
# 	else: 
# 		print (c)  
# AbyB(2.0, 3.0) 
# AbyB(3.0, 3.0)


##Finallyy##
# try: 
# 	k = 5//0 
# 	print(k)  
# except ZeroDivisionError: 
# 	print("Can't divide by zero") 
# finally: 
# 	print('This is always executed')



#raise exception##
# try: 
# 	raise NameError("Hi there") 
# except NameError: 
# 	print ("An exception") 
# 	raise