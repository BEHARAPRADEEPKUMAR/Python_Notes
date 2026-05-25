# # 1. Create a class with PRIVATE fields, private method and a main method. Print the fields 
# # in main method. Call the private method in main method. 
# # Create a sub class and try to access the private fields and methods from sub class. 

# class A:
#     def __init__(self):
#         self.__a = 10
#         self.__b = 20
#     # Private method
#     def __m1(self):
#         print("Private Method")
#     # Main method
#     def main(self):
#         print("Private Field a:", self.__a)
#         print("Private Field b:", self.__b)
#         self.__m1()

# # Sub class
# class Sub(A):
#     def access(self):
#         # Getting errors because Cannot access directly 
#         # print(self.__a)
#         # self.__m1()

#         print("Cannot access private members directly")
# p = A()
# p.main()
# s = Sub()
# s.access()
     
# # 2. Create a class with PROTECTED fields and methods. Access these fields and methods 
# # from any other class in the same package.  
# # Also, Access the PROTECTED fields and methods from child class located in a different 
# # package 
# # Access the PROTECTED fields and methods from any class in different package 

# class A:
#     def __init__(self):
#         self._a = 10
#         self._b = 20
#     # Protected method
#     def _m1(self):
#         print("Protected Method of A class")
# # Access from another class
# class B:
#     def access(self):
#         print(k._a)
#         print(k._b)
#         k._m1()
# # Child class
# class C(A):
#     def access(self):
#         print(self._a)
#         print(self._b)
#         self._m1()
# k = A()
# m = B()
# m.access()

# c = C()
# c.access()
# print(k._a)

        
# 3. Create a class with PUBLIC fields and methods.  
# Access the public methods and fields from any class in the same package or different 
# package.

class A:
    def __init__(self):
        self.a = 10
        self.b = 20
    # Public method
    def m1(self):
        print("Public Method of A class")
class B:
    def access(self):
        print(k.a)
        print(k.b)
        k.m1()
k = A()
m = B()
m.access()
