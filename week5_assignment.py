class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age  # Encapsulated attribute

    def introduce(self):
        return f"My name is {self.name} and I am {self._age} years old."

class Superhero(Person):
    def __init__(self, name, age, power, alias):
        super().__init__(name, age)
        self.power = power
        self.alias = alias

    def use_power(self):
        return f"{self.alias} uses {self.power}!"

    def introduce(self):
        # Polymorphism: overrides Person.introduce
        return f"I am {self.alias}, also known as {self.name}. My superpower is {self.power}."

# Use of the class:
hero = Superhero("Clark Kent", 30, "Flight", "Superman")
print(hero.introduce())
print(hero.use_power())