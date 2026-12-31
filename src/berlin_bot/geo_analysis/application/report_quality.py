from berlin_bot.geo_analysis.application.place_repository import PlaceRepository
from berlin_bot.geo_analysis.domain.place_snapshot import PlaceSnapshot
from berlin_bot.geo_analysis.domain.quality_report import (
    NEAR_DUPLICATE_DISTANCE_M,
    QualityReport,
    check_quality,
)


def report_quality(repository: PlaceRepository, snapshot: PlaceSnapshot) -> QualityReport:
    """Quality report of one snapshot"""
    near_duplicates = repository.count_near_duplicates(snapshot, NEAR_DUPLICATE_DISTANCE_M)
    postal_codes = repository.areas("PLZ")["PLZ"]
    category_tag = snapshot.place_type.category_tag
    return check_quality(snapshot.places, postal_codes, category_tag, near_duplicates)
