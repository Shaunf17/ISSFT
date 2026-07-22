import random


class Car:
    def __init__(
        self,
        make,
        model,
        colour,
        horsepower,
        top_speed,
        weight,
        drag,
        reliability
    ):
        self.make = make
        self.model = model
        self.colour = colour

        self.horsepower = horsepower
        self.top_speed = top_speed
        self.weight = weight
        self.drag = drag
        self.reliability = reliability

        self.speed = 0
        self.distance = 0

        self.odds = self.calculate_odds()

    def calculate_odds(self):
        score = (
            self.horsepower * 0.45
            + self.top_speed * 0.35
            + self.reliability * 2
            - self.weight * 0.02
            - self.drag * 15
        )

        odds = 1000 / score

        return round(max(1.2, odds), 2)

    def accelerate(self):

        acceleration = random.randint(
            self.horsepower // 80,
            self.horsepower // 40
        )

        acceleration -= self.weight // 700
        acceleration = max(0, acceleration)

        self.speed += acceleration

        return acceleration

    def brake(self):

        amount = random.randint(5, 20)
        actual = min(amount, self.speed)
        self.speed -= actual

        return actual

    def apply_drag(self):

        actual = min(self.drag, self.speed)
        self.speed -= actual

        return actual

    def update(self):

        events = []

        acceleration = self.accelerate()

        if acceleration > 0:
            events.append(f"Accelerated +{acceleration}")

        if random.random() < 0.20:
            amount = self.brake()
            events.append(f"Braked -{amount}")

        if random.randint(1, 100) > self.reliability:
            amount = self.brake()
            events.append(f"Mechanical issue! -{amount}")

        drag = self.apply_drag()

        if drag > 0:
            events.append(f"Drag -{drag}")

        self.speed = min(self.speed, self.top_speed)

        self.distance += self.speed

        if not events:
            events.append("Cruising")

        return ", ".join(events)

    def reset(self):
        self.speed = 0
        self.distance = 0