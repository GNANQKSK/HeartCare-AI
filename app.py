from flask import Flask, request, render_template
import pickle
import numpy as np

# Create Flask app
app = Flask(__name__)

# Load trained machine learning model
model = pickle.load(open('model.pkl', 'rb'))


# Home page
@app.route('/')
def home():
    return render_template('index.html')


# Prediction route
@app.route('/predict', methods=['POST'])
def predict():

    # Validate user input
    try:
        values = [float(x) for x in request.form.values()]
    except:
        return """
        <h2>Please enter valid numeric values</h2>
        <a href='/'>Go Back</a>
        """

    # Convert input to numpy array
    final = np.array([values])

    # Predict using model
    prediction = model.predict(final)[0]

    # Prediction confidence
    proba = model.predict_proba(final)[0][1] * 100

    # Extract individual values
    age, sex, cp, bp, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal = values

    # Store reasons and suggestions
    reasons = []

    food_suggestions = []
    exercise_suggestions = []
    lifestyle_suggestions = []

    # -----------------------------
    # High Blood Pressure
    # -----------------------------
    if bp > 140:

        reasons.append("high blood pressure")

        food_suggestions.append(
            "Reduce salt intake and avoid processed foods"
        )

        food_suggestions.append(
            "Eat potassium-rich foods like bananas, spinach, and oranges"
        )

        exercise_suggestions.append(
            "30 minutes of walking or light cardio daily"
        )

        lifestyle_suggestions.append(
            "Monitor blood pressure regularly and reduce stress"
        )

    # -----------------------------
    # High Cholesterol
    # -----------------------------
    if chol > 240:

        reasons.append("high cholesterol")

        food_suggestions.append(
            "Avoid oily food, fried items, and fast food"
        )

        food_suggestions.append(
            "Eat oats, vegetables, fruits, almonds, and fish"
        )

        exercise_suggestions.append(
            "Perform moderate cardio exercises like cycling or jogging"
        )

        lifestyle_suggestions.append(
            "Maintain healthy body weight"
        )

    # -----------------------------
    # Low Heart Rate
    # -----------------------------
    if thalach < 120:

        reasons.append("low heart rate")

        food_suggestions.append(
            "Maintain balanced nutrition and proper hydration"
        )

        exercise_suggestions.append(
            "Practice light cardiovascular exercises after medical advice"
        )

        lifestyle_suggestions.append(
            "Avoid physical overexertion and monitor heart activity"
        )

    # -----------------------------
    # Exercise-induced Angina
    # -----------------------------
    if exang == 1:

        reasons.append("exercise-induced angina")

        food_suggestions.append(
            "Consume low-fat and heart-friendly foods"
        )

        exercise_suggestions.append(
            "Perform yoga and breathing exercises"
        )

        lifestyle_suggestions.append(
            "Avoid sudden heavy workouts"
        )

    # -----------------------------
    # Abnormal ECG Response
    # -----------------------------
    if oldpeak > 2:

        reasons.append("abnormal ECG response")

        food_suggestions.append(
            "Increase intake of fiber-rich foods"
        )

        exercise_suggestions.append(
            "Perform stress reduction exercises and meditation"
        )

        lifestyle_suggestions.append(
            "Take proper sleep and reduce anxiety"
        )

    # -----------------------------
    # Blocked Blood Vessels
    # -----------------------------
    if ca > 1:

        reasons.append("blocked blood vessels")

        food_suggestions.append(
            "Avoid red meat and saturated fats"
        )

        exercise_suggestions.append(
            "Practice doctor-approved physical activities"
        )

        lifestyle_suggestions.append(
            "Regular medical checkups are recommended"
        )

    # -----------------------------
    # Final Prediction Result
    # -----------------------------
    if prediction == 1:

        result = "High Risk of Heart Disease"
        color = "red"

    else:

        result = "Low Risk"
        color = "green"

        # Healthy maintenance suggestions
        food_suggestions.extend([
            "Maintain a balanced diet with fruits and vegetables",
            "Drink enough water daily",
            "Avoid excessive sugar and junk food"
        ])

        exercise_suggestions.extend([
            "Do regular walking or jogging",
            "Practice yoga or stretching exercises"
        ])

        lifestyle_suggestions.extend([
            "Maintain proper sleep schedule",
            "Avoid smoking and alcohol",
            "Continue regular health checkups"
        ])

    # -----------------------------
    # Generate Explanation
    # -----------------------------
    if len(reasons) == 0:

        reason_text = "No significant risk factors detected"

    elif len(reasons) == 1:

        reason_text = f"Due to {reasons[0]}"

    else:

        reason_text = "Due to " + ", ".join(reasons)

    # Remove duplicate suggestions
    food_suggestions = list(set(food_suggestions))
    exercise_suggestions = list(set(exercise_suggestions))
    lifestyle_suggestions = list(set(lifestyle_suggestions))

    # -----------------------------
    # Render Result Page
    # -----------------------------
    return render_template(
        'result.html',

        result=result,
        color=color,
        proba=f"{proba:.2f}",
        reason_text=reason_text,

        food_suggestions=food_suggestions,
        exercise_suggestions=exercise_suggestions,
        lifestyle_suggestions=lifestyle_suggestions
    )


# Run Flask app
if __name__ == "__main__":
    app.run(debug=True)