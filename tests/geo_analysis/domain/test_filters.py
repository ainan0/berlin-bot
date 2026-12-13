import geopandas as gpd

from berlin_bot.geo_analysis.domain.filters import filter_category


def test_filter_category_matches_multiple_values():
    places = gpd.GeoDataFrame({
        "name": ["Restaurant A", "Restaurant B", "Restaurant C"],
        "cuisine": ["italian;pizza", "greek", None],
    })

    result = filter_category(places, "cuisine", "pizza")

    assert list(result["name"]) == ["Restaurant A"]