import requests
from flask import Flask, render_template, jsonify

app = Flask(__name__)

def get_data():
    api_res = requests.get("https://data.techforpalestine.org/api/v2/killed-in-gaza/name-freq-en.json")
    data = api_res.json()
    men_deaths = data["totalPeople"]['man']
    wmn_deaths = data["totalPeople"]['woman']
    boy_deaths = data["totalPeople"]['boy']
    girl_deaths = data["totalPeople"]['girl']
    tot_deaths = int(men_deaths) + int(wmn_deaths) + int(boy_deaths) + int(girl_deaths)

    return {
        "men_deaths": men_deaths,
        "wmn_deaths": wmn_deaths,
        "boy_deaths": boy_deaths,
        "girl_deaths": girl_deaths,
        "tot_deaths": tot_deaths
    }

@app.route("/")
def home():
    return render_template("index.html")  # Solo l'HTML, senza dati

@app.route("/data")
def data_endpoint():
    return jsonify(get_data())  # Ogni volta ricarica i dati dall'API

if __name__ == "__main__":
    app.run(debug=True)
