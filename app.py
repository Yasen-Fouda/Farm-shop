from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__,static_folder=".",static_url_path="")
CORS(app)

products = [
    {"name": "Tomatoes", "price": 30},
    {"name": "Oranges", "price": 20},
    {"name": "Cucumbers", "price": 25},
]

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/products")
def get_products():
    return jsonify(products)

if __name__ == "__main__":
    app.run(host="0.0.0.0")
