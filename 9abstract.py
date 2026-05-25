# 1. Create an abstract class with abstract and non-abstract methods. 
from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def m1(self):
        pass
    def m2(self):
        print("This is Non abstract method")


        
# 2. Create a sub class for an abstract class. Create an object in the child class for the  
# abstract class and access the non-abstract methods 

class B(A):
    def m3(self):
        print("m3 method of B class")
        
b=B()  #  We will get error and object is not created because in child class we have must implement abctract method m1
b.m3()

# 3. Create an instance for the child class in child class and call abstract methods 
class C(A):
    def m1(self):
        print("m1 method of B class")
    def m3(self):
        print("m3 method of B class")
c=C()  #  Now we can create object because we have implemented abstract method m1 in child class
c.m1()

# 4. Create an instance for the child class in child class and call non-abstract methods
class D(A):
    def m1(self):
        print("m1 method of D class")
    def m3(self):
        print("m3 method of D class")
d=D()  #  Now we can create object because we have implemented abstract method m1 in child class
d.m2()  # We can call non-abstract method of abstract class through child class
