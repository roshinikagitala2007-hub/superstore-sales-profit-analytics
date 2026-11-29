import pandas as pd
import joblib
import os
df=pd.read_csv("dataset/Sample - Superstore_cleaned.csv")
x=df[["Discount"]]
y=df["Profit"]
print(x.head())
print(y.head())
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)
print("Model Training Completed")
print("Intercept:", model.intercept_)
print("Coefficient:", model.coef_[0])
y_pred = model.predict(X_test)
print("Actual Profit:")
print(y_test.head())
print("Predicted Profit:")
print(y_pred[:5])
comparison = pd.DataFrame({
    "Actual Profit": y_test,
    "Predicted Profit": y_pred
})
print(comparison.head())
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("Mean Absolute Error:", mae)
print("Mean Squared Error:", mse)
print("R2 Score:", r2)
import matplotlib.pyplot as plt
plt.scatter(X_test["Discount"], y_test, label="Actual Profit")
plt.scatter(X_test["Discount"], y_pred, label="Predicted Profit")
plt.title("Actual vs Predicted Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.legend()
plt.savefig("analysis/regression_result.png")
plt.show()
# Save trained model
os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/regression_model.pkl")

# Save evaluation metrics
metrics = {
    "MAE": mae,
    "MSE": mse,
    "R2 Score": r2
}

joblib.dump(metrics, "models/regression_metrics.pkl")

print("Model and metrics saved successfully!")
