from typing import Protocol

import pandas as pd

from berlin_bot.data_acquisition.domain.place_type import PlaceType
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot


class PlaceRepository(Protocol):
    """Where the places and areas come from. The app depends only on this interface."""

    def areas(self, key: str) -> pd.DataFrame:
        """One polygon per area; key is PLZ or Bezirk"""
        ...

    def snapshot(self, place_type: PlaceType, year: int | None) -> PlaceSnapshot:
        """The places on 1 January of year, or today when year is None"""
        ...

    def counts_per_year(self, place_type: PlaceType) -> pd.Series:
        """Number of places on 1 January of each year, from the history of the place type"""
        ...

    def has_data(self, place_type: PlaceType) -> bool:
        """True when the data of this place type was downloaded"""
        ...

    def download_date(self, place_type: PlaceType) -> str | None:
        """Day of the last download, None when it is not known"""
        ...

    def count_near_duplicates(self, snapshot: PlaceSnapshot, distance_m: float) -> int:
        """Number of places with another place of the same name within distance_m"""
        ...
