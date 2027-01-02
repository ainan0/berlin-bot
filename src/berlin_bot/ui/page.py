import datetime

import pandas as pd
import streamlit as st

from berlin_bot.geo_analysis.application.place_repository import PlaceRepository
from berlin_bot.geo_analysis.domain.year_filter import selectable_years
from berlin_bot.ui.change_view import change_view
from berlin_bot.ui.services import Services
from berlin_bot.ui.snapshot_view import snapshot_view
from berlin_bot.ui.theme import make_style, theme_toggle
from berlin_bot.ui.timer import timer


@timer
def make_streamlit_app(pdict: dict, services: Services) -> None:
    """Makes Streamlit App: OSM data of Berlin. It opens with the nightclubs of today."""
    st.set_page_config(
        page_title=pdict["title"] + " · OpenStreetMap Berlin",
        page_icon="🪩",
        layout="wide",
    )
    st.sidebar.markdown(f"## 🪩 {pdict['title']}")
    dark = theme_toggle()
    st.session_state["bb_dark"] = dark
    st.html(make_style(dark))
    st.sidebar.divider()
    _places_view(pdict, services)


def _places_view(pdict: dict, services: Services) -> None:
    """Shows the places of one year. For place types with a history, it can also show how
    they changed between a year and today."""
    src = st.sidebar.segmented_control(
        "Places",
        list(pdict["sources"].keys()),
        default=pdict["default_source"],
        required=True,
        key="source",
    )
    place_type = pdict["sources"][src]
    if not services.repository.has_data(place_type):
        st.error(f'No data for {src} found. Run:  uv run download-osm "{src}"')
        return

    per_year: pd.Series | None = None
    compare = False
    year: int | None = None
    if place_type.has_history:
        per_year = services.repository.counts_per_year(place_type)
        years = selectable_years(list(per_year.index), datetime.date.today().year)
        compare = st.sidebar.toggle(
            "Compare with today",
            value=False,
            help="Shows which places are gone, new or still there since the chosen year.",
        )
        year = _year_slider(years, compare)

    category = _category_filter(pdict, services.repository, src)
    area_label = st.sidebar.segmented_control(
        "Show per",
        list(pdict["areas"].keys()),
        default=pdict["default_area"],
        format_func=lambda a: pdict["area_labels"][a],
        required=True,
        key="area",
    )

    n_today = services.repository.snapshot(place_type, None).count
    if compare:
        assert per_year is not None and year is not None  # only offered with a history
        change_view(pdict, services, src, per_year, n_today, year, category, area_label)
    else:
        snapshot_view(pdict, services, src, per_year, n_today, year, category, area_label)


def _year_slider(years: list[int], compare: bool) -> int | None:
    """Year slider; None means today. Today is only offered without the comparison, because
    comparing today with today shows nothing."""
    if compare:
        return st.sidebar.select_slider(
            "Compare today with",
            years,
            value=years[0],
            help="State of OpenStreetMap on 1 January of that year.",
            key="year_compare",
        )
    chosen = st.sidebar.select_slider(
        "Year",
        [*years, "Today"],
        value="Today",
        help="State of OpenStreetMap on 1 January of that year.",
        key="year",
    )
    return None if chosen == "Today" else int(chosen)


def _category_filter(pdict: dict, repository: PlaceRepository, src: str) -> str:
    """Menu with the most frequent values of the category tag of today's places"""
    snapshot_today = repository.snapshot(pdict["sources"][src], None)
    category_tag = snapshot_today.place_type.category_tag
    options = ["All"] + snapshot_today.category_options(pdict["top_n_category"])
    # The key makes the menu reset to "All" when the place type changes
    return st.sidebar.selectbox(f"Filter by {category_tag}", options, key=f"category_{src}")
