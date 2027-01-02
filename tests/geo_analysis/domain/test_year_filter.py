from berlin_bot.geo_analysis.domain.year_filter import selectable_years


def test_selectable_years_leaves_out_this_year():
    result = selectable_years([2024, 2025, 2026], this_year=2026)

    assert result == [2024, 2025]
