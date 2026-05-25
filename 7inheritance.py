# A, B and C are classes 
# A is a super class. B is a sub class of A. C is a sub class of B.  
# Create three methods in each class, 2 methods are specific to each class and third 
# method (override method) should be in all three Classes A, B and C 
# Create a class with main method. Create an object for each class A, B and C in main 
# method and call every method of each class using its own object/instance. 
# Call an overridden method with super class reference to B and C class’s objects 
# Runtime Polymorphism with Data Members/Instance variables, Repeat the above 
# process only for data members

class A():
    def __init__(self):
        self.name = "Class A"
    def a1(self):
        print("Specific Method 1 of A")
    def a2(self):
        print("Specific Method 2 of A")
    def show(self):
        print("Overridden Method from A")

class B(A):
    def __init__(self):
        self.name = "Class B"
    def b1(self):
        print("Specific Method 1 of B")
    def b2(self):
        print("Specific Method 2 of B")
    def show(self):
        print("Overridden Method from B")

class C(B):
    def __init__(self):
        self.name = "Class C"
    def c1(self):
        print("Specific Method 1 of C")
    def c2(self):
        print("Specific Method 2 of C")
    def show(self):
        print("Overridden Method from C")

a = A()
a.a1()
a.a2()
a.show()
print(a.name)

b = B()
b.b1()
b.b2()
b.show()
print(b.name)

c = C()
c.c1()
c.c2()
c.show()
print(c.name)

ref = b
ref.show()

ref = c
ref.show()
