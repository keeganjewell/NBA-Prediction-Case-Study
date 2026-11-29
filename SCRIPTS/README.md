# Scripts

This folder contains the Python starter scripts for the Beyond the Scoreboard case study. The scripts guide students through data preparation, exploratory data analysis, model development, and evaluation.

## Required Software and Packages

- Python 3
- pandas
- matplotlib
- scikit-learn

Install the required packages using:

```bash
python -m pip install pandas matplotlib scikit-learn
```

## Script Descriptions

| Script | Description |
|---|---|
| `01_data_preparation.py` | Loads and combines the five NBA team datasets and guides students through data cleaning, feature engineering, and chronological splitting. |
| `02_exploratory_analysis.py` | Guides students through exploring the prepared dataset and creating visualizations. |
| `03_model_evaluation.py` | Guides students through logistic regression, baseline comparisons, and model evaluation. |

## Instructions

1. Download or clone the entire case study repository.
2. Install the required Python packages.
3. Open the scripts using a Python-compatible editor.
4. Complete the sections marked TODO.
5. Run the scripts in numerical order.

From the root directory of the repository, run:

```bash
python SCRIPTS/01_data_preparation.py
python SCRIPTS/02_exploratory_analysis.py
python SCRIPTS/03_model_evaluation.py
```

Complete each script before proceeding to the next.

## Expected Outputs

- A prepared modeling dataset saved as `DATA/model_dataset.csv`.
- Exploratory data visualizations.
- Logistic regression and baseline accuracy results.
- A confusion matrix.
- A model performance comparison.

Figures and evaluation results should be saved in the OUTPUT folder, which is automatically created when running the analysis scripts.

## Important Notes

The provided scripts are intentionally incomplete. Students are expected to complete the TODO sections independently and explain their methodological decisions in their analytical report.

Rolling averages must be calculated separately for each team using only the previous five games. Current-game statistics must not be included in the predictive features.

Training data must precede testing data chronologically. Records from the same game must remain in the same split.

## Acknowledgments

The starter scripts are adapted from the original DS 4002 Project 2, NBA Game Outcome Prediction, developed by Nathan Nguyen, Keegan Jewell, and Brian Ryu.
