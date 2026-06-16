# Inheritance using School  System

class Person:
    def walk(self):
        print("Person is walking")
        
class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")
        
class Student(Person):
    def study(self):
        print("Student is studying")
        
teacher = Teacher()
student = Student()
        
teacher.walk()
teacher.teach()
student.walk()
student.study()
