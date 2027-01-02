def selectable_years(years: list[int], this_year: int) -> list[int]:
    """The years the user can choose. This year is left out, because its snapshot of
    1 January is almost the same as today."""
    return [int(year) for year in years if int(year) < this_year]
