import requests


class TransfermarktClient:
    def __init__(self, base_url, timeout=20):
        if not base_url:
            raise ValueError("base_url is required for TransfermarktClient")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _get(self, path, params=None):
        url = f"{self.base_url}{path}"
        response = requests.get(url, params=params, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def fetch_player_stats(self, player_id):
        return self._get(f"/players/{player_id}/stats")

    def fetch_all_players(self):
        return self._get("/players")