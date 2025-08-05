#single inheritance

# class Animal:
#     def speak(self):
#         print("Animal Speaking")

# class Dog(Animal): 
#     def bark(self):
#         print("dog barking")
# d=Dog()

# d.bark()
# d.speak()

# multi level inheritance

# class Animal:
#     def speak(self):

#         print("Animal Speaking")

# class Dog(Animal):
#     def bark(self):

#         print("dog barking")

# class DogChild(Dog):
#     def eat(self):

#         print("Eating bread....")
# d=DogChild()

# d.bark()
# d.speak()
# d.eat()
    

#multiple inheritance

# class Calculation1:
#     def summation(self,a,b):

#         return a+b
# class Calculation2:

#         def multiplication(self,a,b):
#             return a*b
        
# class Derived(Calculation1,Calculation2):
#      def Divide(self,a,b):
          
#           return a/b
# d=Derived()

# print(d.summation(10,20))
# print(d.multiplication(10,20))

# print(d.Divide(10,20))


# hierarchical inheritance

# class parent:
#     def func1(self):
#           print("This function is in parent class.")

# class Child1(parent):
#        def func2(self):
#             print("This function is in  child 1.")

# class Child(parent):
#        def func3(self):
#             print("This function is in child 2.")

# d=Child1
# d.func1()
# d.func2()

# d=Child2
# d.func1()
# d.func3()




# class Icecream:
#     def category(self):
#         print("i am an Icecream")

# class Type:
#     def type(self):
#         print("Type: Cone")

# class Flavour:
#     def flavour(self):
#         print("Flavour:chocolate")

# class Sweet:
#     def taste(self):
#         print("Sweet:High")

# class Myorder(Icecream,Type,Flavour,Sweet):
#     def order(self):
#         print("your order is  ready")

# d = Myorder()
# d.category()
# d.type()
# d.flavour()
# d.taste()
# d.order()


