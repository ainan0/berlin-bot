import geopandas as gpd


def assign_area(
    gdf_points: gpd.GeoDataFrame, gdf_areas: gpd.GeoDataFrame, key: str
) -> gpd.GeoDataFrame:
    """Spatial join: adds column <key> (PLZ / Bezirk) to every point. NaN = outside of all areas.
    Points exactly on a border can match twice -> only the first match is kept."""
    joined = gpd.sjoin(gdf_points, gdf_areas[[key, "geometry"]], how="left", predicate="within")
    joined = joined[~joined.index.duplicated(keep="first")]
    return joined.drop(columns="index_right")
