import numpy as np


def create_features(player_data):
    """
    Create new features from the raw player data for analysis and clustering.

    Parameters:
    player_data (DataFrame): A DataFrame containing raw player statistics.

    Returns:
    DataFrame: A DataFrame with new features added.
    """
    frame = player_data.copy()

    games_col = None
    if 'games_played' in frame.columns:
        games_col = 'games_played'
    elif 'matches' in frame.columns:
        games_col = 'matches'

    for col in ('goals', 'assists', 'minutes_played'):
        if col in frame.columns:
            frame[col] = np.nan_to_num(frame[col].astype(float), nan=0.0)

    if games_col is not None:
        games = np.where(frame[games_col].astype(float) <= 0, 1, frame[games_col].astype(float))
        if 'goals' in frame.columns:
            frame['goal_per_game'] = frame['goals'] / games
        if 'assists' in frame.columns:
            frame['assist_per_game'] = frame['assists'] / games

    if 'goals' in frame.columns and 'assists' in frame.columns:
        frame['goal_contribution'] = frame['goals'] + frame['assists']

    if 'minutes_played' in frame.columns and games_col is not None:
        games = np.where(frame[games_col].astype(float) <= 0, 1, frame[games_col].astype(float))
        frame['minutes_per_match'] = frame['minutes_played'] / games

    return frame

def feature_selection(player_data, selected_features):
    """
    Select specific features from the player data for analysis.

    Parameters:
    player_data (DataFrame): A DataFrame containing player statistics.
    selected_features (list): A list of feature names to select.

    Returns:
    DataFrame: A DataFrame with only the selected features.
    """
    available = [feature for feature in selected_features if feature in player_data.columns]
    return player_data[available]