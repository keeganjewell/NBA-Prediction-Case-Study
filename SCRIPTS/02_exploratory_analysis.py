"""
Beyond the Scoreboard - NBA Prediction Case Study
Step 2: Exploratory Data Analysis

Adapted from DS 4002 Project 2 by
Nathan Nguyen, Keegan Jewell, and Brian Ryu.

Complete the data preparation script before beginning.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "DATA"
OUTPUT = ROOT / "OUTPUT"

OUTPUT.mkdir(exist_ok=True)

# Step 1: Load the prepared dataset
df = pd.read_csv(DATA / "model_dataset.csv")

# Step 2: Explore the dataset
print("Dataset shape:", df.shape)
print(df.head())
print(df.describe())

print("Win/loss distribution:")
print(df["win"].value_counts())

# Step 3: Examine points scored
#
# TODO: Create a histogram showing the distribution
# of points scored per game.
#
# Hint: Use plt.hist() and df["points"].
#
# Include a title and labeled axes.
# Save the figure to the OUTPUT folder.

# Step 4: Compare recent performance
#
# TODO: Create a boxplot comparing the previous
# five-game average point differential before
# wins and losses.
#
# Use the following columns:
# avg_point_diff_last5
# win
#
# Hint: Use pandas boxplot() with the "by" argument.
#
# Include a title and labeled axes.
# Save the figure to the OUTPUT folder.

# Step 5: Interpret your findings
#
# Consider the following questions:
#
# 1. How are points scored distributed?
# 2. Does recent point differential appear to
#    differ between wins and losses?
# 3. Does recent performance appear to be a
#    useful predictor of future game outcomes?
# 4. What limitations can you identify?

print("Complete the visualizations and interpret your findings.")
