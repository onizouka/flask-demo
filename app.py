from flask import Flask
from flask import jsonify

app = Flask(__name__)

@app.route('/')
def data():
    return jsonify({'name': 'Pikachu', 'power': 20, 'life': 50})


@app.route('/myroute')
def my():
    return jsonify({'name': 'jean', 'prenom': 'bon', 'age': 20, 'email': 'jeanbon@mail.com', 'ville': 'brest'})
