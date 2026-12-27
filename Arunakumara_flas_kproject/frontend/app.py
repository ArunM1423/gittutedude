from flask import Flask,render_template, request
from datetime import datetime
import requests
import os

BACKEND_URL = 'http://127.0.0.1:9000'

# Flask App
app = Flask(__name__)

@app.route('/')
def home():
    day_of_week = datetime.now().strftime('%A')
    return render_template(
        'index.html',
        day_of_week=day_of_week
    )
@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)

    requests.post(BACKEND_URL + '/submit', json=form_data)

    return "Data submitted successfully!!!!"

@app.route('/get_data')
def get_data():
    response = requests.get(BACKEND_URL + '/view')
    return response.json()

@app.route("/todo")
def todo():
    return render_template("todo.html")

######################################################################################
@app.route("/submittodoitem", methods=["POST"])
def submit_todo():

    data = {
        "itemName": request.form.get("itemName", "").strip(),
        "itemDescription": request.form.get(
            "itemDescription", ""
        ).strip()
    }

    if not data["itemName"] or not data["itemDescription"]:
        return "Both fields are required", 400

    try:
        response = requests.post(
            f"{BACKEND_URL}/submittodoitem",
            data=data,
            timeout=10
        )

        if response.status_code == 201:
            return "To-Do item submitted successfully!"

        return (
            f"Backend returned an error: {response.text}",
            response.status_code
        )

    except requests.RequestException:
        return "Unable to connect to backend", 502
################################################################################################
if __name__ == '__main__':
    app.run(host='127.0.0.1',port='8000',debug=True)