
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import pickle
import os

# Tiny dataset for demonstration if no external data provided
TINY_DATA = {
    'transcription': [
        "Patient presents with severe headache and nausea. Migraine suspected.",
        "Consultation for hypertension management. BP 150/90.",
        "Dermatology consult for rash on left arm.",
        "Orthopedic evaluation for knee pain after fall.",
        "Cardiology follow-up for arrhythmia.",
        
        "CBC results: Hemoglobin 13.5, WBC 6.5. Normal.",
        "Urinalysis: pH 6.0, specific gravity 1.015. No infection.",
        "Lipid panel: Total cholesterol 200, LDL 130.",
        "X-ray report: No fracture seen. Soft tissue swelling.",
        "MRI Brain: Normal study. No acute infarct.",
        
        "Discharge Summary: Patient stable, afebrile. Prescribed antibiotics.",
        "Discharged home in good condition. Follow up with PCP in 1 week.",
        "Hospital course: Uncomplicated post-op recovery. Discharged.",
        "Plan: Discharge today. Medications reviewed.",
        "Patient discharged on 10/10. Instructions given."
    ],
    'medical_specialty': [
        'Consultation', 'Consultation', 'Consultation', 'Consultation', 'Consultation',
        'Lab / Radiology', 'Lab / Radiology', 'Lab / Radiology', 'Lab / Radiology', 'Lab / Radiology',
        'Discharge Summary', 'Discharge Summary', 'Discharge Summary', 'Discharge Summary', 'Discharge Summary'
    ]
}

MODEL_PATH = "data/model.pkl"

def get_training_data(csv_path=None):
    if csv_path and os.path.exists(csv_path):
        try:
            df = pd.read_csv(csv_path)
            # Ensure required columns exist
            if 'transcription' in df.columns and 'medical_specialty' in df.columns:
                print(f"Loaded dataset from {csv_path} with {len(df)} records.")
                return df['transcription'].fillna(''), df['medical_specialty'].fillna('Unknown')
        except Exception as e:
            print(f"Error loading CSV: {e}")
            
    print("Using tiny demonstration dataset.")
    return pd.Series(TINY_DATA['transcription']), pd.Series(TINY_DATA['medical_specialty'])

def train_model(csv_path=None):
    X, y = get_training_data(csv_path)
    
    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(stop_words='english', max_features=5000)),
        ('clf', LogisticRegression(random_state=42, max_iter=1000))
    ])
    
    pipeline.fit(X, y)
    print("Model training complete.")
    return pipeline

def save_model(model, path=MODEL_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        pickle.dump(model, f)
    print(f"Model saved to {path}")

def load_model(path=MODEL_PATH):
    if os.path.exists(path):
        try:
            with open(path, 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            print(f"Error loading model: {e}")
    

    # Check for full dataset first
    if os.path.exists("data/mtsamples.csv"):
        return train_model("data/mtsamples.csv")
    
    # Check for generated demo dataset
    if os.path.exists("data/demo_medical_data.csv"):
        print("Using generated demo dataset.")
        return train_model("data/demo_medical_data.csv")
    
    # Fallback to tiny model
    return train_model()

def predict_type(model, text):
    """
    Returns prediction and probabilities.
    """
    prediction = model.predict([text])[0]
    probs = model.predict_proba([text])[0]
    classes = model.classes_
    
    # Create dictionary of class -> probability
    prob_dict = {classes[i]: probs[i] for i in range(len(classes))}
    
    return prediction, prob_dict
