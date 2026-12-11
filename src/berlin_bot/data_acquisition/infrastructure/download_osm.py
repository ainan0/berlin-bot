"""
Downloads one csv file per OSM data source defined in config.py (Task 1).

Usage:
    uv run download-osm                    # all sources
    uv run download-osm Restaurants        # only one source (menu label)

The app never calls the Overpass API itself: run this script once, commit the csv files.
Sources with a "history" entry also get one snapshot of their objects on 1 January of each year.
"""

import datetime
import json
import os
import sys
import time
from collections.abc import Callable

import osmnx as ox
import pandas as pd
import requests
from osmnx._errors import ResponseStatusCodeError

from berlin_bot.config import pdict
from berlin_bot.data_acquisition.domain.place_type import PlaceType

# Columns that are kept (if they exist for the downloaded objects)
KEEP = [
    "name",
    "cuisine",
    "brand",
    "operator",
    "access",
    "opening_hours",
    "wheelchair",
    "addr:postcode",
]

# osmnx itself retries 429, 502 and 504 responses; these are the failures it passes on
RETRY_ERRORS = (requests.RequestException, ResponseStatusCodeError)


def with_backoff[T](action: Callable[[], T], description: str) -> T:
    """Runs action; after a failed request waits first_wait_s, then twice as long each time"""
    attempts = pdict["download_attempts"]
    wait_s = pdict["download_first_wait_s"]
    for attempt in range(1, attempts + 1):
        try:
            return action()
        except RETRY_ERRORS as error:
            if attempt == attempts:
                raise
            print(f"  {description} failed ({error})")
            print(f"  try {attempt + 1} of {attempts} in {wait_s} s")
            time.sleep(wait_s)
            wait_s *= 2
    raise AssertionError("unreachable")


def fetch_points(place_type: PlaceType) -> pd.DataFrame:
    """Downloads all OSM objects of one place type (one point per object)"""
    gdf = with_backoff(
        lambda: ox.features_from_place("Berlin, Germany", tags=place_type.osm_tags),
        "Overpass request",
    )

    # The index is (element type, id). Turn it into normal columns "osm_type" and "osm_id".
    # Hint: gdf.reset_index(); the column names differ between osmnx versions
    # -> use gdf.columns[0], [1]
    gdf = gdf.reset_index()
    gdf = gdf.rename(columns={gdf.columns[0]: "osm_type", gdf.columns[1]: "osm_id"})

    # Nodes are points, ways / relations are polygons. We need ONE point per object:
    # centroid in a projected CRS (pdict["crs_metric"]), then back to lat / lon (pdict["crs_geo"]).
    # A centroid computed in degrees would be distorted, so it is computed in metres.
    centroids = gdf.geometry.to_crs(pdict["crs_metric"]).centroid.to_crs(pdict["crs_geo"])
    gdf["lat"] = centroids.y
    gdf["lon"] = centroids.x

    # Tags do not exist for every object. Add missing columns from KEEP and the category tag
    # (filled with pd.NA), so that later code never fails on a missing column.
    # dict.fromkeys drops repeats ("name" is also in KEEP) and keeps the order
    columns = list(
        dict.fromkeys(["osm_type", "osm_id", "name", "lat", "lon", *KEEP, place_type.category_tag])
    )
    for col in columns:
        if col not in gdf.columns:
            gdf[col] = pd.NA

    return pd.DataFrame(gdf[columns]).drop_duplicates(subset=["osm_type", "osm_id"])


def save(df: pd.DataFrame, file: str) -> None:
    os.makedirs("datasets", exist_ok=True)
    df.to_csv("datasets/" + file, sep=";", index=False, encoding="utf-8")


def download_source(place_type: PlaceType) -> None:
    """Stores the current objects of one place type as csv"""
    print("Downloading:", place_type.label, place_type.osm_tags)
    df = fetch_points(place_type)
    save(df, place_type.file)
    print("  saved", len(df), "objects to datasets/" + place_type.file)


def download_history(place_type: PlaceType, history_file: str, start_year: int) -> None:
    """Stores the objects of one place type on 1 January of each year as csv, with a column year.

    osmnx caches every finished request, so a run that fails continues at the failed year.
    """
    years = range(start_year, datetime.date.today().year + 1)
    print(f"Downloading history: {place_type.label}, {years[0]}-{years[-1]}")
    default_settings = ox.settings.overpass_settings
    frames = []
    try:
        for year in years:
            # [date:...] makes Overpass answer with the map as it was at that moment
            ox.settings.overpass_settings = (
                f'[out:json][timeout:{{timeout}}][date:"{year}-01-01T00:00:00Z"]{{maxsize}}'
            )
            df = fetch_points(place_type)
            df.insert(0, "year", year)
            frames.append(df)
            print(f"  {year}: {len(df)} objects")
    finally:
        ox.settings.overpass_settings = default_settings
    df = pd.concat(frames, ignore_index=True)
    save(df, history_file)
    print(f"  saved {len(df)} rows ({len(years)} years) to datasets/{history_file}")


def write_info(label):
    """Remember the download date per source (shown in the app)"""
    path = "datasets/" + pdict["file_info"]
    info = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            info = json.load(f)
    info[label] = datetime.date.today().isoformat()
    with open(path, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2)


def main():
    labels = sys.argv[1:] or list(pdict["sources"].keys())
    for label in labels:
        place_type = pdict["sources"][label]
        download_source(place_type)
        if place_type.history_file and place_type.history_start_year:
            download_history(place_type, place_type.history_file, place_type.history_start_year)
        write_info(label)


if __name__ == "__main__":
    main()
