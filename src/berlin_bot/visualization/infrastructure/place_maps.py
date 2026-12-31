import folium
import geopandas as gpd
import pandas as pd
from folium.plugins import HeatMap, MarkerCluster

from berlin_bot.config import pdict as CFG
from berlin_bot.geo_analysis.domain.place_change import PlaceChange
from berlin_bot.visualization.infrastructure.base_map import make_base_map


def _add_place_circles(
    m: folium.Map, places: gpd.GeoDataFrame, color: str, radius: int, status: str | None = None
) -> None:
    """One coloured circle per place; the tooltip shows the name and, if given, the status"""
    for lat, lon, name in zip(places.geometry.y, places.geometry.x, places["name"], strict=True):
        if status is None:
            label = None if pd.isna(name) else str(name)
        else:
            label = status if pd.isna(name) else f"{name} ({status})"
        folium.CircleMarker(
            [lat, lon],
            radius=radius,
            color=color,
            weight=2,
            fill=True,
            fill_opacity=0.75,
            tooltip=label,
        ).add_to(m)


def make_place_map(places: gpd.GeoDataFrame, maptype: str, dark: bool) -> folium.Map:
    """Map of single places: one circle per place, marker clusters or a heatmap"""
    m = make_base_map([52.51, 13.40], 11, dark)
    # Folium wants [lat, lon], GeoPandas stores (x = lon, y = lat)
    lat_lon = list(zip(places.geometry.y, places.geometry.x, strict=True))
    if maptype == "Single places":
        _add_place_circles(m, places, CFG["place_color"], radius=6)
    elif maptype == "Clusters":
        cluster = MarkerCluster().add_to(m)
        for location, name in zip(lat_lon, places["name"], strict=True):
            tooltip = None if pd.isna(name) else str(name)
            folium.Marker(location, tooltip=tooltip).add_to(cluster)
    elif maptype == "Heatmap":
        HeatMap(lat_lon).add_to(m)
    else:
        raise ValueError(f"Unknown map type: {maptype}")
    return m


def make_change_map(change: PlaceChange, dark: bool) -> folium.Map:
    """One coloured circle per place: gone, new or still there"""
    m = make_base_map([52.51, 13.40], 11, dark)
    # Grey first, so that the coloured circles lie on top
    layers = [("still there", change.still_there), ("gone", change.gone), ("new", change.new)]
    for status, places in layers:
        radius = 5 if status == "still there" else 7
        _add_place_circles(m, places, CFG["change_colors"][status], radius, status)
    return m
