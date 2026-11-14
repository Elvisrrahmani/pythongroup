class Dog:
    def __init__(self,name):
        self.name = name

    def sound(self):
        print(f"{self.name} makes the sound woof")


class Cat:
    def __init__(self,name):
        self.name = name

    def sound(self):
        print(f"{self.name} makes the sound meow")

class Bird:
     def __init__(self,name):
        self.name = name

     def sound(self):
        print(f"{self.name} makes the sound woof")

dog=Dog("buddy")
cat=Cat("whiskeras")
bird=Bird("LL")

for Animal in (dog,cat,bird):
    animal.sound()
