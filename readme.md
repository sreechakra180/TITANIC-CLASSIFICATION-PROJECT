# Titanic Classification Project

**Author:** O.Sree chakra reddy  
**Roll Number:** 23f3003224  
**Institution:** IIT Madras

## Overview
This project uses the Titanic dataset to build a machine learning model that predicts passenger survival. A Random Forest Classifier is used with preprocessing steps including missing value imputation and categorical encoding.

## Dataset
Columns used:
- Pclass
- Sex
- Age
- SibSp
- Parch
- Fare
- Embarked

## Model
- Algorithm: Random Forest Classifier
- Train/Test Split: 80/20
- Evaluation Metric: Classification Report

## Results
          precision    recall  f1-score   support

       0       0.83      0.87      0.85       105
       1       0.80      0.74      0.77        74

accuracy                           0.82       179

macro avg 0.81 0.80 0.81 179
weighted avg 0.81 0.82 0.81 179

![alt text](image.png)

## Files
- `titanic.csv`: The dataset used
- `titanic_model.py`: Python script for preprocessing, training and evaluation
- `README.md`: This file