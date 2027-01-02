import pandas as pd

from berlin_bot.data_acquisition.domain.place_type import PlaceType
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot

CLUBS = PlaceType("Nightclubs", {"amenity": "nightclub"}, "clubs.csv", "wheelchair")

TODAY = pd.DataFrame(
    {
        "osm_id": [1, 2, 3],
        "wheelchair": ["yes", "no", "yes"],
        "PLZ": [10115, 10115, 13187],
        "Bezirk": ["Mitte", "Mitte", "Pankow"],
    }
)
EARLIER = pd.DataFrame(
    {
        "osm_id": [1, 4, 5],
        "wheelchair": ["yes", "no", "yes"],
        "PLZ": [10115, 10115, 10115],
        "Bezirk": ["Mitte", "Mitte", "Mitte"],
    }
)


class FakePlaceRepository:
    """Three clubs today and three in every earlier year, without any file"""

    def areas(self, key: str) -> pd.DataFrame:
        names = {"PLZ": [10115, 13187, 13581], "Bezirk": ["Mitte", "Pankow", "Spandau"]}
        return pd.DataFrame({key: names[key], "geometry": None})

    def snapshot(self, place_type: PlaceType, year: int | None) -> PlaceSnapshot:
        clubs = TODAY if year is None else EARLIER
        places = clubs.assign(
            osm_type="node", name="Club", lat=52.55, lon=13.35, **{"addr:postcode": None}
        )
        return PlaceSnapshot(place_type, year, places)

    def counts_per_year(self, place_type: PlaceType) -> pd.Series:
        return pd.Series({2018: 3})

    def has_data(self, place_type: PlaceType) -> bool:
        return True

    def download_date(self, place_type: PlaceType) -> str | None:
        return None

    def count_near_duplicates(self, snapshot: PlaceSnapshot, distance_m: float) -> int:
        return 0
