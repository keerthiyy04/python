# class Employee:
#     id=10

#     name="John"
#     def display(self):
#         print("ID:%d\nName:%s"%(self.id,self.name))
# emp=Employee()
# emp.display()
# del emp.id
# del emp.name
# emp.display()

# class car:
#     def __init__(self,modelname,year):
#         self.modelname=modelname
#         self.year=year
#     def display(self):
#         print(self.modelname,self.year)
# c1=car("Toyota",2016)
# c1.display()


# class Employee:
#     def __init__(self,name,id):
#         self.id=id
#         self.name=name
#     def display(self):
#         print("ID:%d\n Name:%s"%(self.id,self.name))
# emp1=Employee("John",101)

# emp2=Employee("David",102)
# emp1.display()
# emp2.display()

# class Student:
#     def __init__(self):
#         print("This is non parametrized constructor")
#     def show(self,name):
#         print("Hello",name)
# student=Student()
# student.show("John")

# def sum(num):
#     sm=0
#     while num>0:
#         digit=num%10
#         sm+=digit
#         num=num//10
#     return sm
# print(sum(25))

# class Student:
#     def __init__(self,name,id,age):
#         self.name=name
#         self.id=id
#         self.age=age

# s=Student("john",101,22)

# print(getattr(s,'name'))

# setattr(s,"age",23)

# print(getattr(s,'age'))

# print(hasattr(s,'id'))

# print(s.age)