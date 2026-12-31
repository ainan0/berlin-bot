import pandas as pd

from berlin_bot.data_acquisition.domain.place_type import PlaceType
from berlin_bot.geo_analysis.application.show_snapshot import ShowSnapshot, SnapshotRequest
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot

CLUBS = PlaceType("Nightclubs", {"amenity": "nightclub"}, "clubs.csv", "wheelchair")


class FakePlaceRepository:
    """Three clubs in two of three districts, without any file"""

    def areas(self, key: str) -> pd.DataFrame:
        names = {"PLZ": [10115, 13187, 13581], "Bezirk": ["Mitte", "Pankow", "Spandau"]}
        return pd.DataFrame({key: names[key], "geometry": None})

    def snapshot(self, place_type: PlaceType, year: int | None) -> PlaceSnapshot:
        places = pd.DataFrame(
            {
                "name": ["Club A", "Club B", "Club C"],
                "wheelchair": ["yes", "no", "yes"],
                "addr:postcode": ["10115", None, None],
                "PLZ": [10115, 10115, 13187],
                "Bezirk": ["Mitte", "Mitte", "Pankow"],
                "lat": 52.55,
                "lon": 13.35,
            }
        )
        return PlaceSnapshot(place_type, year, places)

    def counts_per_year(self, place_type: PlaceType) -> pd.Series:
        return pd.Series({2018: 3})

    def count_near_duplicates(self, snapshot: PlaceSnapshot, distance_m: float) -> int:
        return 0


def test_show_snapshot_returns_the_key_figures():
    show_snapshot = ShowSnapshot(FakePlaceRepository())

    result = show_snapshot.execute(SnapshotRequest(CLUBS, None, "All", "Bezirk"))

    assert result.snapshot.count == 3
    assert (result.busiest_area, result.busiest_count) == ("Mitte", 2)
    assert result.empty_areas == 1


def test_show_snapshot_filters_the_places_but_not_the_quality_report():
    show_snapshot = ShowSnapshot(FakePlaceRepository())

    result = show_snapshot.execute(SnapshotRequest(CLUBS, None, "no", "Bezirk"))

    assert result.snapshot.count == 1
    assert result.quality.places == 3
