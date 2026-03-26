from flask import Flask, request, render_template_string
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Load and train model (in-memory, for demo)
data = pd.read_csv("study_time_vs_marks_dataset.csv")
X = data[["study_hours", "sleep_hours"]]
y = data["exam_score"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = LinearRegression()
model.fit(X_train, y_train)

app = Flask(__name__)

HTML = '''
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Exam Score Predictor</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
<div class="container mt-5">
  <div class="row justify-content-center">
    <div class="col-md-6">
      <div class="card shadow">
        <div class="card-body">
          <h2 class="card-title mb-4 text-center">Predict Exam Score</h2>
          <form method="post">
            <div class="mb-3">
              <label for="study_hours" class="form-label">Study Hours</label>
              <input type="number" step="0.01" class="form-control" id="study_hours" name="study_hours" required>
            </div>
            <div class="mb-3">
              <label for="sleep_hours" class="form-label">Sleep Hours</label>
              <input type="number" step="0.01" class="form-control" id="sleep_hours" name="sleep_hours" required>
            </div>
            <button type="submit" class="btn btn-primary w-100">Predict</button>
          </form>
          {% if prediction is not none %}
            <div class="alert alert-success mt-4 text-center">
              <h4 class="alert-heading">Predicted Exam Score</h4>
              <p class="mb-0 display-6">{{ prediction }}</p>
            </div>
          {% endif %}
        </div>
      </div>
    </div>
  </div>
</div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def predict():
    prediction = None
    if request.method == 'POST':
        study_hours = float(request.form['study_hours'])
        sleep_hours = float(request.form['sleep_hours'])
        input_df = pd.DataFrame(np.array([[study_hours, sleep_hours]]), columns=["study_hours", "sleep_hours"])
        prediction = round(model.predict(input_df)[0], 2)
    return render_template_string(HTML, prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
