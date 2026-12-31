import pandas as pd


def _split_values(series: pd.Series) -> pd.Series:
    """'italian;pizza' -> ['italian', 'pizza'] (empty list if missing)"""
    return (
        series.fillna("")
        .astype(str)
        .str.split(";")
        .apply(lambda v: [x.strip() for x in v if x.strip()])
    )


def category_options(places: pd.DataFrame, col: str, n: int = 10) -> list[str]:
    """The n most frequent values of a (multi-valued) attribute, for the dependent menu"""
    if col not in places.columns:
        return []
    values = _split_values(places[col]).explode().dropna()
    return values.value_counts().head(n).index.tolist()


def filter_category(places: pd.DataFrame, col: str, category: str) -> pd.DataFrame:
    """Keeps objects that have <category> among their values
    (cuisine=italian;pizza counts for both)"""
    if category == "All":
        return places
    has_category = _split_values(places[col]).apply(lambda values: category in values)
    return places[has_category]
