import pandas as pd

from berlin_bot.geo_analysis.domain.quality_report import NEAR_DUPLICATE_DISTANCE_M, QualityReport


def _count_and_share(count: int, total: int) -> str:
    """'12 (3.4 %)'; the share is left out when there is nothing to divide by"""
    if total == 0:
        return str(count)
    return f"{count} ({count / total * 100:.1f} %)"


def make_quality_table(report: QualityReport, category_tag: str) -> pd.DataFrame:
    """The quality report as a table with one row per check"""
    total = report.places
    rows = [
        ("Number of objects", str(total)),
        ("Without name", _count_and_share(report.without_name, total)),
    ]
    if report.without_category is not None:
        rows.append((f"Without {category_tag}", _count_and_share(report.without_category, total)))
    rows += [
        (
            f"Near-duplicates (same name, < {NEAR_DUPLICATE_DISTANCE_M} m)",
            _count_and_share(report.near_duplicates, total),
        ),
        ("Outside Berlin (no PLZ area)", _count_and_share(report.outside_berlin, total)),
        ("Implausible coordinates", _count_and_share(report.implausible_coordinates, total)),
        ("With addr:postcode", _count_and_share(report.with_postcode, total)),
        (
            "addr:postcode equals PLZ of the join",
            _count_and_share(report.matching_postcodes, report.comparable_postcodes),
        ),
        ("PLZ areas without any object", _count_and_share(report.empty_areas, report.areas)),
    ]
    return pd.DataFrame(rows, columns=["Check", "Result"])
