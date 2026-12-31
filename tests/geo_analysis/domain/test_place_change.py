import geopandas as gpd
from shapely.geometry import box

from berlin_bot.data_acquisition.domain.place_type import PlaceType
from berlin_bot.geo_analysis.domain.place_change import PlaceChange
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot

CLUBS = PlaceType("Nightclubs", {"amenity": "nightclub"}, "clubs.csv", "wheelchair")


def snapshot(year: int | None, clubs: dict[int, str]) -> PlaceSnapshot:
    """Snapshot of clubs, given as OSM id -> district"""
    places = gpd.GeoDataFrame(
        {"osm_type": "node", "osm_id": list(clubs.keys()), "Bezirk": list(clubs.values())}
    )
    return PlaceSnapshot(CLUBS, year, places)


THEN = snapshot(2018, {1: "Mitte", 2: "Mitte", 3: "Pankow"})
NOW = snapshot(None, {3: "Pankow", 4: "Pankow"})


def test_between_splits_places_into_gone_new_and_still_there():
    change = PlaceChange.between(THEN, NOW)

    assert list(change.gone["osm_id"]) == [1, 2]
    assert list(change.new["osm_id"]) == [4]
    assert list(change.still_there["osm_id"]) == [3]


def test_by_area_gives_the_net_change_per_area():
    change = PlaceChange.between(THEN, NOW)
    areas = gpd.GeoDataFrame(
        {"Bezirk": ["Mitte", "Pankow", "Spandau"]}, geometry=[box(0, 0, 1, 1)] * 3
    )

    result = change.by_area(areas, "Bezirk")

    assert list(result["then"]) == [2, 1, 0]
    assert list(result["now"]) == [0, 2, 0]
    assert list(result["net"]) == [-2, 1, 0]
