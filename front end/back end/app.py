from flask import Flask, request, jsonify
from model.disease_detector import detect_disease
from model.yield_predictor import predict_yield
from blockchain.blockchain import Blockchain

app = Flask(__name__)
blockchain = Blockchain()

@app.route('/detect', methods=['POST'])
def detect():
    image_file = request.files['image']
    result = detect_disease(image_file)
    return jsonify(result)

@app.route('/predict', methods=['POST'])
def predict():
    farm_data = request.json
    result = predict_yield(farm_data)
    return jsonify(result)

@app.route('/store_record', methods=['POST'])
def store_record():
    record = request.json
    blockchain.add_record(record)
    return jsonify({"message": "Record added to blockchain."})

if __name__ == '__main__':
    app.run(debug=True)