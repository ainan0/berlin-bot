import pandas as pd

from berlin_bot.geo_analysis.domain.quality_report import QualityReport, check_quality


def test_check_quality_counts_the_problems():
    # Two clubs in Berlin, and one without a name far outside
    places = pd.DataFrame(
        {
            "name": ["Club A", "Club A", None],
            "wheelchair": ["yes", None, None],
            "addr:postcode": ["10115", "10999", None],
            "PLZ": [10115, 10115, None],
            "lat": [52.55, 52.55, 50.0],
            "lon": [13.35, 13.35, 10.0],
        }
    )
    postal_codes = pd.Series([10115, 10999])

    report = check_quality(places, postal_codes, "wheelchair", near_duplicates=2)

    assert report == QualityReport(
        places=3,
        without_name=1,
        without_category=2,
        near_duplicates=2,
        outside_berlin=1,
        implausible_coordinates=1,
        with_postcode=2,
        comparable_postcodes=2,
        matching_postcodes=1,
        areas=2,
        empty_areas=1,
    )
