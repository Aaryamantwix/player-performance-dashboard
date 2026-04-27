import pandas as pd


def _to_dataframe(payload):
    if isinstance(payload, pd.DataFrame):
        return payload.copy()
    if isinstance(payload, list):
        return pd.DataFrame(payload)
    if isinstance(payload, dict):
        for key in ("data", "players", "results", "items"):
            value = payload.get(key)
            if isinstance(value, list):
                return pd.DataFrame(value)
        return pd.DataFrame([payload])
    raise TypeError("Unsupported payload type for dataframe conversion")


def load_transfermarkt_data(api_client, player_ids=None):
    """Load player data from Transfermarkt API using the provided client."""
    if api_client is None:
        raise ValueError("api_client is required when loading Transfermarkt data")

    if player_ids:
        rows = []
        for player_id in player_ids:
            payload = api_client.fetch_player_stats(player_id)
            frame = _to_dataframe(payload)
            if "player_id" not in frame.columns:
                frame["player_id"] = player_id
            rows.append(frame)
        return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()

    payload = api_client.fetch_all_players()
    return _to_dataframe(payload)


def preprocess_data(df):
    """Run basic preprocessing that is safe for most tabular datasets."""
    df = df.drop_duplicates()
    df = df.reset_index(drop=True)
    return df


def load_data(api_client=None, csv_path=None, use_api=False, player_ids=None, csv_encoding="latin1"):
    """Load player data from API or CSV and apply baseline preprocessing."""
    if use_api:
        raw_data = load_transfermarkt_data(api_client, player_ids=player_ids)
    elif csv_path:
        raw_data = pd.read_csv(csv_path, encoding=csv_encoding)
    elif api_client is not None:
        raw_data = load_transfermarkt_data(api_client, player_ids=player_ids)
    else:
        raise ValueError("Provide csv_path or api_client (with use_api=True for API-first flow)")

    return preprocess_data(raw_data)