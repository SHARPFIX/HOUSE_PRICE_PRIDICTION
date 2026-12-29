
# House Price Prediction

A Machine Learning project that predicts house prices using Python and Random Forest Regression.

## Project Overview

This project uses the Ames Housing dataset to estimate house prices based on property features.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Models

- Linear Regression
- Random Forest Regression
- RandomizedSearchCV for Hyperparameter Tuning

## Model Performance

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Random Forest (5 Features) | 19180.70 | 28916.33 | 0.8910 |
| Random Forest (37 Features) | 18100.43 | 29159.33 | 0.8891 |
| Random Forest (259 Encoded Features) | 17723.83 | 29033.26 | 0.8901 |
| Tuned Random Forest | 18344.19 | 33421.45 | 0.8544 |

## How to Run

1. Clone or download this repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Run the Streamlit application:

   streamlit run app.py

## Project Files

- `app.py` - Streamlit web application
- `house_price_model.pkl` - Trained machine learning model
- `model_features.pkl` - Model feature names
- `House_Price_Prediction.ipynb` - Data analysis and model training
- `requirements.txt` - Project dependencies

## Note

The model is trained on the Ames Housing dataset from Iowa, USA. Predictions are estimates and are not guaranteed market values.
