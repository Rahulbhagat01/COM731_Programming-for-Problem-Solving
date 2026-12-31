# Reusable functions for the COM731 Premier League Match Analysis project

def _column_index(header, column_name):
    """Return the position of a column in the CSV header."""
    try:
        return header.index(column_name)
    except ValueError:
        raise ValueError("Required column not found: " + column_name)



def _to_float(value):
    """Convert a value to a number safely."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def retrieve_home_matches(data, selected_team):
    """Return date, opponent, venue and result for a selected home team."""
    header = data[0]
    indexes = [_column_index(header, name) for name in
               ["date", "opponent_team", "venue", "result", "home_team"]]
    output = []
    for row in data[1:]:
        if row[indexes[4]].strip().casefold() == selected_team.strip().casefold():
            output.append([row[indexes[0]], row[indexes[1]],
                           row[indexes[2]], row[indexes[3]]])
    return output
    

def retrieve_day_performance(data, selected_day, attendance_threshold):
    """Return match performance fields for a day above an attendance threshold."""
    header = data[0]
    names = ["day", "goals_for", "goals_against", "possession_percentage",
             "attendance_number", "date", "opponent_team"]
    ix = {name: _column_index(header, name) for name in names}
    output = []
    for row in data[1:]:
        attendance = _to_float(row[ix["attendance_number"]])
        if (row[ix["day"]].strip().casefold() == selected_day.strip().casefold()
                and attendance is not None and attendance > attendance_threshold):
            output.append([row[ix["date"]], row[ix["opponent_team"]],
                           row[ix["goals_for"]], row[ix["goals_against"]],
                           row[ix["possession_percentage"]], row[ix["attendance_number"]]])
    return output



def retrieve_tactical_data(data, goal_threshold):
    """Return tactical and referee fields when both goal values meet the threshold."""
    header = data[0]
    names = ["goals_for", "goals_against", "formation", "opp_formation",
             "captain", "referee", "date", "home_team"]
    ix = {name: _column_index(header, name) for name in names}
    output = []
    for row in data[1:]:
        goals_for = _to_float(row[ix["goals_for"]])
        goals_against = _to_float(row[ix["goals_against"]])
        if (goals_for is not None and goals_against is not None
                and goals_for >= goal_threshold and goals_against >= goal_threshold):
            output.append([row[ix["date"]], row[ix["home_team"]],
                           row[ix["formation"]], row[ix["opp_formation"]],
                           row[ix["captain"]], row[ix["referee"]]])
    return output


def custom_retrieval(data, shots_threshold):
    """Custom retrieval using shots as a developer-defined condition."""
    header = data[0]
    names = ["total_shots_taken", "date", "round", "result",
             "avg_distance_shots_meter", "home_team"]
    ix = {name: _column_index(header, name) for name in names}
    output = []
    for row in data[1:]:
        shots = _to_float(row[ix["total_shots_taken"]])
        if shots is not None and shots >= shots_threshold:
            output.append([row[ix["date"]], row[ix["round"]], row[ix["home_team"]],
                           row[ix["result"]], row[ix["total_shots_taken"]],
                           row[ix["avg_distance_shots_meter"]]])
    return output


def analyse_high_scoring_teams(dataframe, selected_season,
                               possession_threshold, expected_goals_threshold):
    """Find the top three home teams by average goals for under the supplied filters."""
    filtered = dataframe[
        (dataframe["season"] == selected_season) &
        (dataframe["possession_percentage"] > possession_threshold) &
        (dataframe["expected_goals"] > expected_goals_threshold)
    ]
    if filtered.empty:
        return filtered[["home_team", "goals_for"]].groupby("home_team").mean()
    return (filtered.groupby("home_team", as_index=False)["goals_for"]
            .mean().rename(columns={"goals_for": "average_goals_for"})
            .sort_values("average_goals_for", ascending=False).head(3))


def analyse_match_tempo(dataframe, selected_opponent):
    """Calculate average shot and penalty metrics grouped by formation."""
    filtered = dataframe[
        dataframe["opponent_team"].str.casefold() == selected_opponent.strip().casefold()
    ]
    return (filtered.groupby("formation", as_index=False)[
        ["total_shots_taken", "shots_on_target", "penalties_attempted"]]
        .mean().round(2))


def analyse_referee_influence(dataframe, selected_season, selected_referee):
    """Analyse referee metrics by venue for above-season-average scoring matches."""
    season_data = dataframe[dataframe["season"] == selected_season]
    if season_data.empty:
        return pd_empty_referee_result(dataframe)
    season_average = season_data["goals_for"].mean()
    filtered = season_data[
        (season_data["referee"].str.casefold() == selected_referee.strip().casefold()) &
        (season_data["goals_for"] > season_average)
    ]
    return (filtered.groupby("venue", as_index=False)[
        ["free_kicks", "penalties_attempted", "attendance_number"]]
        .mean().round(2))


def pd_empty_referee_result(dataframe):
    """Return an empty result with the expected columns."""
    return dataframe[["venue", "free_kicks", "penalties_attempted",
                      "attendance_number"]].head(0)


def custom_analysis(dataframe, selected_season, attendance_limit):
    """Custom analysis of average shot distance and expected goals against by opponent."""
    filtered = dataframe[
        (dataframe["season"] == selected_season) &
        (dataframe["attendance_number"] < attendance_limit)
    ]
    return (filtered.groupby("opponent_team", as_index=False)[
        ["avg_distance_shots_meter", "expected_goals_against"]]
        .mean().round(2).sort_values("avg_distance_shots_meter", ascending=True))


def plot_team_performance(dataframe, selected_venue):
    """Create a vertical bar chart of average goals for and against by home team."""
    filtered = dataframe[dataframe["venue"].str.casefold() == selected_venue.strip().casefold()]
    summary = filtered.groupby("home_team")[["goals_for", "goals_against"]].mean()
    if summary.empty:
        print("No records match the selected venue.")
        return
    positions = list(range(len(summary)))
    width = 0.38
    import matplotlib.pyplot as plt
    plt.figure(figsize=(13, 6))
    plt.bar([p - width / 2 for p in positions], summary["goals_for"],
            width=width, label="Average goals for")
    plt.bar([p + width / 2 for p in positions], summary["goals_against"],
            width=width, label="Average goals against")
    plt.xticks(positions, summary.index, rotation=75, ha="right")
    plt.xlabel("Home team")
    plt.ylabel("Average goals")
    plt.title("Average Goals For and Against by Home Team")
    plt.legend()
    plt.tight_layout()
    plt.show()


def plot_season_trends(dataframe, selected_venue, selected_season):
    """Create a line chart of average goals for by team across matchweeks in one season."""
    filtered = dataframe[
        (dataframe["venue"].str.casefold() == selected_venue.strip().casefold()) &
        (dataframe["season"] == selected_season)
    ].copy()
    if filtered.empty:
        print("No records match the selected venue.")
        return
    filtered["matchweek_number"] = (
        filtered["round"].astype(str).str.extract(r"(\d+)", expand=False)
    )
    filtered["matchweek_number"] = filtered["matchweek_number"].astype(float)
    filtered = filtered.dropna(subset=["matchweek_number"])
    summary = (filtered.groupby(["matchweek_number", "home_team"])["goals_for"]
               .mean().reset_index())
    if summary.empty:
        print("No matchweek data is available for this selection.")
        return
    import matplotlib.pyplot as plt
    plt.figure(figsize=(13, 7))
    for team in sorted(summary["home_team"].unique()):
        team_data = summary[summary["home_team"] == team].sort_values("matchweek_number")
        plt.plot(team_data["matchweek_number"], team_data["goals_for"],
                 marker="o", label=team)
    plt.xlabel("Matchweek")
    plt.ylabel("Average goals for")
    plt.title("Team Scoring Trends Across Matchweeks")
    plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.tight_layout()
    plt.show()


def plot_possession_shooting(dataframe, selected_formation):
    """Create a scatter plot of possession percentage against shots on target."""
    filtered = dataframe[
        dataframe["formation"].str.casefold() == selected_formation.strip().casefold()
    ]
    if filtered.empty:
        print("No records match the selected formation.")
        return
    import matplotlib.pyplot as plt
    plt.figure(figsize=(9, 6))
    plt.scatter(filtered["possession_percentage"], filtered["shots_on_target"])
    plt.xlabel("Possession percentage")
    plt.ylabel("Shots on target")
    plt.title("Possession and Shots on Target by Formation")
    plt.tight_layout()
    plt.show()


def plot_custom_visualisation(dataframe, selected_season, shots_threshold):
    """Create a custom pie chart of match counts by day for filtered matches."""
    filtered = dataframe[
        (dataframe["season"] == selected_season) &
        (dataframe["total_shots_taken"] >= shots_threshold)
    ]
    if filtered.empty:
        print("No records match the custom visualisation criteria.")
        return
    counts = filtered["day"].value_counts()
    import matplotlib.pyplot as plt
    plt.figure(figsize=(8, 6))
    plt.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
    plt.title("Distribution of High-Shot Matches by Day")
    plt.tight_layout()
    plt.show()
