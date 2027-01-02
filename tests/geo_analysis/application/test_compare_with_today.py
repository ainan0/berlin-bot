from fake_place_repository import CLUBS, FakePlaceRepository

from berlin_bot.geo_analysis.application.compare_with_today import (
    CompareRequest,
    CompareWithToday,
)


def test_compare_with_today_returns_the_changes():
    compare_with_today = CompareWithToday(FakePlaceRepository())

    result = compare_with_today.execute(CompareRequest(CLUBS, 2018, "All", "Bezirk"))

    assert list(result.change.gone["osm_id"]) == [4, 5]
    assert list(result.change.new["osm_id"]) == [2, 3]
    assert result.biggest_loss == ("Mitte", -1)
    assert result.biggest_gain == ("Pankow", 1)


def test_compare_with_today_has_no_biggest_gain_when_no_area_gained_places():
    compare_with_today = CompareWithToday(FakePlaceRepository())

    result = compare_with_today.execute(CompareRequest(CLUBS, 2018, "no", "Bezirk"))

    assert result.biggest_loss is None
    assert result.biggest_gain is None
