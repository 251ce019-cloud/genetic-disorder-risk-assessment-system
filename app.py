from flask import Flask, jsonify, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("genetic_disorder_model.pkl")
preprocessor = joblib.load("genetic_disorder_preprocessor.pkl")

@app.route("/")
def home():
    return "Genetic Disorder Risk Assessment System is Running!"

@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "message": "Model files loaded successfully"
    })

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        input_data = pd.DataFrame([{
            "Genes in mother's side": data["genes_mother"],
            "Inherited from father": data["inherited_father"],
            "Maternal gene": data["maternal_gene"],
            "Paternal gene": data["paternal_gene"],
            "Follow-up": data["follow_up"],
            "History of anomalies in previous pregnancies": data["previous_pregnancy"],
            "Blood test result": data["blood_test"],
            "Symptom 1": data["symptom_1"],
            "Symptom 2": data["symptom_2"],
            "Symptom 3": data["symptom_3"],
            "Symptom 4": data["symptom_4"],
            "Symptom 5": data["symptom_5"]
        }])

        encoded_data = preprocessor.transform(input_data)
        prediction = model.predict(encoded_data)[0]

        return jsonify({
            "status": "success",
            "prediction": str(prediction)
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400

if __name__ == "__main__":
    app.run(debug=True)