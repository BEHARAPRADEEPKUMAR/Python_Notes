# # 1. Write a function to add integer values of an list
# def add(a):
#     sum=0
#     for i in a:
#         sum+=i
#     return sum
# a=[1,2,3,4,5]
# print(add(a))

# # 2. Write a function to calculate the average value of an array of integers 
# def avg(a):
#     sum=0
#     for i in a:
#         sum+=i
#     return sum/len(a)
# print(avg(a))

# # 3. Write a program to find the index of an list element 
# def index(a,n):
#     for i in range(len(a)):
#         if a[i]==n:
#             return i
# a=[1,2,4,3,4,5]
# n=3
# print(index(a,n))

# # 4. Write a function to test if list contains a specific value 
# def f1(a,n):
#     if n in a:
#         return True
#     return False
# a=[1,2,4,3,4,5]
# n=5
# print(f1(a,n))

# # 5. Write a function to remove a specific element from an list
# def f2(a,n):
#     for i in a:
#         if i==n:
#             a.remove(i)
#     return a
# a=[1,2,4,3,4,5]
# n=4 
# print(f2(a,n))

# # 6. Write a function to copy an array to another array 
# def f3(a):
#     b=[]
#     for i in a:
#         b.append(i)
#     return b
# a=[1,2,4,3,4,5]
# print(f3(a))    

# # 7. Write a function to insert an element at a specific position in the array 

# def f4(a,i,n):
#     a.insert(i,n)
#     return a
# a=[1,2,4,3,4,5]
# i=int(input("Enter Index : "))
# n=int(input("enter value : "))
# print(f4(a,i,n))  

# # 8. Write a function to find the minimum and maximum value of an array 
# def minmax(a):
#     min=a[0]
#     max=a[0]
#     for i in a:
#         if min>i:
#             min=i
#         if max<i:
#             max=i
#     return f'Minimum value: {min} Maximum value: {max}'
# print(minmax(a))

# # 9. Write a function to reverse an list of integer values 
# def rev(a):
#     b=[]
#     for i in range(len(a)-1,-1,-1):
#         b.append(a[i])
#     return b  
# a=[1,2,3,4,5]  
# print(rev(a))
        
# # 10. Write a function to find the duplicate values of an array 
# def dup(a):
#     b=[]
#     for i in a:
#         if a.count(i)>1 and i not in b:
#             b.append(i)
#     return b
# a=[0,1,1,2,2,3,9,3,3,3,3,4,5,6,8,6,6,6,6,6,7,7,7]
# print(dup(a))

# # 11. Write a program to find the common values between two list
# a=[1,2,3,4,5,6]
# b=[5,6,7,8,9,10]
# c=[]
# for i in a:
#     for j in b:
#         if i==j:
#             c.append(i)
            
# print(c)


# # 12. Write a method to remove duplicate elements from an list

# class C1():
#     def f1(self,a):
#         b=[]
#         for i in a:
#             if i not in b:
#                 b.append(i)
#         return b
        
# a=[0,1,1,2,2,3,9,3,3,3,3,4,5,6,8,6,6,6,6,6,7,7,7]
# c=C1()
# print(c.f1(a))

# # 13. Write a method to find the second largest number in an list

# class second():
#     def m1(self,a):
#         l=0
#         sl=0
#         for i in a:
#             if i>l:
#                 sl=l
#                 l=i
#             elif i>sl and i!=l:
#                 sl=i
#         return sl
# a=[1,5,2,7,10,12,4,3,17,-5]
# s=second()  
# print(s.m1(a))
        
# # 14. Write a method to find the second largest number in an list

# class second():
#     def m1(self,a):
#         l=0
#         sl=0
#         for i in a:
#             if i>l:
#                 sl=l
#                 l=i
#             elif i>sl and i!=l:
#                 sl=i
#         return sl
# a=[1,5,2,7,10,12,4,3,17,-5]
# s=second()  
# print(s.m1(a))

# # 15. Write a method to find number of even number and odd numbers in an array 
# class C1():
#     def m1(self,a):
#         even=0
#         odd=0
#         for i in a:
#             if i%2==0:
#                 even+=1
#             else:
#                 odd+=1
#         return f"Even : {even} , Odd : {odd}"
# a=[1,2,3,1,3,4,5,6,7,8,18,20,19,16]
# c=C1()
# print(c.m1(a))

# # 16. Write a function to get the difference of largest and smallest value in list

# def diff(a):
#     l=0
#     s=a[0]
#     for i in a:
#         if i>l:
#             l=i
#     for j in a:
#         if j<s:
#             s=j
#     return l-s
# a=[1,2,3,1,3,4,5,6,7,8,18,19,16]
# print(diff(a))

# # 17. Write a method to verify if the list contains two specified elements(12,23) 
# class C1:
#     def m1(self,a):
#         if 12 in a and 23 in a:
#             return "Both elements are present"
#         elif 12 in a or 23 in a:
#             return "One element is present"
#         else:
#             return "Both elements are Not present"
# a=[1,2,3,4,5,6,7,8,9,10,11,12]
# c=C1()
# print(c.m1(a))

# # 18. Write a program to remove the duplicate elements and return the new array 

# class C1():
#     def f1(self,a):
#         b=[]
#         for i in a:
#             if i not in b:
#                 b.append(i)
#         return b
        
# a=[0,1,1,2,2,3,9,3,3,3,3,4,5,6,8,6,6,6,6,6,7,7,7]
# c=C1()
# print(c.f1(a))