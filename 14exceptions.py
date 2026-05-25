# #1. Write a Python program to generate an Arithmetic Exception without exception handling.
# a = 10
# b = 0
# c = a / b # ZeroDivisionError

# #2. Handle the Arithmetic Exception using try-except block in Python.
# try:
#     a = 10
#     b = 0
#     c = a / b
# except ZeroDivisionError:
#     print("Denominator cannot be zero. Please provide a non-zero denominator.")
    
# #3. Write a method which raises an exception, and call that method in main program without using try block.

# def divide(a, b):
#     if b == 0:
#         raise ValueError("Denominator cannot be zero. Please provide a non-zero denominator.")
#     return a / b
#result = divide(10, 0)  # This will raise ValueError

# # 4.Write a Python program with multiple except blocks.
# try:
#     a = 10
#     b = 0
#     c = a / b
#     d="Hyderabad"+10
#     e=int("Hello")
#     f=[1,2,3,4,5]
#     print(f[10])
#     g = {"a": 1}
#     print(g["b"])
#     if True:
#     print("Indentation Error")
# except ZeroDivisionError:
#     print("Denominator cannot be zero. Please provide a non-zero denominator.")
# except ValueError:
#     print("Invalid value provided.")
# except TypeError:
#     print("Invalid type provided.")
# except IndexError:
#     print("Index out of range.")
# except KeyError:
#     print("Key not found in dictionary.")
# except IndentationError:  
#     print("Indentation error in code.")



# # 5.Write a Python program to raise an exception with your own custom message.

# def divide(a, b):
#     if b == 0:
#         raise ValueError("Denominator cannot be zero. Please provide a non-zero denominator.")
#     return a / b
# try:
#     result = divide(10, 0)
# except ValueError as e:
#     print("Error:", e)
    
# # 6.Write a Python program to create your own custom exception.

# class myexception(Exception):
#     pass
# try:
#     age=int(input("Enter your age: "))
#     if age<18:
#         raise myexception("You are not eligible to vote.")
#     else:
#         print("You are eligible to vote.")
# except myexception as e:
#     print("Error:", e)

# # 7.Write a Python program using finally block.

# try:
#     a = 10
#     b = 0
#     c = a / b
# except ZeroDivisionError:
#     print("Denominator cannot be zero. Please provide a non-zero denominator.")
# finally:
#     print("This block will always executes")


# # 8.Write a Python program to generate an Arithmetic Exception.
# a = 10
# b = 0
# c = a / b # ZeroDivisionError

# # 9.Write a Python program to generate FileNotFoundError.

# try:
#     f=open("non_existent_file.txt", "r")
# except FileNotFoundError:
#     print("File not found. Please check the file path and try again.")
    
# # 10.Write a Python program to generate ModuleNotFoundError (similar to ClassNotFoundException in Java).
# try:
#     import non_existent_module
# except ModuleNotFoundError:
#     print("Module not found. Please check the module name and try again.")

# # 11.Write a Python program to generate an IOError / OSError.

# try:
#     f=open("/path/to/non_existent_file.txt", "r")
# except OSError:
#     print("OSError: File not found. Please check the file path and try again.")

# # 12.Write a Python program to generate an AttributeError (similar to NoSuchFieldException in Java).

# try:
#     class MyClass:
#         pass
#     obj = MyClass()
#     print(obj.non_existent_attribute)
# except AttributeError:
#     print("AttributeError: The object does not have the specified attribute.")
