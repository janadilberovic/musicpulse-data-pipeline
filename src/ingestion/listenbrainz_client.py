import requests


class ListenBrainzClient:

    def __init__(
        self,
        base_url: str = "https://api.listenbrainz.org/1",
        timeout: int = 30
    ):
        self.base_url = base_url
        self.timeout = timeout
        self.headers = {
            "User-Agent": "MusicPulse/0.1",
            "Accept": "application/json"
        }
    def _get(self, endpoint: str, params: dict) -> dict:
        url = f"{self.base_url}/{endpoint}"

        response = requests.get(
        url,
        params=params,
        headers=self.headers,
        timeout=self.timeout
         )   

        response.raise_for_status()

        return response.json()

    def get_top_recordings(
    self,
    range_type: str = "week",
    count: int = 100,
    offset: int = 0
    ) -> dict:

      params = {
        "range": range_type,
        "count": count,
        "offset": offset
        }

      return self._get("stats/sitewide/recordings", params)


    def get_top_artists(
    self,
    range_type: str = "week",
    count: int = 100,
    offset: int = 0
    ) -> dict:

        params = {
        "range": range_type,
        "count": count,
        "offset": offset
    }

        return self._get("stats/sitewide/artists", params)