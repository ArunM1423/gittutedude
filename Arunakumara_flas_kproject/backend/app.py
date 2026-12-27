from flask import Flask, request, jsonify
from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# MongoDB Connection
uri = os.getenv("uri")  # Make sure .env contains: uri=your_mongodb_uri
client = MongoClient(uri)

db = client.test
collection = db["flask"]

# Flask App
app = Flask(__name__)


@app.route('/next')
def next_page():
    return "It is next page!!"


@app.route('/api/<name>')
def name(name):
    if len(name) > 5:
        return "Too long name!!!!"
    else:
        return f"Welcome {name}"


@app.route('/add/<a>/<b>')
def add(a, b):
    answer = int(a) + int(b)

    result = {
        "ans": answer
    }

    return jsonify(result)


@app.route('/api')
def api():
    name = request.values.get('name')
    age = request.values.get('age')

    if not age:
        return "Age is required"

    age = int(age)

    if age > 18:
        return f"Welcome to site {name}"
    else:
        return "Sorry, not allowed"

@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.json)

    result = collection.insert_one(form_data)

    return "Data submitted successfully!!!!"

@app.route('/view', methods=['GET'])
def view():
    data = list(collection.find())
    for item in data:
        del item['_id']
    data = {
        "data": data
    }
    return jsonify(data)
######################################################################################################
@app.route("/")
def home():
    return {
        "message": "Flask Backend Running Successfully",
        "status": "success"
    }

@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():

    item_name = request.form.get(
        "itemName", ""
    ).strip()

    item_description = request.form.get(
        "itemDescription", ""
    ).strip()

    if not item_name or not item_description:
        return {
            "error": "Item Name and Description are required"
        }, 400

    todo_data = {
        "itemName": item_name,
        "itemDescription": item_description
    }

    try:
        result = collection.insert_one(todo_data)

        return {
            "message": "To-Do item stored successfully",
            "id": str(result.inserted_id)
        }, 201

    except Exception:
        app.logger.exception("Failed to save To-Do item")

        return {
            "error": "Database operation failed"
        }, 500
######################################################################################################

if __name__ == '__main__':
    app.run(host='127.0.0.1', port='9000',debug=True)