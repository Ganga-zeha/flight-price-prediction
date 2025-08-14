import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

# Read the dataset
flight_price = pd.read_csv(r'C:/Users/user/3D Objects/flight prediction/flight_price.csv')

# Encoding categorical variables
flight_price.replace({'airline': {'SpiceJet': 0, 'AirAsia': 1, 'Vistara': 2, 'GO_FIRST': 3, 'Indigo': 4, 'Air_India': 5}}, inplace=True)
flight_price.replace({'source_city': {'Delhi': 0, 'Mumbai': 1}}, inplace=True)
flight_price.replace({'departure_time': {'Evening': 0, 'Early_Morning': 1, 'Morning': 2, 'Afternoon': 3, 'Night': 4, 'Late_Night':5}}, inplace=True)
flight_price.replace({'stops': {'zero': 0, 'one': 1, 'two_or_more': 2}}, inplace=True)
flight_price.replace({'destination_city': {'Delhi': 0, 'Mumbai': 1}}, inplace=True)
flight_price.replace({'class': {'Economy': 0, 'Business': 1}}, inplace=True)

# Split data into features and target
X = flight_price.drop(['price'], axis=1)
y = flight_price['price']

# Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

# Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Save the model to disk
with open('model.pkl', 'wb') as file:
    pickle.dump(model, file)
