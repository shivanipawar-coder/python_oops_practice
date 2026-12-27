class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("name:",self.name)
        print("age;",self.age)
class student(person):
    def __init__(self,name,age,rollno):
        super().__init__(name,age)
        self.rollno=rollno
    def show(self):
        super().display()
        print("roll number:",self.rollno)

name=input("enter the name:")
age=int(input("enter the age:"))
rollno=int(input("enter the rollno:"))
s1=student(name,age,rollno)
s1.show()