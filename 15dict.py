# # 1. Create a Dictionary with at least 5 key value pairs of the Student ID and Name 
# dict={10:"Amarnath",20:"Bhoomika",30:"Chandrika",40:"Dileep",50:"Eswar"}
# print(dict)
# # 1.1. Adding the values in dictionary 
# dict[60]="Ramya"
# print(dict)
# # 1.2. Updating the values in dictionary 
# dict[50]="Keerthi"
# print(dict)
# # 1.3. Accessing the value in dictionary 
# print(dict[60])
# # 1.4. Create a nested loop dictionary 
# nested_dict = {
#     1: {"name": "Pradeep", "age": 22},
#     2: {"name": "Rahul", "age": 21}
# }

# # 1.5. Access the values of nested loop dictionary 
# for key, value in nested_dict.items():
#     print("ID:", key)
#     for k, v in value.items():
#         print(k, ":", v)

# # 1.6. Print the keys present in a particular dictionary 
# print(dict.keys())
# # 1.7. Delete a value from a dictionary
# del dict[20]
# print(dict)