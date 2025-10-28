# animals_polymorphism.py
# Author: Angeline Wamaitha
# Purpose: Demonstrate polymorphism in Python using the same method name.

class Animal:
    def move(self):
        print("The animal moves around.")

class Dog(Animal):
    def move(self):
        print("🐶 The dog runs happily.")

class Bird(Animal):
    def move(self):
        print("🐦 The bird flies in the sky.")

class Fish(Animal):
    def move(self):
        print("🐟 The fish swims in the water.")

# Create a list of animals
animals = [Dog(), Bird(), Fish()]

# Call the same method for each animal
for animal in animals:
    animal.move()