
import joblib
import re

model = joblib.load('model/resume_model.pkl')
vectorizer = joblib.load('model/vectorizer.pkl')

def predict_resume(text):
    clean_text = re.sub(r'[^a-zA-Z ]', '', text)
    X = vectorizer.transform([clean_text])
    prediction = model.predict(X)
    return prediction[0]
