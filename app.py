# importe le module Flask
from flask import Flask
from faker import Faker
from tabulate import tabulate

app = Flask(__name__)

# définition d'une route GET sur l'URL racine ('/')
@app.route('/')
def tableau():
    fake = Faker('fr_FR')
    data = []
    for _ in range(3):
        data.append([fake.name(),fake.email(), fake.city()])
    
    tableau = tabulate(data, headers=["Nom","Email","Ville"],tablefmt="html")
    return tableau 