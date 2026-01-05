from flask import Flask, render_template, request
import random

app = Flask(__name__)  #objektno orientirano programiranje...Objekti imajo svojo funkcijo... (class). app je 
#dejanska instanca 

# Dictionary with country:capital pairs
country_capital = {


    "Slovenia": "Ljubljana",
    "Austria": "Vienna",
    "Croatia": "Zagreb",
    "Italy": "Rome",
    "Hungary": "Budapest",
    "Belgium": "Brussels",
    "Bulgaria": "Sofia",
    "Cyprus": "Nicosia",
    "Czech Republic": "Prague",
    "Denmark": "Copenhagen",
    "Estonia": "Tallinn",
    "Finland": "Helsinki",
    "France": "Paris",
    "Germany": "Berlin",
    "Greece": "Athens",
    "Ireland": "Dublin",
    "Latvia": "Riga",
    "Lithuania": "Vilnius",
    "Luxembourg": "Luxembourg City",
    "Malta": "Valletta",
    "Netherlands": "Amsterdam",
    "Poland": "Warsaw",
    "Portugal": "Lisbon",
    "Romania": "Bucharest",
    "Slovakia": "Bratislava",
    "Spain": "Madrid",
    "Sweden": "Stockholm"
}

@app.route("/", methods=["GET", "POST"])
def index():
    result = None #način kako pustiti prazno spremenljivko. 


    #Samo preverjamo če uporabnik pošlje odgovor
    if request.method == "POST":
        user_answer = request.form.get("answer")
        correct_answer = request.form.get("correct_answer")

        if user_answer.strip().lower() == correct_answer.lower(): #varovalka, ki pokrije nekaj scenarijev...
            result = "Correct!"
        else:
            result = f"Wrong, correct answer was {correct_answer}"

    country = random.choice(list(country_capital.keys()))
    capital = country_capital[country]

    question = f"What is the capital city of {country}?"
  #med tem ko uporabnik odpre aplikacijo lahko že vidi vprašanje
    return render_template("index.html", question=question, correct_answer=capital, result=result)  #vrednost correct_answer pošljemo v index
     #vrednosti in spremenljivke pošljemo v html s to ukazno vrstico
if __name__ == "__main__": #preveriš če je name == main. A kličeš funkcijo run v isti datoteki kot je bila definirana.
    app.run()  #strežnik lahko zaženeš samo iz lastne datoteke