import cv2
import numpy as np
from keras.models import load_model

# Load your pre-trained model
model = load_model('path_to_your_model.h5')

def detect_disease(image_file):
    image = cv2.imread(image_file)
    image = cv2.resize(image, (224, 224))  # Preprocess as needed
    image = np.expand_dims(image, axis=0) / 255.0  # Normalize

    prediction = model.predict(image)
    # Assuming you have a mapping of class indices to disease names
    disease_index = np.argmax(prediction)
    return {"disease": disease_names[disease_index]}