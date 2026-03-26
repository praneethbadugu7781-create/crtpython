import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
data = pd.read_csv("study_time_vs_marks_dataset.csv")
X = data[["study_hours", "sleep_hours"]]
y = data["exam_score"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
score = model.score(X_test, y_test)
print("\n===== Linear Regression Results =====")
print(f"Model Score (R^2): {score:.4f}")
print("\nTest Set Predictions (first 5):")
for i, (features, pred, actual) in enumerate(zip(X_test.values[:5], predictions[:5], y_test.values[:5]), 1):
	print(f"  Sample {i}: Study Hours = {features[0]}, Sleep Hours = {features[1]} | Predicted Score = {pred:.2f} | Actual Score = {actual}")

# Use a DataFrame with the same feature names to avoid the warning
import numpy as np
input_df = pd.DataFrame(np.array([[9, 7]]), columns=["study_hours", "sleep_hours"])
predicted_score = model.predict(input_df)[0]
print("\nPrediction for Study Hours = 9, Sleep Hours = 7:")
print(f"  Predicted Exam Score: {predicted_score:.2f}")
print("======================================\n")