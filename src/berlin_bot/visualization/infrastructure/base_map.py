import folium

from berlin_bot.config import pdict as CFG

# Darkens only the base map tiles, so the coloured areas and circles keep their colours
_DARK_TILES = (
    ".leaflet-tile-pane { filter: invert(1) hue-rotate(180deg) brightness(.85) "
    "contrast(.9) saturate(.6); } .leaflet-container { background: #0b0b16; }"
)
# Legend of the colour scale (branca draws it as svg text) and its size on phones
_LEGEND = (
    ".legend text, .legend .caption {{ fill: {c} !important; color: {c} !important; }}"
    "@media (max-width: 640px) {{ .legend {{ transform: scale(.62); "
    "transform-origin: top right; }} }}"
)


def make_base_map(location: list[float], zoom_start: int, dark: bool) -> folium.Map:
    """Empty folium map with OSM tiles; in dark mode the tiles are darkened"""
    m = folium.Map(location=location, zoom_start=zoom_start, tiles=CFG["map_tiles"])
    darken = dark and CFG["dark_map"]
    css = (_DARK_TILES if darken else "") + _LEGEND.format(c="#e6e6f5" if darken else "#1d1733")
    m.get_root().header.add_child(folium.Element(f"<style>{css}</style>"))
    return m
