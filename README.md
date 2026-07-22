# Crop Intervention Planning Using Machine Learning

## Project Overview

This project develops a machine learning model to support agricultural decision-making using soil nutrient and weather data. Due to the unavailability of a public dataset containing intervention labels, the Crop Recommendation dataset was used as a decision-support dataset. The model recommends suitable crops based on environmental conditions, helping farmers make informed agricultural planning decisions.

## Objectives

- Analyze soil and weather data.
- Perform exploratory data analysis (EDA).
- Preprocess and prepare data for machine learning.
- Train and compare multiple machine learning models.
- Select the best-performing model using hyperparameter tuning.
- Evaluate the final model on unseen test data.

## Dataset

Dataset: Crop Recommendation Dataset

Features:
- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

Target:
- Crop Label

## Machine Learning Models

- Dummy Classifier (Baseline)
- Logistic Regression
- Decision Tree
- Random Forest

## Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

## Best Model

Random Forest after Hyperparameter Tuning

## Technologies Used

- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## Project Structure

Crop_Intervention_Project/
│
├── Crop_Intervention_Planning.ipynb
├── README.md
├── DATA_CARD.md
├── MODEL_CARD.md
├── requirements.txt
├── app.py
└── Crop_recommendation.csv

## Conclusion

The Random Forest model achieved the best performance and can assist farmers by recommending suitable crops using soil and weather information. The model should be used as a decision-support tool and not as the only basis for agricultural decisions.