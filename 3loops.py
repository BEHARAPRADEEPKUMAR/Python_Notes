# # 1. Write a program to print  “Bright IT Career”  ten times using for loop 

# for i in range(10):
#     print("Bright IT Career")
    
# # 2. Write a Python program to print 1 to 20 numbers using the while loop. 
# i=1
# while i<=20:
#     print(i)
#     i+=1
    
# # 3. Program to equal operator and not equal operators 

# a=10
# b=10.0
# if a==b:
#     print("Both numbers are equal")
# elif a!=b:    
#     print("Both numbers are Not equal")
    
# # 4. Write a program to print the odd and even numbers. 

# n=int(input("Enter a number: "))
# r="even" if n%3==0 else "odd"  #  Ternary Operator
# print(r)

# # 5. Write a program to print largest number among three numbers. 

# a=int(input("Enter first number: "))
# b=int(input("Enter second number: "))       
# c=int(input("Enter third number: "))
# if a>b and a>c:
#     print(a)
# elif b>a and b>c:
#     print(b)
# else:
#     print(c)


# # 6. Write a  program to print even numbers between 10 and 20 using while 
# n=11
# while n<20:
#     if n%2==0:
#         print(n)
#     n+=1
    
# 7. Write a program to print 1 to 10 using the do-while loop statement. 

# i=1
# while i<=10:
#     print(i)
#     i+=1

# # 8. Write a program to find Armstrong number or not 
# n=input("Enter a number: ")  # 153
# sum=0
# k=len(n)
# for i in n:
#     sum+=int(i)**k
# if sum==int(n):
#     print("Its Armstrong Number")
# else:
#     print("its Not a Armstrong Number")

# # 9. Write a program to find the prime or not. 

# def prime(n):
#     for i in range(2,n//2+1):
#         if n%i==0:
#             return False
#     return True
# n=int(input("Enter a Number : "))
# print(prime(n))

# # 10. Write a program to palindrome or not. 

# a=int(input("Enter a number: "))
# def rev(a):
#     if a>0:
#         return a%10*10**(len(str(a))-1)+rev(a//10)
#     return 0
# if a==rev(a):
#     print("Its Palindrome")
# else:
#     print("Its Not a Palindrome")
    
# # String Palindrome
# s=input("Enter a String: ")
# if s==s[::-1]:
#     print("Its Palindrome")
# else:
#     print("Its Not a Palindrome")



# # 11. Program to check whether a number is EVEN or ODD using match

# n=int(input("Enter a number: "))
# match n%2:
#     case 0:
#         print("Even")
#     case 1:
#         print("Odd")

# # 12. Print gender (Male/Female) program according to given M/F using match

# g=input("Enter a Gender(M/F): ")
# match g:
#     case 'M':
#         print("Male")
#     case 'F':
#         print("female")
#     case _:
#         print("Enter M or F only")