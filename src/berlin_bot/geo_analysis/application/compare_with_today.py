from dataclasses import dataclass

import pandas as pd

from berlin_bot.data_acquisition.domain.place_type import PlaceType
from berlin_bot.geo_analysis.application.place_repository import PlaceRepository
from berlin_bot.geo_analysis.application.report_quality import report_quality
from berlin_bot.geo_analysis.domain.place_change import PlaceChange, biggest_gain, biggest_loss
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot
from berlin_bot.geo_analysis.domain.quality_report import QualityReport


@dataclass(frozen=True)
class CompareRequest:
    place_type: PlaceType
    year: int
    category: str  # "All" keeps every place
    area_key: str  # PLZ or Bezirk


@dataclass(frozen=True, eq=False)
class CompareResult:
    then: PlaceSnapshot  # only the places of the chosen category
    now: PlaceSnapshot  # only the places of the chosen category
    change: PlaceChange
    per_area: pd.DataFrame
    biggest_loss: tuple[str, int] | None  # area and net change
    biggest_gain: tuple[str, int] | None
    quality: QualityReport  # of all places today, without the category filter


class CompareWithToday:
    """Use case: how the places changed between a year and today, and where"""

    def __init__(self, repository: PlaceRepository) -> None:
        self._repository = repository

    def execute(self, request: CompareRequest) -> CompareResult:
        all_then = self._repository.snapshot(request.place_type, request.year)
        all_now = self._repository.snapshot(request.place_type, None)
        then = all_then.filter_by_category(request.category)
        now = all_now.filter_by_category(request.category)
        change = PlaceChange.between(then, now)
        per_area = change.by_area(self._repository.areas(request.area_key), request.area_key)
        return CompareResult(
            then=then,
            now=now,
            change=change,
            per_area=per_area,
            biggest_loss=biggest_loss(per_area, request.area_key),
            biggest_gain=biggest_gain(per_area, request.area_key),
            quality=report_quality(self._repository, all_now),
        )
