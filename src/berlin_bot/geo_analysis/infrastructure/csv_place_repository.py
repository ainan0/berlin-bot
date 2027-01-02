import json
from pathlib import Path

import geopandas as gpd
import pandas as pd

from berlin_bot.data_acquisition.domain.place_type import PlaceType
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot
from berlin_bot.geo_analysis.infrastructure.near_pairs import count_near_duplicates
from berlin_bot.geo_analysis.infrastructure.spatial_join import assign_area


class CsvPlaceRepository:
    """Reads places and areas from the csv files in data_dir (written by download_osm)"""

    def __init__(
        self, data_dir: Path, postal_code_file: str, district_file: str, info_file: str, crs: str
    ):
        self.data_dir = data_dir
        self.area_files = {"PLZ": postal_code_file, "Bezirk": district_file}
        self.info_file = info_file
        self.crs = crs

    def areas(self, key: str) -> gpd.GeoDataFrame:
        """Polygons from WKT csv; an area split over several rows becomes one (Multi)Polygon"""
        df = pd.read_csv(self.data_dir / self.area_files[key], sep=";")
        geometry = gpd.GeoSeries.from_wkt(df["geometry"], crs=self.crs)
        gdf = gpd.GeoDataFrame(df[[key]], geometry=geometry)
        return gdf.dissolve(by=key, as_index=False)

    def snapshot(self, place_type: PlaceType, year: int | None) -> PlaceSnapshot:
        if year is None:
            places = self._read_places(place_type.file)
        else:
            places = self._read_places(self._history_file(place_type))
            places = places[places["year"] == year].reset_index(drop=True)
        for key in ["PLZ", "Bezirk"]:
            places = assign_area(places, self.areas(key), key)
        return PlaceSnapshot(place_type, year, places)

    def counts_per_year(self, place_type: PlaceType) -> pd.Series:
        history = pd.read_csv(self.data_dir / self._history_file(place_type), sep=";")
        return history.groupby("year").size()

    def has_data(self, place_type: PlaceType) -> bool:
        files = [place_type.file, place_type.history_file]
        return all((self.data_dir / file).exists() for file in files if file is not None)

    def download_date(self, place_type: PlaceType) -> str | None:
        path = self.data_dir / self.info_file
        if not path.exists():
            return None
        return json.loads(path.read_text(encoding="utf-8")).get(place_type.label)

    def count_near_duplicates(self, snapshot: PlaceSnapshot, distance_m: float) -> int:
        return count_near_duplicates(gpd.GeoDataFrame(snapshot.places), distance_m)

    def _history_file(self, place_type: PlaceType) -> str:
        if place_type.history_file is None:
            raise ValueError(f"{place_type.label} has no history")
        return place_type.history_file

    def _read_places(self, file: str) -> gpd.GeoDataFrame:
        """OSM csv -> GeoDataFrame of points; rows without coordinates are dropped"""
        df = pd.read_csv(self.data_dir / file, sep=";", dtype={"addr:postcode": str})
        df = df.dropna(subset=["lat", "lon"]).reset_index(drop=True)
        geometry = gpd.points_from_xy(df["lon"], df["lat"], crs=self.crs)
        return gpd.GeoDataFrame(df, geometry=geometry)
