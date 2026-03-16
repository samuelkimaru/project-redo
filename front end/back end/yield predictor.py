import joblib

# Load your trained ML model
model = joblib.load('path_to_your_yield_model.pkl')

def predict_yield(farm_data):
    prediction = model.predict([farm_data])
    return {"predicted_yield": prediction[0]}