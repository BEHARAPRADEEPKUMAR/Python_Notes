# # 1. Write a class with a default constructor, one argument constructor and two argument 
# # constructors. Instantiate the class to call all the constructors of that class from a main 
# # class 
# class A:
#     def __init__(self):
#         print("This is default constructor")
#     def __init__(self, a):
#         print("This is one argument constructor")
#     def __init__(self, a, b):
#         print("This is two argument constructor")
# a = A()  # We will get error 
# a = A(10)  # we will get error
# a=A(10,20)  # 2 argument constructor will be called becoz latest constructor will be called and it will override previous constructors

# # 2. Call the constructors(both default and argument constructors) of super class from a child 
# # class 
# class A:
#     def __init__(self, a=None):
#         if a == None:
#             print("Default Constructor of Super Class")
#         else:
#             print("Argument Constructor of Super Class:", a)

# class B(A):
#     def __init__(self):
#         A.__init__(self)
#         A.__init__(self, 100)
#         print("Child Class Constructor")
  
# b = B()  

# # 3. Apply private, public, protected and default access modifiers to the constructor 
# class A:
#     def __init__(self):
#         print("Public Constructor")

# class B:
#     def _init_(self):
#         print("Protected Constructor")
        
# class C:
#     def __private(self):
#         print("Private Constructor")

# class D:
#     def constructor(self):
#         print("Default Constructor")
        
# a = A()
# b = B()
# b._init_()
# c = C()
# c._C__private()
# d = D()
# d.constructor()


# 4. Write a program which illustrates the concept of attributes of a constructor. 
# Attributes of a constructor

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
name=input("Enter name: ")
age=int(input("Enter age: "))
s = Student(name, age)
s.display()