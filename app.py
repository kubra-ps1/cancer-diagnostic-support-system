from flask import  Flask,request,render_template
import joblib
import numpy as np

app=Flask(__name__)

model=joblib.load("breast_cancer_model.joblib")
scaler = joblib.load('scaler.joblib')

@app.route('/')
def home():
    return  render_template("index.html")

@app.route('/predict',methods=['POST'])
def predict():
    input_features=list(map(int,request.form.values()))
    features_array=np.array(input_features).reshape(1,-1)
    scaled_features=scaler.transform(features_array)

    prediction_code=model.predict(scaled_features)
    probabilities=model.predict_proba(scaled_features)

    if prediction_code[0]==1:
        prediction_text='sonuç: Kötü Huylu (Malignant)'
        probability=probabilities[0][1]
    else:
        prediction_text = 'Sonuç: İyi Huylu (Benign)'
        probability = probabilities[0][0]

    probability_text=f"olasılık: %{probability*100:.2f}"
    return render_template("index.html",prediction_text=prediction_text,probability_text=probability_text)

if __name__=="__main__":
    app.run(debug=True)