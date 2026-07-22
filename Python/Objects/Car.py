import random
import time
import os

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

class Car:
    def __init__(self, make, model, colour, odds):
        self.make = make
        self.model = model
        self.colour = colour
        self.odds = odds
        self.speed = 0
        self.distance = 0

    def accelerate(self):
        self.speed += random.randint(1, 10)

    def move(self):
        self.distance += self.speed

    def reset(self):
        self.speed = 0
        self.distance = 0


class Account:
    def __init__(self, name, money):
        self.name = name
        self.money = money
        self.bet = 0
        self.car = None


class Race:
    def __init__(self, cars, finish=500):
        self.cars = cars
        self.finish = finish

    def display_cars(self):
        print("\nAvailable Cars")
        print("-" * 40)

        for i, car in enumerate(self.cars, start=1):
            print(f"{i}. {car.make} {car.model} ({car.colour})  Odds: {car.odds}")

    def take_bets(self, accounts):

        print("\nBETS ARE OPEN!\n")

        for account in accounts:

            print(f"\n{account.name}'s turn")
            print(f"Balance: £{account.money}")

            self.display_cars()

            while True:
                try:
                    choice = int(input("Choose a car: ")) - 1

                    if choice not in range(len(self.cars)):
                        raise ValueError

                    amount = float(input("Bet amount: £"))

                    if amount <= 0:
                        print("Bet must be greater than zero.")
                        continue

                    if amount > account.money:
                        print("Not enough money.")
                        continue

                    account.money -= amount
                    account.bet = amount
                    account.car = self.cars[choice]

                    break

                except ValueError:
                    print("Invalid input.")

    def run(self):

        while True:

            clear_screen()

            # Move every car
            random.shuffle(self.cars)

            for car in self.cars:
                car.accelerate()
                car.move()

                # End the race immediately if this car wins
                if car.distance >= self.finish:
                    clear_screen()

                    print("=" * 50)
                    print("🏁 FINAL STANDINGS")
                    print("=" * 50)

                    standings = sorted(
                        self.cars,
                        key=lambda c: c.distance,
                        reverse=True
                    )

                    for position, c in enumerate(standings, start=1):
                        print(f"{position}. {c.make:12} {c.distance:.0f}m")

                    print(f"\n🏆 {car.make} {car.model} wins!")
                    return car

            # Sort by distance for display
            standings = sorted(
                self.cars,
                key=lambda c: c.distance,
                reverse=True
            )

            print("=" * 50)
            print("🏎️  LIVE LEADERBOARD  🏎️")
            print("=" * 50)

            for position, car in enumerate(standings, start=1):

                progress = min(int((car.distance / self.finish) * 40), 40)

                print(
                    f"{position}. "
                    f"{car.make:12} |"
                    + "=" * progress
                    + ">"
                    + " " * (40 - progress)
                    + f"| {car.distance:.0f}m"
                )

            time.sleep(1)

    def payout(self, winner, accounts):

        print("=" * 40)
        print("RESULTS")
        print("=" * 40)

        for account in accounts:

            if account.car == winner:

                winnings = account.bet * account.car.odds
                account.money += winnings + account.bet

                print(
                    f"{account.name} won £{winnings:.2f}! "
                    f"Balance: £{account.money:.2f}"
                )

            else:
                print(
                    f"{account.name} lost £{account.bet:.2f}. "
                    f"Balance: £{account.money:.2f}"
                )


# ------------------------
# Cars
# ------------------------

cars = [
    Car("Porsche", "911", "Silver", 2.0),
    Car("Ferrari", "Testarossa", "Red", 3.0),
    Car("Lamborghini", "Huracan", "Green", 4.5),
    Car("McLaren", "720S", "Orange", 5.0),
]

# ------------------------
# Players
# ------------------------

accounts = []

while True:

    name = input("Player name (or 'start'): ")

    if name.lower() == "start":
        break

    accounts.append(Account(name, 100))

# ------------------------
# Race
# ------------------------

race = Race(cars)

race.take_bets(accounts)

winner = race.run()

race.payout(winner, accounts)