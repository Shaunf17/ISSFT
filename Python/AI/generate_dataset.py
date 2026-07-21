import random
import pandas as pd

random.seed(42)

rows = []

for _ in range(50000):

    age = random.randint(20, 350)                     # Years old
    condition = random.randint(1, 10)                 # 1 = poor, 10 = mint
    historical = random.randint(1, 10)                # Historical significance
    rarity = random.randint(1, 10)                    # How rare it is

    # Hidden pricing formula
    price = (
        age * 18 +
        condition * 350 +
        historical * 900 +
        rarity * 1000
    )

    # Bonus for exceptionally old antiques
    if age > 200:
        price += (age - 200) * 35

    # Rare items become disproportionately valuable
    if rarity >= 8:
        price += rarity * 1200

    # Historically important items also receive a premium
    if historical >= 8:
        price += historical * 900

    # Small amount of randomness to simulate real-world variation
    price += random.randint(-750, 750)

    price = max(50, round(price))

    rows.append([
        age,
        condition,
        historical,
        rarity,
        price
    ])

df = pd.DataFrame(
    rows,
    columns=[
        "Age",
        "Condition",
        "HistoricalRelevance",
        "Rarity",
        "Price"
    ]
)

df.to_csv("antiques.csv", index=False)

print(df.head())
print(f"\nGenerated {len(df)} antiques.")