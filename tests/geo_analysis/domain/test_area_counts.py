import geopandas as gpd
from shapely.geometry import box

from berlin_bot.geo_analysis.domain.area_counts import count_per_area

AREAS = gpd.GeoDataFrame(
    {"PLZ": [10115, 10999]},
    geometry=[box(13.3, 52.5, 13.4, 52.6), box(13.4, 52.5, 13.5, 52.6)],
    crs="EPSG:4326",
)


def test_count_per_area_keeps_areas_without_places():
    places = gpd.GeoDataFrame({"PLZ": [10115, 10115, None]})

    result = count_per_area(places, AREAS, "PLZ")

    assert dict(zip(result["PLZ"], result["count"], strict=True)) == {10115: 2, 10999: 0}
