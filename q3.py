class Cat:
    """a cat"""
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return f"a Cat names {self.name}"
    def speak(self):
        print(f"{self.name} says meow!")

ella = Cat("Ella")
ella.speak()

class Dog:
    """a dog"""
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return f"a DOG named {self.name}"
    def speak(self):
        print(f"I AM {self.name} AND I SAY WOOF")

ido = Dog("IDO")
zeke = Dog("ZEKE")
aaron = Dog("A-A RON")
ido.speak()
zeke.speak()
aaron.speak()
