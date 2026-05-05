import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

# Load the dataset
df = pd.read_excel('fish_pond_5year_dataset.xlsx')

# Encode categorical variables
le_turbidity = LabelEncoder()
df['Turbidity'] = le_turbidity.fit_transform(df['Turbidity'])

le_quality = LabelEncoder()
df['Water_Quality'] = le_quality.fit_transform(df['Water_Quality'])

# Features and target
X = df.drop('Water_Quality', axis=1)
y = df['Water_Quality']

# Split into train and test (80-20)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Predict on test set
y_pred = model.predict(X_test)

# Evaluate
accuracy = accuracy_score(y_test, y_pred)
print(f'Model Accuracy: {accuracy:.2f}')

# Save the model (optional)
import joblib
joblib.dump(model, 'random_forest_model.pkl')
print('Model saved as random_forest_model.pkl')