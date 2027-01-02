from collections.abc import Callable
from dataclasses import dataclass

import altair as alt
import folium

from berlin_bot.geo_analysis.application.compare_with_today import CompareWithToday
from berlin_bot.geo_analysis.application.place_repository import PlaceRepository
from berlin_bot.geo_analysis.application.show_snapshot import ShowSnapshot


@dataclass(frozen=True)
class Services:
    """Everything the page needs from outside. app.py creates it."""

    repository: PlaceRepository
    show_snapshot: ShowSnapshot
    compare_with_today: CompareWithToday
    make_place_map: Callable[..., folium.Map]
    make_area_map: Callable[..., folium.Map]
    make_change_map: Callable[..., folium.Map]
    make_net_change_map: Callable[..., folium.Map]
    make_trend_chart: Callable[..., alt.Chart]
