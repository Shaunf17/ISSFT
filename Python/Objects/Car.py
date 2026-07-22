import random
import time

class Car:
    def __init__(self, make, model, colour, speed, odds):
        self.make = make
        self.model = model
        self.colour = colour
        self.speed = speed
        self.odds = odds
        self.distance = 0

    def accelerate(self, amount):
        self.speed += amount

    def brake(self, amount):
        self.speed -= amount

class Race:
    def __init__(self, cars):
        self.cars = cars
        self.finish = 500

class Account:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount
        self.bet = 0

car1 = Car("Porsche", "911", "Silver", 0, 0.5)
car2 = Car("Ferrari", "Testarossa", "Red", 0, 0.8)

race = Race([car1, car2])

accounts = []
while True:
    name = input("Enter your name")
    if name == "exit":
        break
    accounts.append(Account(name, 100))


print("=" * 50)
print("BETS ARE OPEN")
print("=" * 50)

for account in accounts:
    print("Make a choice: ")
    for car in race.cars:
        print(f"{race.cars.index(car) + 1}. {car.make} {car.model} : {car.odds}")

print("Race is starting!!!")
while True:


    car1.accelerate(random.randint(1, 10))
    car2.accelerate(random.randint(1, 10))

    car1.distance += car1.speed
    car2.distance += car2.speed

    print(f"{car1.make} is {car1.distance}m")
    print(f"{car2.make} is {car2.distance}m")

    if car1.distance >= race.finish:
        print("Car 1 has won!")
        break
    elif car2.distance >= race.finish:
        print("Car 2 has won!")
        break

    time.sleep(1)