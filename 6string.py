# # 1. Different ways creating a string 
# import re


# s1='Hello World' # Using Single Quotes
# s2="Hello World" # Using Double Quotes
# s3='''Hello World''' # Using Triple Quotes
# # 2. Concatenating two strings using + operator 
# s4=s1+s2
# # 3. Finding the length of the string 
# length=len(s1)
# print(length)
# # 4. Extract a string using Substring 
# substring=s1[0:5]
# print(substring)
# # 5. Searching in strings using index() 
# index=s1.index('World')
# print(index)
# # 6. Matching a String Against a Regular Expression With matches()
# import re
# text = input("Enter a string: ")
# pattern = r"^[A-Za-z0-9]+$"
# if re.fullmatch(pattern, text):
#     print("Matched")
# else:
#     print("Not Matched")

# # 7. Comparing strings  
# a=input("Enter first string: ")
# b=input("Enter second string: ")
# if a==b:
#     print("Strings are equal")
# else:
#     print("Strings are not equal")  
    
# # 8. startsWith(), endsWith() and compareTo() 

# s1 = input("Enter your city : ")
# if s1.startswith("Hyd"):
#     print("Your City is Hyderabad")
# if s1.endswith("luru"):
#     print("Your city is Bengaluru")

# # 9. Trimming strings with strip() 

# a =input("Enter a string with leading and trailing spaces: ")
# print("Before Strip:", a)
# ltrim=a.lstrip()
# print("After Lstrip:", ltrim)
# rtrim=a.rstrip()
# print("After Rstrip:", rtrim)
# trimmed = a.strip()
# print("After Strip:", trimmed)

# # 10. Replacing characters in strings with replace() 
# s = input("Enter a string: ")  # i like Hyderabad
# r=s.replace("Hyderabad", "Bengaluru")
# print("After my mood change : ",r)

# # 11. Splitting strings with split() 
# dob=input("Enter your Date of Birth Seperating with - : ")
# db=dob.split("-")
# print(db)

# # 12. Converting integer objects to Strings 
# n=int(input("Enter a number : "))
# s=str(n)
# print("String value:", s, "Data type:", type(s))

# # 13. Converting to uppercase and lowercase 
# s=input("Enter a string : ")
# upper=s.upper()
# print("Uppercase:", upper)
# lower=s.lower()     
# print("Lowercase:", lower)