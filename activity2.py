class Animal:
    def move(self):
        pass  # Abstract method (to be overridden)

class Dog(Animal):
    def move(self):
        print("give me a brief  Running on the ground!")

class Bird(Animal):
    def move(self):
        print(" Flying in the sky!")

class Fish(Animal):
    def move(self):
        print(" Swimming in the water!")

# Polymorphism in action
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()
