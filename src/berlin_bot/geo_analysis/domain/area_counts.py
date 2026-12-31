import pandas as pd


def count_per_area(places: pd.DataFrame, areas: pd.DataFrame, key: str) -> pd.DataFrame:
    """One row per area with the number of places (column count), also areas without places"""
    # Places outside all areas have key NaN, which made the column float: cast to the area dtype
    area_keys = places[key].dropna().astype(areas[key].dtype)
    counts = area_keys.value_counts().rename("count")
    per_area = areas[[key, "geometry"]].merge(counts, left_on=key, right_index=True, how="left")
    per_area["count"] = per_area["count"].fillna(0).astype(int)
    return per_area


def busiest_area(per_area: pd.DataFrame, key: str) -> tuple[str, int]:
    """Name of the area with the most places, and its number of places"""
    top = per_area.sort_values("count", ascending=False).iloc[0]
    return str(top[key]), int(top["count"])


def count_empty_areas(per_area: pd.DataFrame) -> int:
    return int((per_area["count"] == 0).sum())
