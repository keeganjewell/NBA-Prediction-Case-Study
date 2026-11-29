# Data

This folder contains the NBA game datasets used in the Beyond the Scoreboard case study.

## Data Overview

The datasets contain team-level game statistics from the 2025–26 NBA regular season. Five teams were selected for this analysis, with 82 regular-season game records per team, totaling 410 observations.

## Files

| Filename | Team |
|---|---|
| `BOS_game_logs_2025-26.csv` | Boston Celtics |
| `LAL_game_logs_2025-26.csv` | Los Angeles Lakers |
| `OKC_game_logs_2025-26.csv` | Oklahoma City Thunder |
| `SAS_game_logs_2025-26.csv` | San Antonio Spurs |
| `TOR_game_logs_2025-26.csv` | Toronto Raptors |

## Data Source

The original NBA game logs were obtained from BoxScore Lab, a third-party provider of NBA game statistics derived from official NBA game records.

The datasets were reused from DS 4002 Project 2, NBA Game Outcome Prediction.

Original project repository:
https://github.com/nathannguyen13/NBA-Game-Outcome-Prediction

According to the original project documentation, the datasets are licensed under Creative Commons Attribution 4.0 (CC BY 4.0).

https://creativecommons.org/licenses/by/4.0/

The repository's MIT License applies to the software, not the underlying NBA datasets. The data is provided for educational and academic analysis.

## Data Dictionary

The following variables are relevant to the case study.

| Variable | Description |
|---|---|
| `team` | Abbreviation of the NBA team. |
| `game_date` | Date of the game. |
| `opponent` | Opposing NBA team. |
| `home` | Whether the selected team played at home. |
| `result` | Game outcome, recorded as a win or loss. |
| `points` | Total points scored by the selected team. |
| `point_diff` | Difference between the team's points and its opponent's points. |
| `rebounds` | Total rebounds recorded by the team. |
| `turnovers` | Total turnovers committed by the team. |

## Derived Variables

Students will create the following variables during data preparation.

| Variable | Description |
|---|---|
| `avg_points_last5` | Average points scored over the previous five games. |
| `avg_point_diff_last5` | Average point differential over the previous five games. |
| `avg_rebounds_last5` | Average rebounds over the previous five games. |
| `avg_turnovers_last5` | Average turnovers over the previous five games. |
| `win` | Binary game outcome: 1 for a win and 0 for a loss. |
| `split` | Indicates whether an observation belongs to the training or testing dataset. |

## Data Preparation

Students should:

1. Combine the five team datasets.
2. Check for missing values and duplicate records.
3. Organize games chronologically within each team.
4. Calculate rolling averages using only the previous five games.
5. Exclude observations without five previous games.
6. Create an approximately 80/20 chronological training and testing split using a common date cutoff.
7. Save the prepared dataset as `model_dataset.csv`.

Current-game statistics must not be included in rolling-average predictors, as this would introduce data leakage.

## Ethical Considerations and Limitations

- The datasets contain team-level statistics rather than private personal information.
- The analysis is intended for educational purposes, not sports betting.
- The five selected teams may not represent the entire NBA.
- Factors such as injuries, opponent strength, rest, and roster changes are not explicitly included.
- Games involving two selected teams may appear twice from different team perspectives.

## Reproducibility

The provided data preparation script is located in the SCRIPTS folder. Students must complete the designated TODO sections to generate the modeling dataset.

The original datasets should remain unchanged.

## Acknowledgments

The datasets and analysis framework originate from DS 4002 Project 2, completed by Nathan Nguyen, Keegan Jewell, and Brian Ryu.
