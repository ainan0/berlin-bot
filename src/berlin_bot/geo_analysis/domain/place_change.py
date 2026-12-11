from dataclasses import dataclass

import geopandas as gpd

from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot


@dataclass(frozen=True, eq=False)
class PlaceChange:
    """What happened to the places between two snapshots.

    gone: only in the earlier snapshot. new: only in the later one. still_there: in both.
    Places are matched by OSM id, so a place that a mapper deleted and drew again gets a new id
    and counts as gone and new."""

    gone: gpd.GeoDataFrame
    new: gpd.GeoDataFrame
    still_there: gpd.GeoDataFrame

    @classmethod
    def between(cls, then: PlaceSnapshot, now: PlaceSnapshot) -> "PlaceChange":
        ids_then = _osm_ids(then.places)
        ids_now = _osm_ids(now.places)
        then_in_now = [osm_id in ids_now for osm_id in _osm_id_list(then.places)]
        now_in_then = [osm_id in ids_then for osm_id in _osm_id_list(now.places)]
        return cls(
            gone=then.places[[not found for found in then_in_now]],
            new=now.places[[not found for found in now_in_then]],
            still_there=now.places[now_in_then],
        )

    def by_area(self, areas: gpd.GeoDataFrame, key: str) -> gpd.GeoDataFrame:
        """One row per area with the number of places then, now, gone, new and the net change"""
        out = areas[[key, "geometry"]].copy()
        for column, places in [
            ("gone", self.gone),
            ("new", self.new),
            ("still there", self.still_there),
        ]:
            area_keys = places[key].dropna().astype(areas[key].dtype)
            counts = area_keys.value_counts().rename(column)
            out = out.merge(counts, left_on=key, right_index=True, how="left")
            out[column] = out[column].fillna(0).astype(int)
        out["then"] = out["gone"] + out["still there"]
        out["now"] = out["new"] + out["still there"]
        out["net"] = out["now"] - out["then"]
        return out


def _osm_id_list(places: gpd.GeoDataFrame) -> list[tuple[str, int]]:
    """(osm_type, osm_id) per place; the id alone is unique only within one OSM type"""
    return list(zip(places["osm_type"], places["osm_id"], strict=True))


def _osm_ids(places: gpd.GeoDataFrame) -> set[tuple[str, int]]:
    return set(_osm_id_list(places))
