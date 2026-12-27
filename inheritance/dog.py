class animal:
    def eat(self):
        print("animal eating")
class dog(animal):
    def bark(self):
        print("dag is barking")
d=dog()
d.bark()
d.eat()