from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)

# Load model
try:
    with open('random_forest_regression_model.pkl', 'rb') as file:
        model = pickle.load(file)
    print("✅ Model loaded successfully!")
except:
    print("❌ Model not found or corrupted. Please run train_model.py first.")
    model = None

@app.route('/')
def home():
    return render_template('index.html', prediction_text="")

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return render_template('index.html', prediction_text="Error: Model not loaded")
    
    try:
        # Get form data
        Year = int(request.form['Year'])
        Present_Price = float(request.form['Present_Price'])
        Kms_Driven = int(request.form['Kms_Driven'])
        Fuel_Type = request.form['Fuel_Type']
        Seller_Type = request.form['Seller_Type']
        Transmission = request.form['Transmission']
        Owner = int(request.form['Owner'])
        
        # Create input data with exact same structure as training
        input_data = {
            'Present_Price': [Present_Price],
            'Kms_Driven': [Kms_Driven],
            'Owner': [Owner],
            'no_year': [2020 - Year],
            'Fuel_Type_Diesel': [1 if Fuel_Type == 'Diesel' else 0],
            'Fuel_Type_Petrol': [1 if Fuel_Type == 'Petrol' else 0],
            'Seller_Type_Individual': [1 if Seller_Type == 'Individual' else 0],
            'Transmission_Manual': [1 if Transmission == 'Manual' else 0]
        }
        
        # Convert to DataFrame
        input_df = pd.DataFrame(input_data)
        
        # Make prediction
        prediction = model.predict(input_df)[0]
        output = round(prediction, 2)
        
        if output < 0:
            result = "Sorry, you cannot sell this car."
        else:
            result = f"You can sell the car at ₹{output} lakhs."
            
    except Exception as e:
        result = f"Error: {str(e)}"
    
    return render_template('index.html', prediction_text=result)

#if __name__ == "__main__":
    #app.run(host = '0.0.0.0', port = 8080)

if __name__ == "__main__":
    app.run(debug = True)





    