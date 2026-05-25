# # 1. Write two methods with the same name but different number of parameters of same type 
# # and call the methods  

# class add:
#     def add(self, a, b):
#         return a + b

#     def add(self, a, b, c):
#         return a + b + c
# a = add()
# print(a.add(10, 20))  # here we will egt error becoz we latest add method contains three parameters
# print(a.add(10, 20, 30))  # This will call the second method with three parameters

# # 2. Write two methods with the same name but different number of parameters of different 
# # data type and call the methods  

# class add:
#     def add(self, a, b):
#         return a + b

#     def add(self, a, b, c):
#         return a + b + c
# a = add()
# print(a.add(10, 20))  # here we will egt error becoz we latest add method contains three parameters
# print(a.add("Telangana ","Hyderabad ","Kukatpally"))  # This will call the second method with three parameters

# 3. Write two methods with the same name and same number of parameters of same type
class add:
    def add(self, a, b):
        return a + b

    def add(self, x, y):
        return x * y   
a = add()
print(a.add(10, 20))  # Executews 2nd method only
print(a.add(5, 20))  # Executes 2nd method only