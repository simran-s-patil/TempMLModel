# TempMLModel

This repository contains a machine learning project for training a Random Forest model on a fish pond water quality dataset.

## Dataset

The dataset (`fish_pond_5year_dataset.xlsx`) contains 1,825 rows of data collected over 5 years from a fish pond. It includes the following features:

- **pH**: pH level of the water (numeric).
- **Temperature_C**: Water temperature in Celsius (numeric).
- **DO_mg_L**: Dissolved Oxygen in mg/L (numeric).
- **Turbidity**: Turbidity level (categorical: Low, Medium, High).
- **Water_Quality**: Target variable indicating water quality (categorical: Poor, Moderate, etc.).

The goal is to predict water quality based on the other features.

## Prerequisites

- Python 3.7 or higher
- Virtual environment (recommended)

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/simran-s-patil/TempMLModel.git
   cd TempMLModel
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. Install the required packages:
   ```
   pip install pandas scikit-learn openpyxl joblib
   ```

## Usage

1. Ensure the dataset file `fish_pond_5year_dataset.xlsx` is in the same directory.

2. Run the training script:
   ```
   python train_model.py
   ```

   This will:
   - Load and preprocess the dataset.
   - Split the data into 80% training and 20% testing.
   - Train a Random Forest Classifier.
   - Evaluate the model and print the accuracy.
   - Save the trained model as `random_forest_model.pkl`.

## Output

- Model accuracy on the test set.
- Saved model file for future predictions.

## Notes

- The model achieved 100% accuracy on the test set in the initial run, which may indicate overfitting or a highly separable dataset.
- For production use, consider hyperparameter tuning, cross-validation, or additional evaluation metrics.

## License

This project is for educational purposes.