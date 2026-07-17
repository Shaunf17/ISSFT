from flask import Flask, render_template, request
import random

app = Flask(__name__)

animals = [
    "Dog",
    "Cat",
    "Rabbit",
    "Hamster",
    "Parrot"
]

facts = [
    "Cats sleep for most of the day.",
    "Dogs have an incredible sense of smell.",
    "Rabbits can jump very high."
]


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/animals")
def show_animals():
    return render_template(
        "animals.html",
        animals=animals
    )


@app.route("/fact")
def fact():
    return render_template(
        "fact.html",
        fact=random.choice(facts)
    )


@app.route("/guess", methods=["GET","POST"])
def guess():

    message = ""

    if request.method == "POST":

        guess = int(request.form["guess"])

        if guess == 3:
            message = "Correct!"
        else:
            message = "Try again!"

    return render_template(
        "guess.html",
        message=message
    )


@app.route("/contact", methods=["GET","POST"])
def contact():

    name = ""
    animal = ""

    if request.method == "POST":
        name = request.form["name"]
        animal = request.form["animal"]

    return render_template(
        "contact.html",
        name=name,
        animal=animal
    )


app.run(debug=True)