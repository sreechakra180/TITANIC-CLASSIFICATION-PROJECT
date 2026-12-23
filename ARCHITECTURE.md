# Architecture: TitanicPredictor

## Overview

A single script loads the passenger table, cleans it, trains a random forest and prints a classification report on a 20% held-out split.

## Diagram

```mermaid
flowchart LR
  n0["titanic.csv<br/><small>Passenger records</small>"]
  n1["Select + impute<br/><small>7 features, most-frequent fill</small>"]
  n2["Encode<br/><small>Sex and Embarked to integers</small>"]
  n3["Random forest<br/><small>100 trees, seed 42</small>"]
  n4["Report<br/><small>Precision, recall, F1</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Pipeline | `titanic model.py` | Load, impute, encode, split, train, evaluate |
| Dataset | `titanic.csv` | Passenger records with the Survived label |

## Data flow

1. Read titanic.csv and keep eight columns
2. Fill missing Age and Embarked values with the most frequent value
3. Encode the two text columns as integers
4. Split 80/20 with random_state=42 and fit 100 trees
5. Print the classification report for the held-out rows

## Key design decisions

- Random forest: works on mixed-scale features without normalisation
- Fixed seed: the printed metrics are reproducible
- One script rather than a package: the pipeline is short enough to read top to bottom

## Limitations and current status

**Status:** Completed - runs end to end on the bundled dataset

- Single split with default hyperparameters: no cross-validation or grid search in the code
- The imputer is fitted before the split, so a little information leaks from the test rows
- The model reaches 97.9 % on known passengers but 81.6 % on new ones. The simple rule "all women survive" reaches 78.2 %
- All 177 missing ages are filled with the same value, 24
