from flask import Flask, request, render_template, jsonify
import joblib
import xgboost as xgb
import numpy as np
import os

app = Flask(__name__)

# Load model and vectorizer
MODEL_PATH = 'xgb_credit_risk.json'
VECTORIZER_PATH = 'dict_vectorizer.joblib'

try:
    model = xgb.Booster()
    model.load_model(MODEL_PATH)
    dv = joblib.load(VECTORIZER_PATH)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None
    dv = None

def predict_risk(customer_data):
    """
    Predict credit risk for a customer
    
    Args:
        customer_data: Dictionary containing customer features
    
    Returns:
        Tuple of (risk_score, risk_category)
    """
    if model is None or dv is None:
        return 0.0, "Error"
    
    try:
        # Transform input data using DictVectorizer
        X = dv.transform(customer_data)
        
        # Predict probability
        prediction = model.predict(xgb.DMatrix(X))
        risk_score = float(prediction[0])
        
        # Categorize risk
        if risk_score < 0.3:
            risk_category = "Low"
        elif risk_score < 0.7:
            risk_category = "Medium"
        else:
            risk_category = "High"
        
        return risk_score, risk_category
    
    except Exception as e:
        print(f"Prediction error: {e}")
        return 0.0, "Error"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        data = {
            'person_age': int(request.form['person_age']),
            'person_income': float(request.form['person_income']),
            'person_emp_length': float(request.form['person_emp_length']),
            'loan_amnt': float(request.form['loan_amnt']),
            'loan_int_rate': float(request.form['loan_int_rate']),
            'loan_percent_income': float(request.form['loan_percent_income']),
            'cb_person_cred_hist_length': int(request.form['cb_person_cred_hist_length']),
            'person_home_ownership': request.form['person_home_ownership'],
            'loan_intent': request.form['loan_intent'],
            'loan_grade': request.form['loan_grade'],
            'cb_person_default_on_file': request.form['cb_person_default_on_file']
        }
        
        # Make prediction
        risk_score, risk_category = predict_risk(data)
        
        # Calculate probability percentage
        probability = round(risk_score * 100, 2)
        
        # Return results
        return render_template('result.html', 
                             risk_score=risk_score,
                             probability=probability,
                             risk_category=risk_category)
    
    except Exception as e:
        return render_template('error.html', error=str(e))

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None,
        "vectorizer_loaded": dv is not None
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
