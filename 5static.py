# 1. Define a static variable and access that through a class  
class C1:
    a=15 # Static Variable
    def m1(self):
        return self.a
c=C1()
print(c.m1())
print(C1.a)


# 2. Define a static variable and access that through a instance 
class C1:
    a=15 # Static Variable
    def m1(self):
        return self.a
c=C1()
print(c.a)

# 3. Define a static variable and change within the instance 
class C1:
    a=15 # Static Variable
    def m1(self):
        return self.a
c=C1()
c.a=20
print(c.a)

# 4. Define a static variable and change within the class
class C1:
    a=15 # Static Variable
    def m1(self):
        return self.a      
c=C1()
C1.a=20
print(C1.a)