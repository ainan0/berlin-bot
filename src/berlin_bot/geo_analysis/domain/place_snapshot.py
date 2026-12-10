from dataclasses import dataclass, replace

import geopandas as gpd

from berlin_bot.data_acquisition.domain.place_type import PlaceType
from berlin_bot.geo_analysis.domain.filters import category_options, filter_category


@dataclass(frozen=True, eq=False)
class PlaceSnapshot:
    """All places of one place type as OpenStreetMap had them on one date.

    places has one row per place, with the columns PLZ and Bezirk of the area it lies in."""

    place_type: PlaceType
    year: int | None  # state on 1 January of that year; None means today
    places: gpd.GeoDataFrame

    @property
    def count(self) -> int:
        return len(self.places)

    def category_options(self, n: int) -> list[str]:
        """The n most frequent values of the category tag, for the category menu"""
        return category_options(self.places, self.place_type.category_tag, n)

    def filter_by_category(self, category: str) -> "PlaceSnapshot":
        """Only the places that have this value in their category tag; "All" keeps every place"""
        filtered = filter_category(self.places, self.place_type.category_tag, category)
        return replace(self, places=filtered)
