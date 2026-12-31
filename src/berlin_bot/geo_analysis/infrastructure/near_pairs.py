import geopandas as gpd

from berlin_bot.config import pdict as CFG
from berlin_bot.geo_analysis.domain.quality_report import is_missing


def count_near_duplicates(places: gpd.GeoDataFrame, distance_m: float) -> int:
    """Number of places that have another place with the same name within distance_m"""
    named = places.loc[~is_missing(places["name"]), ["name", "geometry"]]
    named = named.to_crs(CFG["crs_metric"])
    pairs = gpd.sjoin(named, named, predicate="dwithin", distance=distance_m)
    # The self-join also pairs every place with itself
    pairs = pairs[
        (pairs.index != pairs["index_right"]) & (pairs["name_left"] == pairs["name_right"])
    ]
    return pairs.index.nunique()
