"""
Beyond the Scoreboard - NBA Prediction Case Study
Step 1: Data Preparation

Adapted from DS 4002 Project 2 by
Nathan Nguyen, Keegan Jewell, and Brian Ryu.

Complete the TODO sections before running the script.
"""

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "DATA"

TEAMS = ["BOS", "TOR", "LAL", "SAS", "OKC"]
WINDOW = 5

# Step 1: Load and combine the datasets
frames = []

for team in TEAMS:
    path = DATA / f"{team}_game_logs_2025-26.csv"
    frames.append(pd.read_csv(path))

df = pd.concat(frames, ignore_index=True)

print("Dataset shape:", df.shape)
print(df.head())

# Step 2: Inspect and clean the data
df["game_date"] = pd.to_datetime(df["game_date"])

print("Missing values:")
print(df.isna().sum())

print("Duplicate team/date rows:")
print(df.duplicated(["team", "game_date"]).sum())

# TODO: Handle missing values and duplicates.

# Step 3: Organize observations by team and date
df = df.sort_values(
    ["team", "game_date"]
).reset_index(drop=True)

# Create binary outcome and home-court variables
df["win"] = (df["result"] == "W").astype(int)

df["home"] = (
    df["home"].astype(str).str.lower()
    .map({"true": 1, "false": 0})
)

# Step 4: Feature engineering
stats = [
    "points",
    "point_diff",
    "rebounds",
    "turnovers"
]

# TODO: Calculate five-game rolling averages
# separately for each team.
#
# Hint: Use groupby(), shift(1), and rolling().
# Exclude the current game to prevent data leakage.
#
# Name the new columns:
# avg_points_last5
# avg_point_diff_last5
# avg_rebounds_last5
# avg_turnovers_last5

# Step 5: Prepare the modeling dataset
#
# TODO: Remove observations without five prior games.
# TODO: Create a chronological 80/20 train/test split.
# Use a single date cutoff across all five teams.
# Label observations "train" or "test" in a
# column named "split".

# Step 6: Export your prepared dataset
#
# Uncomment after completing the previous steps:
# df.to_csv(DATA / "model_dataset.csv", index=False)

print("Complete the TODO sections before proceeding.")
