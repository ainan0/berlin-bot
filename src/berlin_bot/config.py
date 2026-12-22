from berlin_bot.data_acquisition.domain.place_type import PlaceType

p = dict()

# -----------------------------------------------------------------------------
# Static datasets (folder "datasets/")
p["geocode"] = "PLZ"
p["file_plz"] = "geodata_berlin_plz.csv"
p["file_dis"] = "geodata_berlin_dis.csv"
p["file_info"] = "osm_download_info.json"  # written by download_osm.py

# -----------------------------------------------------------------------------
# Place types. The menu "Places" in the sidebar is generated from this dict.
_place_types = [
    PlaceType("Restaurants", {"amenity": "restaurant"}, "osm_restaurants.csv", "cuisine"),
    # Hardly any club has a genre tag; wheelchair is the most often filled tag that splits clubs
    PlaceType(
        "Nightclubs",
        {"amenity": "nightclub"},
        "osm_nightclubs.csv",
        "wheelchair",
        history_file="osm_nightclubs_history.csv",
        history_start_year=2013,
    ),
]
p["sources"] = {place_type.label: place_type for place_type in _place_types}
# Short names for the places in labels and texts
p["place_nouns"] = {"Restaurants": "Restaurants", "Nightclubs": "Clubs"}

# -----------------------------------------------------------------------------
# Downloads: a failed request is repeated; the wait doubles after each try
p["download_attempts"] = 5
p["download_first_wait_s"] = 10

# -----------------------------------------------------------------------------
# Options of the menus
p["areas"] = {"Postal code (PLZ)": "PLZ", "District (Bezirk)": "Bezirk"}
p["area_labels"] = {"Postal code (PLZ)": "Postal codes", "District (Bezirk)": "Districts"}
p["default_area"] = "District (Bezirk)"  # 12 districts read easier than 190 postal codes
p["maptypes"] = ["Single places", "Clusters", "Heatmap"]

# -----------------------------------------------------------------------------
# Use case "How has Berlin's club scene changed, and where did clubs close?"
p["default_source"] = "Nightclubs"
p["title"] = "Berlin Club Radar"
p["question_change"] = (
    "How has Berlin's club scene changed since {year}? Where did clubs close, "
    "and where did new ones open?"
)
p["question_snapshot"] = "Where are Berlin's {places} {when}?"

# Colours: gone / new / still there, and the diverging scale for the net change per area
p["place_color"] = "#c77dff"
p["area_colors"] = ["#3a0ca3", "#f72585", "#ffd60a"]  # few - many places per area
p["change_colors"] = {"gone": "#ff3b6b", "new": "#2ee6a8", "still there": "#8a8fb5"}
p["net_change_colors"] = ["#ff3b6b", "#2a2a40", "#2ee6a8"]  # loss - no change - gain
p["map_tiles"] = "OpenStreetMap"
p["dark_map"] = True  # OSM tiles are darkened with a CSS filter to fit the dark theme

# -----------------------------------------------------------------------------
# Parameters
p["top_n_category"] = 10  # number of entries in the category filter
p["dup_distance_m"] = 10  # near-duplicate threshold (quality check)
p["crs_geo"] = "EPSG:4326"
p["crs_metric"] = "EPSG:25833"  # ETRS89 / UTM 33N, metres (for area, distance)
p["berlin_lat"] = (52.3, 52.7)  # plausibility box for coordinates
p["berlin_lon"] = (13.0, 13.8)

# -----------------------------------------------------------------------------
# Chat assistant (LLM) via OpenRouter. secret: name of the API key in .streamlit/secrets.toml
# or in an environment variable. The model can also be changed in the sidebar of the app.
p["llm_base_url"] = "https://openrouter.ai/api/v1"
p["llm_model"] = "anthropic/claude-haiku-5.5"
p["llm_secret"] = "OPENROUTER_API_KEY"
p["llm_max_history"] = 10  # last messages sent to the LLM
p["llm_max_tokens"] = 800  # maximum length of an answer

# -----------------------------------------------------------------------------
pdict = p.copy()
