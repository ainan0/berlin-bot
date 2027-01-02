import pandas as pd
import streamlit as st

from berlin_bot.data_acquisition.domain.place_type import PlaceType
from berlin_bot.geo_analysis.application.place_repository import PlaceRepository
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot


# The leading underscore keeps the repository out of the cache key
@st.cache_data(show_spinner="Loading data and assigning areas ...")
def _snapshot(_repository: PlaceRepository, place_type: PlaceType, year: int | None):
    return _repository.snapshot(place_type, year)


@st.cache_data
def _areas(_repository: PlaceRepository, key: str):
    return _repository.areas(key)


@st.cache_data
def _counts_per_year(_repository: PlaceRepository, place_type: PlaceType):
    return _repository.counts_per_year(place_type)


class CachedPlaceRepository:
    """Wraps another repository, so that Streamlit loads the same data only once"""

    def __init__(self, repository: PlaceRepository) -> None:
        self._repository = repository

    def areas(self, key: str) -> pd.DataFrame:
        return _areas(self._repository, key)

    def snapshot(self, place_type: PlaceType, year: int | None) -> PlaceSnapshot:
        return _snapshot(self._repository, place_type, year)

    def counts_per_year(self, place_type: PlaceType) -> pd.Series:
        return _counts_per_year(self._repository, place_type)

    def has_data(self, place_type: PlaceType) -> bool:
        return self._repository.has_data(place_type)

    def download_date(self, place_type: PlaceType) -> str | None:
        return self._repository.download_date(place_type)

    def count_near_duplicates(self, snapshot: PlaceSnapshot, distance_m: float) -> int:
        return self._repository.count_near_duplicates(snapshot, distance_m)
