import pandas as pd
import streamlit as st

from berlin_bot.core import chat
from berlin_bot.geo_analysis.application.compare_with_today import CompareRequest
from berlin_bot.ui.components import filter_text, footer, hero, legend, note, show_map
from berlin_bot.ui.quality_table import make_quality_table
from berlin_bot.ui.services import Services
from berlin_bot.ui.theme import is_dark
from berlin_bot.ui.trend_tab import trend_tab


def change_view(
    pdict: dict,
    services: Services,
    src: str,
    per_year: pd.Series,
    n_today: int,
    year: int,
    category: str,
    area_label: str,
) -> None:
    """How the places changed between a year and today, and where"""
    place_type = pdict["sources"][src]
    key = pdict["areas"][area_label]
    result = services.compare_with_today.execute(CompareRequest(place_type, year, category, key))
    place_change, per_area = result.change, result.per_area
    category_tag = place_type.category_tag
    quality = make_quality_table(result.quality, category_tag)
    noun = pdict["place_nouns"][src]
    n_then, n_now = result.then.count, result.now.count
    n_gone, n_new = len(place_change.gone), len(place_change.new)
    area_name = pdict["area_labels"][area_label][:-1]

    hero(
        "OpenStreetMap · Berlin nightlife",
        pdict["title"],
        pdict["question_change"].format(year=year) + filter_text(category_tag, category),
    )

    # ---- Key figures --------------------------------------------------------------
    c1, c2, c3, c4 = st.container(key="kpis").columns(4)
    c1.metric(
        f"{noun} today",
        n_now,
        delta=f"{n_now - n_then:+d} since {year}",
        border=True,
    )
    c2.metric(f"{noun} on 1 Jan {year}", n_then, border=True)
    c3.metric(
        "Gone",
        n_gone,
        delta=f"{-n_gone} places",
        border=True,
        help="In OSM in that year, not in OSM today (closed, or removed from the map).",
    )
    c4.metric(
        "New",
        n_new,
        delta=f"+{n_new} places",
        border=True,
        help="In OSM today, not in OSM in that year (opened, or mapped later).",
    )

    tab_map, tab_trend, tab_area, tab_data = st.tabs(
        ["🗺️ Map", "📈 Trend", f"🏙️ Per {area_name.lower()}", "🔎 Data"]
    )

    # ---- Map: every place, coloured by what happened to it ---------------------
    with tab_map:
        legend(
            [
                (pdict["change_colors"]["gone"], f"Gone since {year} · {n_gone}"),
                (pdict["change_colors"]["new"], f"New since {year} · {n_new}"),
                (
                    pdict["change_colors"]["still there"],
                    f"Still there · {len(place_change.still_there)}",
                ),
            ]
        )
        show_map(services.make_change_map(place_change, is_dark()), key="change_map")

    with tab_trend:
        trend_tab(services, per_year, year, n_today, noun)

    # ---- Per area: where places were lost or gained --------------------------------
    with tab_area:
        if result.biggest_loss is not None:
            area, net = result.biggest_loss
            text = f"<b>Biggest loss:</b> {area} ({net:+d})"
            if result.biggest_gain is not None:
                area, net = result.biggest_gain
                text += f" &nbsp;·&nbsp; <b>Biggest gain:</b> {area} ({net:+d})"
            note(text)
        show_map(
            services.make_net_change_map(per_area, key, year, noun, is_dark()), key="net_change_map"
        )

        table = (
            pd.DataFrame(per_area.drop(columns="geometry"))
            .loc[lambda d: (d["then"] > 0) | (d["now"] > 0)]
            .sort_values("net")
        )
        st.dataframe(
            table,
            hide_index=True,
            use_container_width=True,
            column_order=[key, "then", "now", "gone", "new", "net"],
            column_config={
                key: st.column_config.TextColumn(area_name),
                "then": st.column_config.NumberColumn(f"{noun} {year}"),
                "now": st.column_config.NumberColumn(f"{noun} today"),
                "gone": st.column_config.NumberColumn("Gone"),
                "new": st.column_config.NumberColumn("New"),
                "net": st.column_config.NumberColumn("Net change", format="%+d"),
            },
        )

    # ---- Data: names, download, quality ---------------------------------------------
    with tab_data:
        col_gone, col_new = st.columns(2)
        for column, status, places in [
            (col_gone, "gone", place_change.gone),
            (col_new, "new", place_change.new),
        ]:
            names = places[["name", key]].dropna(subset=["name"]).sort_values("name")
            column.markdown(f"**{status.capitalize()} since {year}** ({len(places)})")
            column.dataframe(names, hide_index=True, use_container_width=True, height=280)
        st.download_button(
            "Download table per area (CSV)",
            table.to_csv(index=False, sep=";"),
            file_name=f"{src}_change_{year}_{key}.csv".replace(" ", "_").lower(),
            mime="text/csv",
        )
        with st.expander(f"Data quality ({noun.lower()} today, without category filter)"):
            st.dataframe(quality, hide_index=True, use_container_width=True)

    footer(services.repository.download_date(place_type), year)

    # ---- Chat assistant: the table it gets holds the change per area ------------------
    ctx = chat.build_context(
        f"{noun}: change from 1 January {year} to today",
        category,
        area_label,
        f"Change of {noun.lower()} per area since {year}; in total {n_then} then, "
        f"{n_now} today, {n_gone} gone, {n_new} new",
        key,
        result.now.places,
        table[[key, "then", "now", "gone", "new", "net"]],
        quality,
    )
    chat.render_chat(ctx, pdict)
