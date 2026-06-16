# JSON Student Database

import json

students = [
    {"name": "Rahul", "age": 20, "city": "Delhi", "course": "Python", "marks": 85},
    {"name": "Aman", "age": 21, "city": "Mumbai", "course": "Java", "marks": 65},
    {"name": "Priya", "age": 19, "city": "Pune", "course": "Data Science", "marks": 90},
    {"name": "Neha", "age": 22, "city": "Chennai", "course": "AI", "marks": 72}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

with open("students.json", "r") as file:
    data = json.load(file)

print("Students with Marks > 70")

for student in data:
    if student["marks"] > 70:
        print(student)

print("Total Students:", len(data))