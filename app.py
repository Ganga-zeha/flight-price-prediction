from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__, static_url_path='/static', static_folder='C:/Users/USER/Downloads/flight prediction (3)/flight prediction/static')


# Load the model
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

@app.route('/')
def welcome():
    return render_template('welcome.html')

@app.route('/input', methods=['POST'])
def input():
    return render_template('input.html')

@app.route('/result', methods=['POST'])
def result():
    # Get data from form
    airline = request.form['airline']
    source_city = request.form['source_city']
    departure_time = request.form['departure_time']
    stops = request.form['stops']
    destination_city = request.form['destination_city']
    airline_class = request.form['class']
    days_left = int(request.form['days_left'])

    # Encode categorical variables
    if airline == 'SpiceJet':
        airline1 = 0
    elif airline == 'AirAsia':
        airline1 = 1
    elif airline == 'Vistara':
        airline1 = 2
    elif airline == 'GO_FIRST':
        airline1 = 3
    elif airline == 'Indigo':
        airline1 = 4
    elif airline == 'Air_India':
        airline1 = 5

    if source_city == 'Delhi':
        source = 0
    elif source_city == 'Mumbai':
        source = 1

    if departure_time == 'Evening':
        departure_time1 = 0
    elif departure_time == 'Early_Morning':
        departure_time1 = 1
    elif departure_time == 'Morning':
        departure_time1 = 2
    elif departure_time == 'Afternoon':
        departure_time1 = 3
    elif departure_time == 'Night':
        departure_time1 = 4
    elif departure_time == 'Late_Night':
        departure_time1 = 5

    if stops == 'zero':
        stops1 = 0
    elif stops == 'one':
        stops1 = 1
    elif stops == 'two_or_more':
        stops1 = 2

    if destination_city == 'Delhi':
        destin = 0
    elif destination_city == 'Mumbai':
        destin = 1

    if airline_class == 'Economy':
        class1 = 0
    elif airline_class == 'Business':
        class1 = 1

    # Make prediction
    prediction = model.predict([[airline1, source, departure_time1, stops1, destin, class1, days_left]])

    return render_template('result.html', prediction=prediction)

@app.route('/welcome')
def go_back_to_welcome():
    return render_template('welcome.html')

if __name__ == '__main__':
    app.run(debug=True)
