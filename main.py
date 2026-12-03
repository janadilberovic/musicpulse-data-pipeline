from src.ingestion.listenbrainz_client import ListenBrainzClient
from src.storage.raw_storage import RawStorage

client = ListenBrainzClient()
storage = RawStorage()

recordings = client.get_top_recordings(count=5)

recordings_path = storage.save_json(
    data=recordings,
    source="listenbrainz",
    data_type="recordings"
)

artists = client.get_top_artists(count=5)

artists_path = storage.save_json(
    data=artists,
    source="listenbrainz",
    data_type="artists"
)

print(recordings_path)
print(artists_path)