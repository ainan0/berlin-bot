import geopandas as gpd
from shapely.geometry import Point, box

from berlin_bot.core.methods import count_per_area, quality_report

AREAS = gpd.GeoDataFrame(
    {"PLZ": [10115, 10999]},
    geometry=[box(13.3, 52.5, 13.4, 52.6), box(13.4, 52.5, 13.5, 52.6)],
    crs="EPSG:4326",
)


def test_count_per_area_keeps_areas_without_places():
    places = gpd.GeoDataFrame({"PLZ": [10115, 10115, None]})

    result = count_per_area(places, AREAS, "PLZ")

    assert dict(zip(result["PLZ"], result["count"], strict=True)) == {10115: 2, 10999: 0}


def test_quality_report_counts_the_problems():
    # Two clubs with the same name about 5 m apart, and one without a name far outside Berlin
    places = gpd.GeoDataFrame(
        {
            "name": ["Club A", "Club A", None],
            "addr:postcode": ["10115", "10999", None],
            "PLZ": [10115, 10115, None],
        },
        geometry=[Point(13.35, 52.55), Point(13.35, 52.55005), Point(10.0, 50.0)],
        crs="EPSG:4326",
    )

    report = quality_report(places, AREAS)

    assert dict(zip(report["Check"], report["Result"], strict=True)) == {
        "Number of objects": "3",
        "Without name": "1 (33.3 %)",
        "Near-duplicates (same name, < 10 m)": "2 (66.7 %)",
        "Outside Berlin (no PLZ area)": "1 (33.3 %)",
        "Implausible coordinates": "1 (33.3 %)",
        "With addr:postcode": "2 (66.7 %)",
        "addr:postcode equals PLZ of the join": "1 (50.0 %)",
        "PLZ areas without any object": "1 (50.0 %)",
    }
