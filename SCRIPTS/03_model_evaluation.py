"""
Beyond the Scoreboard - NBA Prediction Case Study
Step 3: Model Development and Evaluation

Adapted from DS 4002 Project 2 by
Nathan Nguyen, Keegan Jewell, and Brian Ryu.

Complete the data preparation and exploratory
analysis scripts before beginning.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.metrics import ConfusionMatrixDisplay

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "DATA"
OUTPUT = ROOT / "OUTPUT"

OUTPUT.mkdir(exist_ok=True)

# Step 1: Load the prepared dataset
df = pd.read_csv(DATA / "model_dataset.csv")

# Step 2: Define predictors and target
features = [
    "avg_points_last5",
    "avg_point_diff_last5",
    "avg_rebounds_last5",
    "avg_turnovers_last5",
    "home"
]

target = "win"

# Step 3: Separate training and testing data
train = df[df["split"] == "train"].copy()
test = df[df["split"] == "test"].copy()

X_train = train[features]
y_train = train[target]

X_test = test[features]
y_test = test[target]

print("Training observations:", len(train))
print("Testing observations:", len(test))

# Step 4: Train a logistic regression model
#
# TODO: Initialize a LogisticRegression model.
# TODO: Fit the model using X_train and y_train.
# TODO: Generate predictions using X_test.
#
# Hint: Use model.fit() and model.predict().
# Consider setting max_iter=1000.

# Step 5: Establish baseline predictions
#
# TODO: Create a home-team baseline.
# Predict a win when the selected team is at home
# and a loss when it is away.
#
# TODO: Create a majority-class baseline.
# Identify the most common outcome in y_train
# and predict that outcome for every test row.

# Step 6: Evaluate model performance
#
# TODO: Calculate test accuracy for the logistic
# regression model and both baselines.
#
# Hint: Use accuracy_score().

# Step 7: Create a confusion matrix
#
# TODO: Generate and display a confusion matrix
# for the logistic regression predictions.
#
# Hint: Use ConfusionMatrixDisplay.
# Save the figure to the OUTPUT folder.

# Step 8: Compare results
#
# TODO: Create a table or bar chart comparing
# the accuracy of all three approaches.
#
# Save your comparison to the OUTPUT folder.

# Step 9: Interpret your findings
#
# Consider the following questions:
#
# 1. Did logistic regression outperform the baselines?
# 2. Is accuracy alone sufficient to evaluate the model?
# 3. What information does the confusion matrix reveal?
# 4. What factors might improve future predictions?
# 5. Can recent performance reliably predict wins?

print("Complete the TODO sections and interpret your results.")
