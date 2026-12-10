import geopandas as gpd


def compare_points(
    pts_then: gpd.GeoDataFrame, pts_now: gpd.GeoDataFrame
) -> dict[str, gpd.GeoDataFrame]:
    """Splits objects into gone (only then), new (only now) and still there (both), by OSM id.
    An object that a mapper deleted and drew again gets a new id and counts as gone and new."""
    ids_then = set(zip(pts_then["osm_type"], pts_then["osm_id"], strict=True))
    ids_now = set(zip(pts_now["osm_type"], pts_now["osm_id"], strict=True))
    in_now = [i in ids_now for i in zip(pts_then["osm_type"], pts_then["osm_id"], strict=True)]
    in_then = [i in ids_then for i in zip(pts_now["osm_type"], pts_now["osm_id"], strict=True)]
    return {
        "gone": pts_then[[not x for x in in_now]],
        "new": pts_now[[not x for x in in_then]],
        "still there": pts_now[in_then],
    }


def change_by_area(
    groups: dict[str, gpd.GeoDataFrame], gdf_areas: gpd.GeoDataFrame, key: str
) -> gpd.GeoDataFrame:
    """One row per area with the number of objects then, now, gone, new and the net change"""
    out = gdf_areas[[key, "geometry"]].copy()
    for status in ["gone", "new", "still there"]:
        keys = groups[status][key].dropna().astype(gdf_areas[key].dtype)
        counts = keys.value_counts().rename(status)
        out = out.merge(counts, left_on=key, right_index=True, how="left")
        out[status] = out[status].fillna(0).astype(int)
    out["then"] = out["gone"] + out["still there"]
    out["now"] = out["new"] + out["still there"]
    out["net"] = out["now"] - out["then"]
    return out
