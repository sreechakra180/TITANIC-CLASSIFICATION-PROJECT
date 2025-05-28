import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("titanic.csv")
data = df[["Survived", "Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]]

# Handle missing values
imputer = SimpleImputer(strategy="most_frequent")
data[["Age", "Embarked"]] = imputer.fit_transform(data[["Age", "Embarked"]])

# Encode categorical data
le_sex = LabelEncoder()
le_embarked = LabelEncoder()
data["Sex"] = le_sex.fit_transform(data["Sex"])
data["Embarked"] = le_embarked.fit_transform(data["Embarked"])

# Prepare features and target
X = data.drop("Survived", axis=1)
y = data["Survived"]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model training
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# Predictions and evaluation
predictions = clf.predict(X_test)
print(classification_report(y_test, predictions))
