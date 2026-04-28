# =====================================================
# HOUSE PRICE PREDICTION USING LINEAR REGRESSION
# =====================================================

# -------------------------------
# 1. Import Libraries
# -------------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import StandardScaler

# -------------------------------
# 2. Load Dataset
# -------------------------------
df = pd.read_csv("train.csv")

print("Dataset Loaded Successfully\n")
print(df.head())

# -------------------------------
# 3. Data Preprocessing
# -------------------------------

# Select important features
features = [
    'SalePrice',
    'GrLivArea',
    'BedroomAbvGr',
    'FullBath',
    'LotArea',
    'OverallQual',
    'YearBuilt',
    'GarageCars'
]

df = df[features]

# Handle missing values
df = df.dropna()

print("\nAfter Cleaning:")
print(df.info())

# -------------------------------
# 4. Feature & Target Split
# -------------------------------
X = df.drop('SalePrice', axis=1)
y = df['SalePrice']

# -------------------------------
# 5. Feature Scaling
# -------------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# -------------------------------
# 6. Train-Test Split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# -------------------------------
# 7. Train Model
# -------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# -------------------------------
# 8. Predictions
# -------------------------------
y_pred = model.predict(X_test)

# -------------------------------
# 9. Model Evaluation
# -------------------------------
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Performance:")
print("Mean Absolute Error:", mae)
print("R2 Score:", r2)

# -------------------------------
# 10. Visualization
# -------------------------------

# Scatter Plot (Actual vs Predicted)
plt.figure()
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs Predicted House Prices")
plt.show()

# Heatmap (Correlation)
plt.figure()
sns.heatmap(df.corr(), annot=True)
plt.title("Feature Correlation Heatmap")
plt.show()

# -------------------------------
# 11. Feature Importance
# -------------------------------
coefficients = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': model.coef_
})

print("\nFeature Importance:")
print(coefficients.sort_values(by='Coefficient', ascending=False))

# -------------------------------
# 12. Predict New Data
# -------------------------------
# Example input: [GrLivArea, Bedroom, Bath, LotArea, Quality, YearBuilt, GarageCars]
new_house = np.array([[2000, 3, 2, 5000, 7, 2005, 2]])

# Scale input
new_house_scaled = scaler.transform(new_house)

# Predict
predicted_price = model.predict(new_house_scaled)

print("\nPredicted Price for New House:", predicted_price[0])