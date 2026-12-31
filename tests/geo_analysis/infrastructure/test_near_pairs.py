import geopandas as gpd
from shapely.geometry import Point

from berlin_bot.geo_analysis.infrastructure.near_pairs import count_near_duplicates


def test_count_near_duplicates_needs_same_name_and_short_distance():
    # The first two are about 5 m apart, the third has another name, the fourth is far away
    places = gpd.GeoDataFrame(
        {"name": ["Club A", "Club A", "Club B", "Club A"]},
        geometry=[
            Point(13.35, 52.55),
            Point(13.35, 52.55005),
            Point(13.35, 52.55),
            Point(13.45, 52.55),
        ],
        crs="EPSG:4326",
    )

    result = count_near_duplicates(places, distance_m=10)

    assert result == 2
