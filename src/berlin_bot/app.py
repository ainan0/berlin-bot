from pathlib import Path

from dotenv import load_dotenv

from berlin_bot.config import pdict
from berlin_bot.core import HelperTools as ht
from berlin_bot.core import methods as m1
from berlin_bot.geo_analysis.application.compare_with_today import CompareWithToday
from berlin_bot.geo_analysis.application.show_snapshot import ShowSnapshot
from berlin_bot.geo_analysis.infrastructure.csv_place_repository import CsvPlaceRepository
from berlin_bot.ui.cached_repository import CachedPlaceRepository

# API keys for the chat from .env (local). On Streamlit Community Cloud they come from st.secrets.
load_dotenv()


# -----------------------------------------------------------------------------
@ht.timer
def main():
    """Main: Generation of Streamlit App for visualizing OpenStreetMap data in Berlin"""
    csv_repository = CsvPlaceRepository(
        Path("datasets"), pdict["file_plz"], pdict["file_dis"], pdict["crs_geo"]
    )
    repository = CachedPlaceRepository(csv_repository)
    m1.make_streamlit_app(pdict, repository, ShowSnapshot(repository), CompareWithToday(repository))


if __name__ == "__main__":
    main()
