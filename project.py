##Premier League Matchup Analyzer - Elton's section. My functions work on Match objects (created by Sean's load_matches) and produce the win/draw/loss counts and percentages that Samuel's build_team_summary combines into a team summary.##


import importlib.util

# Import Sean's Match class from his Python file
spec = importlib.util.spec_from_file_location(
    "sean_project",
    "Sean COMP_1110 project 1.py"
)

sean_project = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sean_project)

Match = sean_project.Match


VALID_VENUES = ('Home', 'Away')


def filter_team_matches(matches, team, venue):
    """Return matches where the team played at the selected venue."""

    if venue not in VALID_VENUES:
        raise ValueError('venue must be "Home" or "Away"')

    selected = []

    for match in matches:
        if venue == 'Home' and match.home_team == team:
            selected.append(match)
        elif venue == 'Away' and match.away_team == team:
            selected.append(match)

    return selected


def get_match_result(match, venue):
    """Return W, D or L from the selected venue's perspective."""

    if venue == 'Home':
        goals_for = match.home_goals
        goals_against = match.away_goals

    elif venue == 'Away':
        goals_for = match.away_goals
        goals_against = match.home_goals

    else:
        raise ValueError('venue must be "Home" or "Away"')

    if goals_for > goals_against:
        return 'W'
    elif goals_for < goals_against:
        return 'L'

    return 'D'


def count_outcomes(team_matches, venue):
    """Count wins, draws and losses for a team's matches."""

    if venue not in VALID_VENUES:
        raise ValueError('venue must be "Home" or "Away"')

    outcomes = {
        'wins': 0,
        'draws': 0,
        'losses': 0
    }

    for match in team_matches:
        result = get_match_result(match, venue)

        if result == 'W':
            outcomes['wins'] += 1
        elif result == 'D':
            outcomes['draws'] += 1
        else:
            outcomes['losses'] += 1

    return outcomes


def count_total_matches(outcomes):
    """Return the total number of matches."""

    return (
        outcomes['wins']
        + outcomes['draws']
        + outcomes['losses']
    )


def calculate_outcome_percentages(outcomes):
    """Calculate win, draw and loss percentages rounded to 1 decimal."""

    total = count_total_matches(outcomes)

    if total == 0:
        return {
            'win_pct': 0.0,
            'draw_pct': 0.0,
            'loss_pct': 0.0
        }

    return {
        'win_pct': round(outcomes['wins'] / total * 100, 1),
        'draw_pct': round(outcomes['draws'] / total * 100, 1),
        'loss_pct': round(outcomes['losses'] / total * 100, 1)
    }
