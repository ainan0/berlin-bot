import pandas as pd
import streamlit as st

from berlin_bot.ui.components import note
from berlin_bot.ui.services import Services
from berlin_bot.ui.theme import is_dark


def trend_tab(
    services: Services, per_year: pd.Series, year: int | None, n_now: int, noun: str
) -> None:
    """Trend tab: places per year, with the chosen year marked"""
    peak_year = int(per_year.idxmax())
    peak = int(per_year.max())
    note(
        f"<b>Peak:</b> {peak} {noun.lower()} in {peak_year}. "
        f"<b>Today:</b> {n_now} {noun.lower()}, that is {n_now - peak:+d} compared with the peak."
    )
    marked_year = int(per_year.index.max()) if year is None else year
    trend_df = pd.DataFrame({"Year": per_year.index.astype(int), "Count": per_year.values})
    st.altair_chart(
        services.make_trend_chart(trend_df, marked_year, noun, is_dark()), use_container_width=True
    )
    st.caption(
        f"Number of {noun.lower()} in OpenStreetMap on 1 January of each year, "
        f"without category filter. The dashed line marks {marked_year}."
    )
