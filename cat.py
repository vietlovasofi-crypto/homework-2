import random


class cat:
    def __init__(self, name):
        self.name = name
        self.food = 50
        self.energy = 50

    def eat(self):
        print(self.name + " ест")
        self.food += 20
        self.energy += 5

    def sleep(self):
        print(self.name + " спит")
        self.energy += 20
        self.food -= 10

    def play(self):
        print(self.name + " играет")
        self.food -= 10
        self.energy -= 10


my_cat = cat("барсик")

for day in range(1, 11):
    print("день", day)
    act = random.choice([my_cat.eat, my_cat.sleep, my_cat.play])
    act()
    print("еда:", my_cat.food, "энергия:", my_cat.energy)
