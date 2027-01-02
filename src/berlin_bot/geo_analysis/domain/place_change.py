from dataclasses import dataclass

import pandas as pd

from berlin_bot.geo_analysis.domain.area_counts import count_per_area
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot


@dataclass(frozen=True, eq=False)
class PlaceChange:
    """What happened to the places between two snapshots.

    gone: only in the earlier snapshot. new: only in the later one. still_there: in both.
    Places are matched by OSM id, so a place that a mapper deleted and drew again gets a new id
    and counts as gone and new."""

    gone: pd.DataFrame
    new: pd.DataFrame
    still_there: pd.DataFrame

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

    def by_area(self, areas: pd.DataFrame, key: str) -> pd.DataFrame:
        """One row per area with the number of places then, now, gone, new and the net change"""
        out = areas[[key, "geometry"]].copy()
        for column, places in [
            ("gone", self.gone),
            ("new", self.new),
            ("still there", self.still_there),
        ]:
            out[column] = count_per_area(places, areas, key)["count"].to_numpy()
        out["then"] = out["gone"] + out["still there"]
        out["now"] = out["new"] + out["still there"]
        out["net"] = out["now"] - out["then"]
        return out


def biggest_loss(per_area: pd.DataFrame, key: str) -> tuple[str, int] | None:
    """Area with the lowest net change, or None when no area lost places"""
    area = per_area.sort_values("net").iloc[0]
    return (str(area[key]), int(area["net"])) if area["net"] < 0 else None


def biggest_gain(per_area: pd.DataFrame, key: str) -> tuple[str, int] | None:
    """Area with the highest net change, or None when no area gained places"""
    area = per_area.sort_values("net", ascending=False).iloc[0]
    return (str(area[key]), int(area["net"])) if area["net"] > 0 else None


def _osm_id_list(places: pd.DataFrame) -> list[tuple[str, int]]:
    """(osm_type, osm_id) per place; the id alone is unique only within one OSM type"""
    return list(zip(places["osm_type"], places["osm_id"], strict=True))


def _osm_ids(places: pd.DataFrame) -> set[tuple[str, int]]:
    return set(_osm_id_list(places))
