# File Reader System

try:
    filename = input("Enter filename: ")

    with open(filename, "r") as file:
        content = file.readlines()

        if len(content) == 0:
            print("File is empty!")
        else:
            print("Total number of lines:", len(content))

except FileNotFoundError:
    print("File does not exist!")

finally:
    print("Operation complete!")