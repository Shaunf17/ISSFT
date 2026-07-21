import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error


class AntiquePricePredictor:

    def __init__(self, filename):
        self.filename = filename
        self.model = RandomForestRegressor(
            n_estimators=200,
            random_state=42
        )

        self.load_data()
        self.train_model()

    def load_data(self):
        """Load the dataset and split it into training/testing sets."""

        df = pd.read_csv(self.filename)

        self.X = df[
            [
                "Age",
                "Condition",
                "HistoricalRelevance",
                "Rarity"
            ]
        ]

        self.y = df["Price"]

        (
            self.X_train,
            self.X_test,
            self.y_train,
            self.y_test
        ) = train_test_split(
            self.X,
            self.y,
            test_size=0.2,
            random_state=42
        )

    def train_model(self):
        """Train and evaluate the AI."""

        self.model.fit(self.X_train, self.y_train)

        predictions = self.model.predict(self.X_test)

        print("=" * 40)
        print("Model Performance")
        print("=" * 40)

        print(f"R² Score      : {r2_score(self.y_test, predictions):.3f}")
        print(f"Average Error : £{mean_absolute_error(self.y_test, predictions):.2f}")

        print("\nFeature Importance")

        for feature, importance in zip(
                self.X.columns,
                self.model.feature_importances_):

            print(f"{feature:<22} {importance:.1%}")

        print()

    def predict(self, age, condition, historical, rarity):
        """Predict the value of an antique."""

        item = pd.DataFrame({
            "Age": [age],
            "Condition": [condition],
            "HistoricalRelevance": [historical],
            "Rarity": [rarity]
        })

        return self.model.predict(item)[0]


def get_number(prompt, minimum, maximum):

    while True:

        try:

            value = int(input(prompt))

            if minimum <= value <= maximum:
                return value

            print(f"Please enter a value between {minimum} and {maximum}.")

        except ValueError:
            print("Please enter a valid number.")


def main():

    predictor = AntiquePricePredictor("antiques.csv")

    print("=" * 40)
    print(" Antique Price Predictor ")
    print("=" * 40)

    while True:

        print("\nEnter the details of an antique.")

        age = get_number("Age (20-350 years): ", 20, 350)
        condition = get_number("Condition (1-10): ", 1, 10)
        historical = get_number("Historical Relevance (1-10): ", 1, 10)
        rarity = get_number("Rarity (1-10): ", 1, 10)

        price = predictor.predict(
            age,
            condition,
            historical,
            rarity
        )

        print(f"\nEstimated Value: £{price:,.2f}")

        again = input("\nPredict another item? (y/n): ").lower()

        if again != "y":
            break

    print("\nGoodbye!")


if __name__ == "__main__":
    main()