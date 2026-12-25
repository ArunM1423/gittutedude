from flask import Flask,render_template, request
from datetime import datetime
import requests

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

if __name__ == '__main__':
    app.run(host='127.0.0.1',port='8000',debug=True)