"""Samuel's section of the Premier League Matchup Analyzer.

Save Elton's section as elton.py in the same folder. If Sean's Match
objects only contain goals, the other statistics will display as N/A.
For full statistics, Match.stats stores values keyed by (venue, field).
"""

from project import (
    VALID_VENUES,
    calculate_outcome_percentages,
    count_outcomes,
    filter_team_matches,
)

STAT_LABELS = {
    "goals_for": "Goals scored",
    "goals_against": "Goals conceded",
    "shots": "Shots",
    "shots_on_target": "Shots on target",
    "corners": "Corners",
    "fouls": "Fouls committed",
    "yellow_cards": "Yellow cards",
    "red_cards": "Red cards",
}


def calculate_stat_averages(team_matches, venue):
    """Average each statistic over matches where that value was recorded."""
    if venue not in VALID_VENUES:
        raise ValueError('venue must be "Home" or "Away"')

    totals = dict.fromkeys(STAT_LABELS, 0)
    recorded = dict.fromkeys(STAT_LABELS, 0)
    for match in team_matches:
        if venue == "Home":
            values = {"goals_for": match.home_goals,
                      "goals_against": match.away_goals}
        else:
            values = {"goals_for": match.away_goals,
                      "goals_against": match.home_goals}

        stats = getattr(match, "stats", {})
        for field in STAT_LABELS:
            if field not in values:
                values[field] = stats.get((venue, field))

        for field, value in values.items():
            if value is not None:
                totals[field] += value
                recorded[field] += 1

    averages = {}
    for field in totals:
        averages[field] = totals[field] / recorded[field] if recorded[field] else None
    return averages


def build_team_summary(matches, team_name, venue):
    """Combine match counts, percentages and averages for one team."""
    team_matches = filter_team_matches(matches, team_name, venue)
    if not team_matches:
        raise ValueError(f"{team_name} has no {venue.lower()} matches.")

    outcomes = count_outcomes(team_matches, venue)
    return {
        "team_name": team_name,
        "matches_played": len(team_matches),
        "outcomes": outcomes,
        "percentages": calculate_outcome_percentages(outcomes),
        "averages": calculate_stat_averages(team_matches, venue),
    }


def format_matchup_report(home_summary, away_summary):
    """Return a side-by-side table for the two teams."""
    rows = [
        ("Statistic", f"{home_summary['team_name']} (Home)",
         f"{away_summary['team_name']} (Away)"),
        ("Matches played", str(home_summary["matches_played"]),
         str(away_summary["matches_played"])),
    ]

    for result, percentage_key in (
        ("wins", "win_pct"), ("draws", "draw_pct"), ("losses", "loss_pct")
    ):
        home_count = home_summary["outcomes"][result]
        away_count = away_summary["outcomes"][result]
        home_pct = home_summary["percentages"][percentage_key]
        away_pct = away_summary["percentages"][percentage_key]
        rows.append((result.title(), f"{home_count} ({home_pct:.1f}%)",
                     f"{away_count} ({away_pct:.1f}%)"))

    for field, label in STAT_LABELS.items():
        home_average = home_summary["averages"][field]
        away_average = away_summary["averages"][field]
        home_text = "N/A" if home_average is None else f"{home_average:.2f}"
        away_text = "N/A" if away_average is None else f"{away_average:.2f}"
        rows.append((f"{label} / match", home_text, away_text))

    label_width = max(len(row[0]) for row in rows)
    home_width = max(len(row[1]) for row in rows)
    away_width = max(len(row[2]) for row in rows)
    lines = []
    for label, home, away in rows:
        lines.append(f"{label:<{label_width}} | {home:>{home_width}} | "
                     f"{away:>{away_width}}")
    lines.insert(1, "-" * len(lines[0]))
    return "\n".join(lines)
