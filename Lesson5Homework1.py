class Pet:
    def __init__(self, name, health):
        self.name = name
        self.__health = 0
        self.set_health(health)

    def set_health(self, health):
        if 0 <= health <= 100:
            self.__health = health
        else:
            print("Health Must be between 0 to 100!")

    def get_health(self):
        return self.__health

    def care_action(self):
        print(self.name, "needs care.")

class Dog(Pet):
    def care_action(self):
        print(self.name, "Needs a Walk!")

class Cat(Pet):
    def care_action(self):
        print(self.name, "Needs a lot of Affection!")

class Rabbit(Pet):
    def care_action(self):
        print(self.name, "Needs a lot of pets and carrots")

pets = [
    Dog("Buddy", 90),
    Cat("Whiskers", 80),
    Rabbit("Marshmellow", 97),
]

pets[0].set_health(99)

print("My Pet Care Dashboard!")
print("----------------------")

for pet in pets:
    print("Pet:", pet.name)
    print("Health:", pet.get_health())
    pet.care_action()
    print()