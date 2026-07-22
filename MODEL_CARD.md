# MODEL CARD

## Model Name

Random Forest Classifier

## Purpose

To recommend suitable crops using soil nutrient and weather information.

## Input Features

- Nitrogen
- Phosphorus
- Potassium
- Temperature
- Humidity
- pH
- Rainfall

## Output

Recommended Crop

## Algorithms Compared

- Dummy Classifier
- Logistic Regression
- Decision Tree
- Random Forest

## Best Model

Random Forest (after hyperparameter tuning)

## Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

## Limitations

- Performance depends on the quality of input data.
- The dataset does not include pest, disease, or economic factors.
- The model should assist human decision-making, not replace agricultural experts.

## Future Improvements

- Include real-time weather information.
- Add fertilizer recommendations.
- Add irrigation recommendations.
- Deploy using cloud services.