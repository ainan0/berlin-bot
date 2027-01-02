from fake_place_repository import CLUBS, FakePlaceRepository

from berlin_bot.geo_analysis.application.show_snapshot import ShowSnapshot, SnapshotRequest


def test_show_snapshot_returns_the_key_figures():
    show_snapshot = ShowSnapshot(FakePlaceRepository())

    result = show_snapshot.execute(SnapshotRequest(CLUBS, None, "All", "Bezirk"))

    assert result.snapshot.count == 3
    assert (result.busiest_area, result.busiest_count) == ("Mitte", 2)
    assert result.empty_areas == 1


def test_show_snapshot_filters_the_places_but_not_the_quality_report():
    show_snapshot = ShowSnapshot(FakePlaceRepository())

    result = show_snapshot.execute(SnapshotRequest(CLUBS, None, "no", "Bezirk"))

    assert result.snapshot.count == 1
    assert result.quality.places == 3
