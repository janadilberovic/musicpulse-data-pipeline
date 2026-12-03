import json
from pathlib import Path
from datetime import datetime, timezone


class RawStorage:

    def __init__(self, base_path: str = "data/bronze"):
        self.base_path = Path(base_path)

    def save_json(
        self,
        data: dict,
        source: str,
        data_type: str
    ) -> Path:

        collection_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")

        payload = data["payload"]
        range_type = payload["range"]
        offset = payload["offset"]

        folder = self.base_path / source / data_type / collection_date

        folder.mkdir(parents=True, exist_ok=True)

        filename = f"{range_type}_offset_{offset}.json"

        file_path = folder / filename

        with file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        return file_path