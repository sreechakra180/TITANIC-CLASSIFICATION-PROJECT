# TitanicPredictor

Predicts who survived the Titanic from seven passenger attributes, using a random forest.

<!-- demo:start -->
[![Watch the demo of TitanicPredictor](https://sreechakra180.github.io/project-videos/titanic-classification-project/thumb.jpg)](https://sreechakra180.github.io/project-videos/titanic-classification-project/)

**[Watch the video](https://sreechakra180.github.io/project-videos/titanic-classification-project/)** (3:23, AI voice) · [Google Drive](https://drive.google.com/file/d/1FzwCbR-9IwN2zDv9u6HFwp6ZU0w2Xijv/view) · **[MP4 file](https://sreechakra180.github.io/project-videos/titanic-classification-project/video.mp4)** · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - runs end to end on the bundled dataset
<!-- demo:end -->

## The problem

A compact, reproducible example of the full tabular workflow: missing values, categorical encoding, a held-out split and per-class metrics.

## What it does

- Most-frequent imputation for Age and Embarked
- Label encoding for Sex and Embarked
- 80/20 split with a fixed random seed
- Per-class precision, recall and F1 report

## How it works

```mermaid
flowchart LR
    n00["titanic.csv<br/>Passenger records"]
    n10["Select + impute<br/>7 features, most-frequent fill"]
    n20["Encode<br/>Sex and Embarked to integers"]
    n30["Random forest<br/>100 trees, seed 42"]
    n40["Report<br/>Precision, recall, F1"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
    n30 --> n40
```

| Part | Where | What it does |
|---|---|---|
| Pipeline | `titanic model.py` | Load, impute, encode, split, train, evaluate |
| Dataset | `titanic.csv` | Passenger records with the Survived label |

## Design decisions

- Random forest: works on mixed-scale features without normalisation
- Fixed seed: the printed metrics are reproducible
- One script rather than a package: the pipeline is short enough to read top to bottom

## Run it

```
pip install pandas scikit-learn
python "titanic model.py"
```

## Built with

Python, pandas, scikit-learn, RandomForest

## Known limits

- Single split with default hyperparameters: no cross-validation or grid search in the code
- The imputer is fitted before the split, so a little information leaks from the test rows
