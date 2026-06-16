# Employee System

import os


with open("employees.txt", "w") as file:
    file.write("Rahul - 25000\n")
    file.write("Aman - 28000\n")
    file.write("Priya - 30000\n")
    file.write("Neha - 27000\n")
    file.write("Rohit - 32000\n")


print("Original Data:")
with open("employees.txt", "r") as file:
    print(file.read())


with open("employees.txt", "a") as file:
    file.write("Karan - 35000\n")
    file.write("Pooja - 29000\n")


print("Updated Data:")
with open("employees.txt", "r") as file:
    print(file.read())


if os.path.exists("employees.txt"):
    print("File exist")
os.remove("employees.txt")
print("File deleted")