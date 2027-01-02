import folium
import streamlit as st
from streamlit_folium import st_folium


def hero(kicker: str, title: str, text: str) -> None:
    """Header card with a gradient title"""
    st.html(
        f"<div class='bb-hero'><div class='bb-kicker'>{kicker}</div>"
        f"<h1>{title}</h1><p>{text}</p></div>"
    )


def legend(items: list[tuple[str, str]]) -> None:
    """Row of coloured chips, items = [(colour, text), ...]"""
    chips = "".join(
        f"<span class='bb-chip'><span class='bb-dot' style='background:{color}'></span>"
        f"{text}</span>"
        for color, text in items
    )
    st.html(f"<div class='bb-legend'>{chips}</div>")


def note(text: str) -> None:
    st.html(f"<div class='bb-note'>{text}</div>")


def show_map(m: folium.Map, key: str) -> None:
    """Folium map that fills the width of the page, on desktop and on phones"""
    st_folium(m, height=560, use_container_width=True, returned_objects=[], key=key)


def filter_text(category_tag: str, category: str) -> str:
    return "" if category == "All" else f" · {category_tag} = {category}"


def footer(download_date: str | None, year: int | None) -> None:
    caption = f"© OpenStreetMap contributors · data downloaded on {download_date or 'unknown'}"
    if year is not None:
        caption += (
            " · OSM history shows when places were mapped or removed in OSM, which can lag"
            " behind real openings and closings."
        )
    st.caption(caption)
