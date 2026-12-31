# Premier League Match Analysis Application


## Project Overview

This project is a Python-based application developed to retrieve, analyse and visualise Premier League football match data. It allows users to enter their own inputs and explore match statistics, team performance, tactical information and referee-related data.

## Project Objectives

- Retrieve match information using user-defined conditions.
- Analyse team performance and match statistics using Pandas.
- Examine tactical formations and referee-related information.
- Generate graphical visualisations using Matplotlib.
- Provide reusable Python functions through a separate module.

## Dataset Description

The project uses the Premier League matches dataset containing 741 records and 25 columns. It includes information about match dates, teams, results, goals, possession, attendance, formations, referees and other performance indicators.

## Project Files

| File | Description |
|---|---|
| `COM731_Main.ipynb` | Main Jupyter Notebook responsible for data loading, user interaction and displaying results. |
| `functions.py` | Self-created Python module containing reusable data retrieval, analysis and visualisation functions. |
| `Premier_League_matches.csv` | Dataset containing Premier League match information. |
| `requirements.txt` | Lists the external Python libraries required by the application. |

## Technologies and Libraries

- Python 3.10 or above
- Jupyter Notebook
- Pandas
- Matplotlib
- CSV module
- Visual Studio Code

## Application Tasks

**Task A: Data Loading**

Loads the CSV dataset separately using Python's built-in CSV module and Pandas.

**Task B: CSV Data Retrieval**

Retrieves home team match information, daily performance statistics, tactical information and customised records based on user inputs.

**Task C: Data Analysis**

Performs statistical analysis, including high-scoring team identification, match tempo analysis, referee influence analysis and customised analysis.

**Task D: Data Visualisation**

Generates bar charts, line charts, scatter plots and pie charts to present football performance information.

## Installation and Execution

1. Install Python 3.10 or above.
2. Install the required libraries:

```bash
pip install pandas matplotlib
```

3. Download or clone this repository.
4. Keep the notebook, Python module and CSV dataset in the same folder.
5. Open `COM731_Main.ipynb` using Jupyter Notebook or Visual Studio Code.
6. Run the notebook cells in sequence.
7. Enter the requested inputs when prompted to retrieve results, perform analysis and generate visualisations.

## User Interaction

Users can provide different inputs, such as team names, match days, seasons, venues, formations and numerical thresholds. The application processes these inputs and displays the corresponding results.

Anyone can use the application with sample inputs to explore how the different operations work and how the outputs are displayed.

## Project Management and Version Control

GitHub is used to maintain the project files and record development activities. Meaningful commits document code improvements, implementation changes, testing and refinement throughout the development process.

## Author

COM731 Programming for Problem Solving

