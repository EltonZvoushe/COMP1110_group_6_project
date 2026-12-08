#my code reads the season CSV and creates a match object for each game, matches the users input to a team in the dataset while ignoring capitalization and extra spaces, and checks that the selected teams are different and have matches in the home or away role

import csv

FILE = "E0.csv"

class Match:
    """Represents one Premier League match."""

    def __init__(self, home_team, away_team, home_goals, away_goals):
        self.home_team = home_team
        self.away_team = away_team
        self.home_goals = home_goals
        self.away_goals = away_goals


def load_matches(filename):
    """Load CSV rows and convert them into Match objects."""

    rows = load_rows(filename)
    matches = []

    for row in rows:
        match = Match(
            row['HomeTeam'],
            row['AwayTeam'],
            int(row['FTHG']),
            int(row['FTAG'])
        )
        matches.append(match)

    return matches


def norm(text):
    return " ".join(text.strip().split()).lower()
    #normalizes text


def load_rows(filename):
    #reads the csv
    with open(filename) as f:
        return list(csv.DictReader(f))


def build_team_map(rows):
    #maps the "cleaned up" team name to its dict counterpart
    teams = {}
    for row in rows:
        for col in ("HomeTeam", "AwayTeam"):
            name = row[col].strip()
            teams.setdefault(norm(name), name)
    return teams


def resolve_team(user_input, teams):
    #turns what the user typed into the file's spelling, if not then raise an error
    key = norm(user_input)
    if not key:
        raise ValueError("Team name cannot be empty.")
    if key not in teams:
        raise ValueError(f"No team matched: {user_input}")
    return teams[key]


def parse_role(user_input):
    #returns the csv column for role (role being the cleaned users input)
    role = user_input.strip().lower()
    if role in ("home", "h"):
        return "HomeTeam"
    if role in ("away", "a"):
        return "AwayTeam"
    raise ValueError("Role must be 'home' or 'away'.")


def matches_in_role(rows, team, role_col):
    #goes through every match and returns the one only the chosen team appears in
    key = norm(team)
    return [row for row in rows if norm(row[role_col]) == key]


def ask_team(prompt, teams, already_chosen=None):
    #keep asking until the user gives a different, valid team name
    while True:
        answer = input(prompt)
        if answer.strip().lower() == "quit":
            raise SystemExit("Cancelled.")
        try:
            team = resolve_team(answer, teams)
        except ValueError as exc:
            print(f"  {exc}  (type 'quit' to exit)")
            continue
        if already_chosen is not None and norm(team) == norm(already_chosen):
            print(f"  {team} was already chosen. Pick a different team.")
            continue
        return team


def ask_role():
    #keep asking until the user gives a valid role 
    while True:
        answer = input("Home or away? ")
        if answer.strip().lower() == "quit":
            raise SystemExit("Cancelled.")
        try:
            return parse_role(answer)
        except ValueError as exc:
            print(f"  {exc}  (type 'quit' to exit)")


def main():
    rows = load_rows(FILE)
    teams = build_team_map(rows)

    print("Teams:", ", ".join(sorted(set(teams.values()))))
    print()

    team1 = ask_team("First team: ", teams)
    team2 = ask_team("Second team: ", teams, already_chosen=team1)
    role_col = ask_role()

    found1 = matches_in_role(rows, team1, role_col)
    found2 = matches_in_role(rows, team2, role_col)

    # If a team has no matches in that role, explain and let them re-enter it.
    while not found1:
        print(f"  {team1} has no {role_col.replace('Team', '').lower()} matches.")
        team1 = ask_team("First team: ", teams, already_chosen=team2)
        found1 = matches_in_role(rows, team1, role_col)

    while not found2:
        print(f"  {team2} has no {role_col.replace('Team', '').lower()} matches.")
        team2 = ask_team("Second team: ", teams, already_chosen=team1)
        found2 = matches_in_role(rows, team2, role_col)

    role_name = role_col.replace("Team", "").lower()
    print(f"\nOK: {team1} and {team2} both have matches as the {role_name} team.\n")

    wanted = {norm(team1), norm(team2)}
    for row in rows:
        if norm(row[role_col]) in wanted:
            print(f"{row['Date']} | {row['HomeTeam']} "
                  f"{row['FTHG']}-{row['FTAG']} {row['AwayTeam']}")


if __name__ == "__main__":
    main()
