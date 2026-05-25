#1
print("Behara Pradeeo Kumar")

#2
print("Welcome to Hyderabad") # This is Single line comment
'''This is
Multi line
Comments
Thank You
'''

#3
#Premitive Data Types : Int,float,bool,None,Complex
a=20  # int Value
b=True # Boolean values
char='A' # Char Value
c=15.6677  # Float Value
d=None
e=5+6j
print(a)
print(b)
print(char)
print(d)
print(e)





#4
'''
Local Variables is a variable that declares inside the function and can be used in inside function only.
Global variable is a variable that declares outside of the function and can be used inside and outside function
'''
def f1():
    b=30
    print(a)
    print(b)
a=20
f1()
print(a) # Global Variable
print(b)  #  Here we get Error because local variable we cant get in outside of the function

    