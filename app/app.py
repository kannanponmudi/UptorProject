from flask import Flask, request, render_template
import joblib
import numpy as np
import pandas as pd

# --- Initialize Flask app ---
app = Flask(__name__)

# --- Load the trained model ---
model_path = 'model/readmission_model.pkl'
pipeline = joblib.load(model_path)

# --- Home route ---
@app.route('/')
def home():
    return render_template('index.html')

# --- Prediction route ---
@app.route('/predict', methods=['POST'])
def predict():
    try:
        gender_map = {'Female': 0, 'Male': 1, 'Unknown': 2}
        gender = gender_map.get(request.form['gender'], 0)  # default to 0 if missing

        sample_data = pd.DataFrame([{
            'gender': gender,
            'time_in_hospital': float(request.form['time_in_hospital']),
            'num_lab_procedures': float(request.form['num_lab_procedures']),
            'num_procedures': float(request.form['num_procedures']),
            'num_medications': float(request.form['num_medications']),
            'number_diagnoses': float(request.form['number_diagnoses']),
            'visit_frequency': float(request.form['visit_frequency']),
            'chronic_condition_count': float(request.form['chronic_condition_count']),
            'avg_procedures_per_day': float(request.form['avg_procedures_per_day']),
            'is_elderly': int(request.form['is_elderly']),
            'medication_change_flag': int(request.form['medication_change_flag']),
            'age_num': float(request.form['age_num']),
            'max_glu_serum': float(request.form['max_glu_serum']),
            'race': request.form['race'],
            'admission_type_id': int(request.form['admission_type_id']),
            'discharge_disposition_id': int(request.form['discharge_disposition_id']),
            'admission_source_id': int(request.form['admission_source_id']),
            'diag_1_group': request.form['diag_1_group'],
            'diag_2_group': request.form['diag_2_group'],
            'diag_3_group': request.form['diag_3_group']
        }])

        # Predict
        prediction = pipeline.predict(sample_data)[0]
        probability = pipeline.predict_proba(sample_data)[0][1]

        # Interpret result
        result_text = "High risk of readmission" if prediction == 1 else "Low risk of readmission"

        return render_template('index.html',
                               prediction_text=f"{result_text} (probability: {probability:.2f})")

    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {e}")

# --- Run the app ---
if __name__ == '__main__':
    app.run(debug=True)