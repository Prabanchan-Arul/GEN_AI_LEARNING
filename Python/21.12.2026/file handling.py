# file creation
file = open("data/customer.txt","w")
file.write("hello this is the example file for file handling\n")
file.write("customer info\n")
file.write("customer name: praba\n")
file.write("customer age: 21\n")
file.close()
print("file created successfully")

# x will create a new file if the file does not exist and will throw an error if the file already exists

file = open("data/customer.txt","x")
file.write("hello this is the example file for file handling\n")
file.write("customer info\n")
file.write("customer name: praba\n")
file.write("customer age: 21\n")
file.close()
print("file created successfully")

#read
file = open("data/customer.txt","r")
print(file.read())

# append
file = open("data/customer.txt","a")
file.write("customer address: chennai\n")
file.close()
print("file updated successfully")

# append and read
file = open("data/customer.txt","a+")
file.write("customer state: tamilnadu\n")
file.seek(0)
print(file.read())

# with statement
with open("data/customer.txt","r") as file:
    print(file.read())  

# delete file
import os
os.remove("data/customer.txt")