# Set and Dictionary

students = {"Rahul", "Aman", "Priya", "Rahul", "Neha", "Aman"}

print("Students Set:")
print(students)

students.add("Rohit")

print("\nAfter Adding New Student:")
print(students)

student_marks = {
    "Rahul": 82,
    "Aman": 65,
    "Priya": 55,
    "Neha": 91
}

print("\nResult:")

for name, marks in student_marks.items():
    if marks > 75:
        print(name, ":", marks, "- Distinction")
    elif marks >= 60:
        print(name, ":", marks, "- Pass")
    else:
        print(name, ":", marks, "- Fail")