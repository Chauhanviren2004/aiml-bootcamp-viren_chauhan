# # Task 1
# class Student:
#     def __init__(self,name,roll_number):
#         self.name=name
#         self.roll_number=roll_number
#         self.marks=[]
#     def add_marks(self,score):
#         self.marks.append(score)

#     def average_marks(self):
#         if len(self.marks)==0:
#             return 0
#         else:
#             return sum(self.marks)/len(self.marks)

#     def highest_marks(self):
#         if len(self.marks)==0:
#             return 0
#         else:
#             return max(self.marks)

#     def lowest_marks(self):
#         if len(self.marks)==0:
#             return 0
#         else:
#             return min(self.marks)
# s1=Student("Asha",101)
# s2=Student("Shyam",102)
# s3=Student("Ravi",103)

# #Add marks
# s1.add_marks(85)
# s1.add_marks(90)    
# s1.add_marks(78)

# s2.add_marks(92)
# s2.add_marks(88)
# s2.add_marks(95)

# s3.add_marks(75)
# s3.add_marks(80)
# s3.add_marks(70)

# #Average marks
# students=[s1,s2,s3]
# for student in students:
#     print("Name:",student.name)
#     print("Roll Number:",student.roll_number)
#     print("Average Marks:",student.average_marks())
#     print("Highest Marks:",student.highest_marks())
#     print("Lowest Marks:",student.lowest_marks())
#     print("-----------------------------")

# Task2 

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
        self.marks = []

    def add_marks(self, score):
        self.marks.append(score)

    def average_marks(self):
        if len(self.marks) == 0:
            return 0
        else:
            return sum(self.marks) / len(self.marks)

    def __str__(self):
        return f"{self.name} (roll {self.roll})"

    def __repr__(self):
        return f"Student(name='{self.name}', roll={self.roll})"

# create Students
s1=Student("Asha", 101)
s2=Student("Shyam", 102)

# Before __str__
# Ugly output: <__main__.Student object at memory_address>

#print students
print("Student Details:",s1)

#print students list
students = [s1, s2]
print(students) 