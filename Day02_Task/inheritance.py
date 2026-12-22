class Person:
    def __init__(self,name):
        self.name=name
    def greet(self):
        print("Hello, my name is",self.name)
class Student(Person):
    def __init__(self,name,roll_no):
        super().__init__(name)
        self.roll_no=roll_no
    def greet(self):
        print("Hello, my name is",self.name,"and my roll number is",self.roll_no)
class Teacher(Person):
    def __init__(self,name,subject):
        super().__init__(name)
        self.subject=subject

# create objects 
s1=Student("Asha", 101)
t1=Teacher("Meetsir", "Python")

# print details
print(s1.name)
print(s1.roll_no)
print(s1.greet())

print(t1.name)
print(t1.subject)
print(t1.greet())

# My opinion:
# Student should inherit from Person because
# Student is a type of Person and can reuse
# the name and greet() method

