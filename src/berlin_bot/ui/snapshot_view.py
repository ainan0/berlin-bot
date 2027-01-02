import pandas as pd
import streamlit as st

from berlin_bot.core import chat
from berlin_bot.geo_analysis.application.show_snapshot import SnapshotRequest
from berlin_bot.ui.components import filter_text, footer, hero, legend, show_map
from berlin_bot.ui.quality_table import make_quality_table
from berlin_bot.ui.services import Services
from berlin_bot.ui.theme import is_dark
from berlin_bot.ui.trend_tab import trend_tab


def snapshot_view(
    pdict: dict,
    services: Services,
    src: str,
    per_year: pd.Series | None,
    n_today: int,
    year: int | None,
    category: str,
    area_label: str,
) -> None:
    """All places of one year, or of today"""
    place_type = pdict["sources"][src]
    key = pdict["areas"][area_label]
    result = services.show_snapshot.execute(SnapshotRequest(place_type, year, category, key))
    snapshot, per_area = result.snapshot, result.per_area
    category_tag = snapshot.place_type.category_tag
    places = snapshot.places
    quality = make_quality_table(result.quality, category_tag)
    noun = pdict["place_nouns"][src]
    when = "today" if year is None else f"on 1 January {year}"
    area_name = pdict["area_labels"][area_label][:-1]

    hero(
        "OpenStreetMap · Berlin nightlife",
        pdict["title"],
        pdict["question_snapshot"].format(places=noun.lower(), when=when)
        + filter_text(category_tag, category),
    )
    if places.empty:
        st.warning(f"No {noun.lower()} with {category_tag} = {category} {when}.")
        return

    # ---- Key figures --------------------------------------------------------------
    c1, c2, c3 = st.container(key="kpis").columns(3)
    c1.metric(f"{noun} {when}", snapshot.count, border=True)
    c2.metric(
        f"Most per {area_name.lower()}",
        result.busiest_count,
        delta=result.busiest_area,
        delta_color="off",
        delta_arrow="off",
        border=True,
    )
    c3.metric(
        f"Empty {area_name.lower()}s",
        result.empty_areas,
        delta=f"of {len(per_area)}",
        delta_color="off",
        delta_arrow="off",
        border=True,
    )

    tab_names = ["🗺️ Map", "📈 Trend", f"🏙️ Per {area_name.lower()}", "🔎 Data"]
    if per_year is None:
        tab_names.remove("📈 Trend")
    tabs = dict(zip(tab_names, st.tabs(tab_names), strict=True))

    with tabs["🗺️ Map"]:
        maptype = st.segmented_control(
            "Map type", pdict["maptypes"], default=pdict["maptypes"][0], required=True
        )
        legend([(pdict["place_color"], f"{noun} {when} · {snapshot.count}")])
        show_map(services.make_place_map(places, maptype, is_dark()), key="place_map")

    if per_year is not None:
        with tabs["📈 Trend"]:
            trend_tab(services, per_year, year, n_today, noun)

    with tabs[f"🏙️ Per {area_name.lower()}"]:
        show_map(services.make_area_map(per_area, key, noun, is_dark()), key="area_map")
        table = (
            pd.DataFrame(per_area.drop(columns="geometry"))
            .loc[lambda d: d["count"] > 0]
            .sort_values("count", ascending=False)
        )
        st.dataframe(
            table,
            hide_index=True,
            use_container_width=True,
            column_order=[key, "count"],
            column_config={
                key: st.column_config.TextColumn(area_name),
                "count": st.column_config.NumberColumn(noun),
            },
        )

    with tabs["🔎 Data"]:
        names = places[["name", key]].dropna(subset=["name"]).sort_values("name")
        st.markdown(f"**{noun} {when}** ({snapshot.count})")
        st.dataframe(names, hide_index=True, use_container_width=True, height=280)
        st.download_button(
            f"Download list of {noun.lower()} (CSV)",
            names.to_csv(index=False, sep=";"),
            file_name=f"{src}_{year or 'today'}.csv".replace(" ", "_").lower(),
            mime="text/csv",
        )
        with st.expander(f"Data quality ({noun.lower()} {when}, without category filter)"):
            st.dataframe(quality, hide_index=True, use_container_width=True)

    footer(services.repository.download_date(place_type), year)

    ctx = chat.build_context(
        f"{noun} {when}",
        category,
        area_label,
        f"Number of {noun.lower()} per area",
        key,
        places,
        per_area[[key, "count"]],
        quality,
    )
    chat.render_chat(ctx, pdict)
