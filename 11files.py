# # 1. Write a program to read text file 
# f=open("file.txt","r")
# print(f.read())

# # 2. Write a program to write text to .txt file using  write() method
# f=open("file.txt","w")
# con=input("Enter the content to write in file: ")
# f.write(con + "\n")
# f.close()
# k=open("file.txt","r")
# print(k.read())
# k.close()


# # 3. Write a program to read a file stream 
# f=open("file.txt","r")
# print(f.read())
# f.close()

# # 4.Write a program to read a file a just to a particular index using seek() 

# file = open("file.txt", "r")
# file.seek(9)
# data = file.read()
# print(data)
# file.close()


# 5. Write a program to check whether a file is having read access and write access permissions
import os
file_path = "file.txt"
if os.access(file_path, os.R_OK):
    print("File has read access")
else:
    print("File does not have read access")
if os.access(file_path, os.W_OK):
    print("File has write access")
else:
    print("File does not have write access")
