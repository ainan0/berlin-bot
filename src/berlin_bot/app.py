from pathlib import Path

from dotenv import load_dotenv

from berlin_bot.config import pdict
from berlin_bot.core import HelperTools as ht
from berlin_bot.core import methods as m1
from berlin_bot.geo_analysis.infrastructure.csv_place_repository import CsvPlaceRepository

# API keys for the chat from .env (local). On Streamlit Community Cloud they come from st.secrets.
load_dotenv()


# -----------------------------------------------------------------------------
@ht.timer
def main():
    """Main: Generation of Streamlit App for visualizing OpenStreetMap data in Berlin"""
    repository = CsvPlaceRepository(
        Path("datasets"), pdict["file_plz"], pdict["file_dis"], pdict["crs_geo"]
    )
    m1.make_streamlit_app(pdict, repository)


if __name__ == "__main__":
    main()
