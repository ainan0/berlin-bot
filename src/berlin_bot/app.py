from pathlib import Path

from dotenv import load_dotenv

from berlin_bot.config import pdict
from berlin_bot.geo_analysis.application.compare_with_today import CompareWithToday
from berlin_bot.geo_analysis.application.show_snapshot import ShowSnapshot
from berlin_bot.geo_analysis.infrastructure.csv_place_repository import CsvPlaceRepository
from berlin_bot.ui.cached_repository import CachedPlaceRepository
from berlin_bot.ui.page import make_streamlit_app
from berlin_bot.ui.services import Services
from berlin_bot.ui.timer import timer
from berlin_bot.visualization.infrastructure.area_maps import make_area_map, make_net_change_map
from berlin_bot.visualization.infrastructure.place_maps import make_change_map, make_place_map
from berlin_bot.visualization.infrastructure.trend_chart import make_trend_chart

# API keys for the chat from .env (local). On Streamlit Community Cloud they come from st.secrets.
load_dotenv()


def make_services() -> Services:
    """Composition root: creates the adapters and use cases and connects them"""
    csv_repository = CsvPlaceRepository(
        data_dir=Path("datasets"),
        postal_code_file=pdict["file_plz"],
        district_file=pdict["file_dis"],
        info_file=pdict["file_info"],
        crs=pdict["crs_geo"],
    )
    repository = CachedPlaceRepository(csv_repository)
    return Services(
        repository=repository,
        show_snapshot=ShowSnapshot(repository),
        compare_with_today=CompareWithToday(repository),
        make_place_map=make_place_map,
        make_area_map=make_area_map,
        make_change_map=make_change_map,
        make_net_change_map=make_net_change_map,
        make_trend_chart=make_trend_chart,
    )


@timer
def main():
    """Main: Generation of Streamlit App for visualizing OpenStreetMap data in Berlin"""
    make_streamlit_app(pdict, make_services())


if __name__ == "__main__":
    main()
