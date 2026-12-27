#Create a User class with username and email. Create an Admin subclass with an additional role attribute and a method to display all details.
class user:
    def __init__(self,username,email):
        self.username=username
        self.email=email
class admin(user):
    def __init__(self,username,email,role):
        super().__init__(username,email)
        self.role=role
    def display(self):
        print("Username:", self.username)
        print("Email:", self.email)
        print("Role:", self.role)
name=input("enter the name:")
email=input("enter the mail:")
role=input("enter the role:")
a=admin(name,email,role)
a.display()
