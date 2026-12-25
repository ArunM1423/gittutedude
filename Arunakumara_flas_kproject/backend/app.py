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

@app.route('/view')
def view():
    data = list(collection.find())
    for item in data:
        del item['_id']
    data = {
        "data": data
    }
    return jsonify(data)



if __name__ == '__main__':
    app.run(host='127.0.0.1', port='9000',debug=True)