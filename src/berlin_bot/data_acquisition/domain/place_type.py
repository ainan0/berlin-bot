from dataclasses import dataclass


@dataclass(frozen=True)
class PlaceType:
    """A kind of place in OpenStreetMap, like nightclubs, and the files that hold its data.

    The history file holds the places on 1 January of each year since history_start_year.
    Overpass keeps history only since September 2012."""

    label: str
    osm_tags: dict[str, bool | str | list[str]]
    file: str
    category_tag: str
    history_file: str | None = None
    history_start_year: int | None = None

    @property
    def has_history(self) -> bool:
        return self.history_file is not None
