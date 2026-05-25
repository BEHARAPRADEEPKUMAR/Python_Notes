# 1. Write a function for arithmetic operators(+,-,*,/) 
def arithmatic(a,b):
    c=a+b
    d=a-b
    e=a*b
    f=a/b
    return f'Addition: {c} Subtraction: {d} Multiplication: {e} Division: {f}'
a=10
b=5
print(arithmatic(a,b))

# 2. Write a method for increment and decrement operators(++, --) 
class C1():
    def m1(self,a):
        a+=1  # Increment operator
        b=a-1  # Decrement operator
        return f'Increment: {a} Decrement: {b}'
a=10
c=C1()
print(c.m1(a))

# 3. Write a program to find the two numbers equal or not. 

a=10
b=20
if a==b:
    print("Both numbers are equal")
else:
    print("Both numbers are Not equal")


# 4. Program for relational operators (<,<==, >, >==) 

marks=int(input("Enter your age: "))
if marks>=35 and marks<=50:
    print("C Grade")
elif marks>51 and marks<=80:
    print("B Grade")
elif marks>80:
    print("A grade")
else:
    print("Fail")
    
# 5. Print the smaller and larger number

a=[1,5,2,7,10,12,4,3,17,-5]
class C1():
    def small(self,a):
        s=a[0]
        for i in a:
            if s>i:
                s=i
        print(s)
        
    def large(self,a):
        l=0
        for j in a:
            if l<j:
                l=j
        print(l)
        
c=C1()
c.small(a)
c.large(a)