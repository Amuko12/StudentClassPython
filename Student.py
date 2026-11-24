class Student:
    def __init__(self,studentID,name,age,course):
        self.studentID = studentID
        self.name = name
        self.age = age
        self.course = course

    def display_info(self):
        print("Student ID:", self.studentID)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
#creating an object.
student1=Student(2005,"Laureen",21,"CIS") 
#displaying information about a student.
student1.display_info()       