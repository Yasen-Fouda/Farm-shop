from flask import Flask, jsonify, request, send_from_directory
import json, os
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
DATA_DIR = os.environ.get("DATA_DIR", "/data")
ORDERS_FILE = os.path.join(DATA_DIR, "orders.json")

@app.route("/orders", methods=["POST"])
def add_order():
    order = request.get_json()
    os.makedirs(DATA_DIR, exist_ok=True)
    orders = []
    if os.path.exists(ORDERS_FILE):
        with open(ORDERS_FILE) as f:
            orders = json.load(f)
    orders.append(order)
    with open(ORDERS_FILE, "w") as f:
        json.dump(orders, f)
    return jsonify(order), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0")
