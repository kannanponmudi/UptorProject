import joblib

import numpy as np
import pandas as pd


# --- Step 1: Load the saved pipeline ---
model_path = "model/readmission_model.pkl"
pipeline = joblib.load(model_path)
print("✅ Model pipeline loaded successfully!")

# --- Step 2: Create a sample input (raw data as used before training) ---
# Make sure the column names and order match what your pipeline expects
gender_map = {'Female': 0, 'Male': 1, 'Unknown': 2}

# Create sample input
sample_data = pd.DataFrame([{
    'gender': gender_map['Male'],  # encoded numeric value
    'time_in_hospital': 5,
    'num_lab_procedures': 45,
    'num_procedures': 2,
    'num_medications': 13,
    'number_diagnoses': 8,
    'visit_frequency': 0,
    'chronic_condition_count': 2,
    'avg_procedures_per_day': 0.4,
    'is_elderly': 1,
    'medication_change_flag': 1,
    'age_num': 5,
    'max_glu_serum': 200,  # or encoded version
    'race': 'Caucasian',
    'admission_type_id': 1,
    'discharge_disposition_id': 1,
    'admission_source_id': 7,
    'diag_1_group': 'Circulatory',
    'diag_2_group': 'Endocrine',
    'diag_3_group': 'Respiratory'
}])

print("\nSample input:")
print(sample_data)

# --- Step 3: Predict ---
prediction = pipeline.predict(sample_data)[0]
probability = pipeline.predict_proba(sample_data)[0][1]

# --- Step 4: Display results ---
print("\nPrediction result:")
if prediction == 1:
    print(f"🔴 High risk of readmission (probability: {probability:.2f})")
else:
    print(f"🟢 Low risk of readmission (probability: {probability:.2f})")