class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks
    def display(self):
        print("Student Detail")
        print("Name:",self.name)
        print("Roll:",self.roll)
        print("marks:",self.marks)
s1=Student(input("enter the name of the student:"),int(input("enter the roll number:")),float(input("enter the marks:")))
s1.display()