class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Bird:
    def speak(self):
        return "Chirp!"

# Same method name, different behaviors
animals = [Dog(), Cat(), Bird()]

for animal in animals:
    print(animal.speak())  # Each speaks differently!

# Output:
# Woof!
# Meow!
# Chirp!