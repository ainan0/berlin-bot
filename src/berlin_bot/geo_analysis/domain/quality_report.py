from dataclasses import dataclass

import pandas as pd

NEAR_DUPLICATE_DISTANCE_M = 10
# Coordinates outside this box cannot be in Berlin
BERLIN_LAT = (52.3, 52.7)
BERLIN_LON = (13.0, 13.8)


@dataclass(frozen=True)
class QualityReport:
    """How many places of one snapshot have which problem"""

    places: int
    without_name: int
    without_category: int | None  # None when the places have no column for the category tag
    near_duplicates: int
    outside_berlin: int
    implausible_coordinates: int
    with_postcode: int
    comparable_postcodes: int  # places with both a postcode in OSM and a PLZ from the spatial join
    matching_postcodes: int
    areas: int
    empty_areas: int


def is_missing(series: pd.Series) -> pd.Series:
    """True for NaN and for empty or blank strings"""
    return series.isna() | (series.astype(str).str.strip() == "")


def check_quality(
    places: pd.DataFrame, postal_codes: pd.Series, category_tag: str, near_duplicates: int
) -> QualityReport:
    """Checks the places of one snapshot. postal_codes: the PLZ of all areas in Berlin."""
    without_category = None
    if category_tag in places.columns:
        without_category = int(is_missing(places[category_tag]).sum())

    plausible = places["lat"].between(*BERLIN_LAT) & places["lon"].between(*BERLIN_LON)

    has_postcode = ~is_missing(places["addr:postcode"])
    comparable = places[has_postcode & places["PLZ"].notna()]
    joined_plz = comparable["PLZ"].astype(int).astype(str)
    matching = comparable["addr:postcode"].str.strip() == joined_plz

    used_postal_codes = places["PLZ"].dropna().astype(int)
    return QualityReport(
        places=len(places),
        without_name=int(is_missing(places["name"]).sum()),
        without_category=without_category,
        near_duplicates=near_duplicates,
        outside_berlin=int(places["PLZ"].isna().sum()),
        implausible_coordinates=int((~plausible).sum()),
        with_postcode=int(has_postcode.sum()),
        comparable_postcodes=len(comparable),
        matching_postcodes=int(matching.sum()),
        areas=len(postal_codes),
        empty_areas=int((~postal_codes.isin(used_postal_codes)).sum()),
    )
