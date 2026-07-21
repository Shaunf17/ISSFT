import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score

def train():
    # Create a pandas DataFrame
    file = Path(__file__).parent / "spam.csv"

    df = pd.read_csv(file, encoding='latin-1')

    df = df.iloc[:, :2]  # Keep only the first two columns
    df.columns = ['label', 'email']  # Rename columns for clarity

    # Vectorize the email text
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(df['email'])
    y = df['label']

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5, random_state=42)

    # Initialize the Naive Bayes model
    model = MultinomialNB()

    # Train the model
    model.fit(X_train, y_train)

    # Predict on the test set
    y_pred = model.predict(X_test)

    # Evaluate the model
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model Accuracy: {accuracy * 100:.2f}%")

    return model, vectorizer

def predict(model, vectorizer, new_email):
    new_email_transformed = vectorizer.transform(new_email)
    prediction = model.predict(new_email_transformed)
    probability = model.predict_proba(new_email_transformed).max() * 100
    return prediction[0], probability

if __name__ == "__main__":
    model, vectorizer = train()
    while True:
        new_email = input("Enter an email to classify (or type 'exit' to quit): ")
        if new_email.lower() == 'exit':
            break
        prediction, probability = predict(model, vectorizer, [new_email])
        print(f"The email is classified as: {prediction}")
        print(f"Prediction confidence: {probability:.2f}%")