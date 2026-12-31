from dataclasses import dataclass

import pandas as pd

from berlin_bot.data_acquisition.domain.place_type import PlaceType
from berlin_bot.geo_analysis.application.place_repository import PlaceRepository
from berlin_bot.geo_analysis.application.report_quality import report_quality
from berlin_bot.geo_analysis.domain.area_counts import (
    busiest_area,
    count_empty_areas,
    count_per_area,
)
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot
from berlin_bot.geo_analysis.domain.quality_report import QualityReport


@dataclass(frozen=True)
class SnapshotRequest:
    place_type: PlaceType
    year: int | None  # None means today
    category: str  # "All" keeps every place
    area_key: str  # PLZ or Bezirk


@dataclass(frozen=True, eq=False)
class SnapshotResult:
    snapshot: PlaceSnapshot  # only the places of the chosen category
    per_area: pd.DataFrame
    busiest_area: str
    busiest_count: int
    empty_areas: int
    quality: QualityReport  # of all places, without the category filter


class ShowSnapshot:
    """Use case: all places of one year or of today, and how many there are per area"""

    def __init__(self, repository: PlaceRepository) -> None:
        self._repository = repository

    def execute(self, request: SnapshotRequest) -> SnapshotResult:
        all_places = self._repository.snapshot(request.place_type, request.year)
        snapshot = all_places.filter_by_category(request.category)
        areas = self._repository.areas(request.area_key)
        per_area = count_per_area(snapshot.places, areas, request.area_key)
        area, count = busiest_area(per_area, request.area_key)
        return SnapshotResult(
            snapshot=snapshot,
            per_area=per_area,
            busiest_area=area,
            busiest_count=count,
            empty_areas=count_empty_areas(per_area),
            quality=report_quality(self._repository, all_places),
        )
