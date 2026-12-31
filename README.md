# Premier League Match Analysis Application

\<p align="center">
&#x20; \<strong>COM731 | Programming for Problem Solving\</strong>\<br>
&#x20; Python-Based Football Data Retrieval, Analysis and Visualisation
\</p>

---

## Project Navigation

Use the links below to navigate directly to different sections.

- [Project Overview](#project-overview)
- [Project Objectives](#project-objectives)
- [Dataset Information](#dataset-information)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Application Tasks](#application-tasks)
- [Installation Guide](#installation-guide)
- [How to Use the Application](#how-to-use-the-application)
- [Visualisation Examples](#visualisation-examples)
- [Development and Version Control](#development-and-version-control)

---

## Project Overview

This project is a Python-based application developed to retrieve, analyse and visualise Premier League football match data.

Users can enter their own inputs to explore match information, team performance, tactical formations, referee-related statistics and graphical results.

The application uses a main Jupyter Notebook for user interaction and a separate Python module containing reusable functions.

## Project Objectives

- Retrieve match information using user-defined conditions.
- Analyse football performance statistics using Pandas.
- Examine tactical formations and referee-related information.
- Generate graphical visualisations using Matplotlib.
- Develop reusable and organised Python functions.

## Dataset Information

The application uses the Premier League matches dataset containing:

| Dataset characteristic |                                                       Details |
| ---------------------- | ------------------------------------------------------------: |
| Total records          |                                                           741 |
| Total columns          |                                                            25 |
| Data format            |                                                           CSV |
| Main information       | Teams, goals, possession, attendance, formations and referees |

\<details>
\<summary>\<strong>View the main dataset attributes\</strong>\</summary>

- Match information: date, time, round, day and venue.
- Team information: home team and opponent team.
- Match performance: goals scored, goals conceded and expected goals.
- Statistics: possession percentage, total shots and shots on target.
- Tactical information: formation, opponent formation and captain.
- Match context: attendance and referee.

\</details>

## Project Structure

```text
COM731_Project/
│
├── COM731_Main.ipynb
├── functions.py
├── Premier_League_matches.csv
├── requirements.txt
├── README.md
└── .gitignore
```

| File                         | Purpose                                |
| ---------------------------- | -------------------------------------- |
| `COM731_Main.ipynb`          | Main application and user interaction  |
| `functions.py`               | Self-created reusable Python functions |
| `Premier_League_matches.csv` | Premier League match dataset           |
| `requirements.txt`           | Required Python libraries              |
| `README.md`                  | Project documentation                  |

## Technologies Used

| Technology       | Purpose                                |
| ---------------- | -------------------------------------- |
| Python           | Application development                |
| CSV              | Reading match records                  |
| Pandas           | Data processing and analysis           |
| Matplotlib       | Data visualisation                     |
| Jupyter Notebook | Application execution                  |
| GitHub           | Version control and project management |

## Application Tasks

\<details> \<summary>\<strong>Task A: Data Loading\</strong>\</summary>

Loads the CSV dataset using two separate approaches.

- Python's built-in `csv.reader()`
- Pandas `read_csv()`

The CSV list is used for Task B, while the Pandas DataFrame is used for Tasks C and D.

\</details>

\<details>
\<summary>\<strong>Task B: CSV Data Retrieval\</strong>\</summary>

Retrieves match information using Python's CSV module.

- B1: Home team match outcomes.
- B2: Match performance based on the selected day and attendance threshold.
- B3: Tactical formations and referee information.
- B4: Customised data retrieval using user-defined conditions.

\</details>

\<details>
\<summary>\<strong>Task C: Data Analysis\</strong>\</summary>

Uses Pandas to perform statistical analysis.

- C1: Top three home teams based on average goals scored.
- C2: Match tempo and performance metrics grouped by formation.
- C3: Referee-related match analysis grouped by venue.
- C4: Custom statistical analysis.

\</details>

\<details> \<summary>\<strong>Task D: Data Visualisation\</strong>\</summary>

Uses Matplotlib to generate graphical representations.

- D1: Grouped vertical bar chart.
- D2: Seasonal scoring trend line chart.
- D3: Possession and shots on target scatter plot.
- D4: Custom match distribution pie chart.

\</details>

## Installation Guide

### Step 1: Install Python

Install Python 3.10 or above.

### Step 2: Install the required libraries

Open your terminal and execute:

```bash
pip install -r requirements.txt
```

### Step 3: Open the project

Open the project folder in Jupyter Notebook or Visual Studio Code.

### Step 4: Run the application

Open `COM731_Main.ipynb` and execute the notebook cells sequentially.

## How to Use the Application

1. Run the initial data-loading cell.
2. Enter the CSV filename when prompted.
3. Continue through Tasks B, C and D.
4. Enter the requested team names, match days, seasons, venues, formations or numerical thresholds.
5. Review the displayed results and generated charts.

\<details>
\<summary>\<strong>Example user inputs\</strong>\</summary>

| Task | Example input             |
| ---- | ------------------------- |
| B1   | Arsenal                   |
| B2   | Saturday                  |
| B3   | Goal threshold: 1         |
| C1   | Season: 2022              |
| C2   | Opponent: Manchester City |
| C3   | Referee: Anthony Taylor   |
| D1   | Venue: Home               |
| D3   | Formation: 4-2-3-1        |

Use the exact available values displayed by the application when entering inputs.

\</details>

## Visualisation Examples

The application generates four types of graphical visualisations.

| Chart        | Purpose                                     |
| ------------ | ------------------------------------------- |
| Bar chart    | Compare average goals scored and conceded   |
| Line chart   | Examine team scoring trends                 |
| Scatter plot | Examine possession and shooting performance |
| Pie chart    | Display high-shot match distribution by day |

## Development and Version Control

GitHub is used to manage the project files and document development activities.

The repository maintains a history of meaningful commits covering implementation, code refinement, debugging, testing and documentation.

### Development checklist

- [x] Create the main Jupyter Notebook.
- [x] Develop the reusable Python module.
- [x] Add the Premier League dataset.
- [x] Implement data retrieval functions.
- [x] Implement statistical analysis functions.
- [x] Implement visualisation functions.
- [ ] Complete final application testing.
- [ ] Complete project documentation.

## Running the Application

The application is designed to allow users to explore Premier League match data by providing their own inputs. Users can also experiment with sample inputs to understand how the application processes information and displays results.

---

\<p align="center">
&#x20; \<strong>COM731 | Programming for Problem Solving\</strong>\<br>
&#x20; Premier League Match Analysis Application
\</p>
