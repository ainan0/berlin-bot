import folium
import geopandas as gpd
from branca.colormap import LinearColormap

from berlin_bot.config import pdict as CFG
from berlin_bot.visualization.infrastructure.base_map import make_base_map


def make_area_map(per_area: gpd.GeoDataFrame, key: str, noun: str, dark: bool) -> folium.Map:
    """Choropleth of the number of places per area, plus the legend"""
    m = make_base_map([52.51, 13.40], 10, dark)
    colormap = LinearColormap(
        CFG["area_colors"], vmin=0, vmax=max(int(per_area["count"].max()), 1), caption=noun
    )

    def style(feature: dict) -> dict:
        fill = colormap(feature["properties"]["count"])
        return {"fillColor": fill, "color": "#55557a", "weight": 0.5, "fillOpacity": 0.75}

    folium.GeoJson(
        per_area[[key, "count", "geometry"]].to_json(),
        style_function=style,
        tooltip=folium.GeoJsonTooltip(fields=[key, "count"], aliases=[key, noun]),
    ).add_to(m)
    colormap.add_to(m)
    return m


def make_net_change_map(
    gdf_change: gpd.GeoDataFrame, key: str, year: int, noun: str, dark: bool
) -> folium.Map:
    """Choropleth of the net change per area on a diverging scale: red = loss, green = gain"""
    m = make_base_map([52.51, 13.40], 10, dark)
    limit = max(int(gdf_change["net"].abs().max()), 1)  # symmetric, so 0 is the middle colour
    loss, middle, gain = CFG["net_change_colors"]
    if not dark:
        middle = "#efeaf7"  # the dark middle colour looks muddy on the light map
    colormap = LinearColormap(
        [loss, middle, gain],
        vmin=-limit,
        vmax=limit,
        caption=f"Net change of {noun.lower()} since {year}",
    )

    def style(feature: dict) -> dict:
        net = feature["properties"]["net"]
        return {"fillColor": colormap(net), "color": "#55557a", "weight": 0.6, "fillOpacity": 0.8}

    shown = gdf_change[[key, "then", "now", "gone", "new", "net", "geometry"]]
    folium.GeoJson(
        shown.to_json(),
        style_function=style,
        tooltip=folium.GeoJsonTooltip(
            fields=[key, "then", "now", "gone", "new", "net"],
            aliases=[key, f"{noun} {year}", f"{noun} today", "Gone", "New", "Net change"],
        ),
    ).add_to(m)
    colormap.add_to(m)
    return m
