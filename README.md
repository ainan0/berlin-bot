
# Berlin's Club Scene Over Time

A Streamlit application for exploring the historical
development of Berlin's nightclub scene since 2013
using OpenStreetMap (OSM) data.

## Live Demo

[Open the Streamlit app](https://berlin-bot-group4.streamlit.app)

## Features

- Historical comparison of Berlin's nightclub scene
- Interactive map of newly mapped and no longer mapped clubs
- Visualization of long-term trends
- Spatial analysis by district and postal code (PLZ)
- Downloadable data tables
- AI chatbot powered by OpenRouter

## Setup

### Install dependencies

This project uses [uv](https://docs.astral.sh/uv/)
for dependency management.

```bash
uv sync
```

### Configure the chatbot

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Add your OpenRouter API key to the `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Never commit your API key to GitHub.

### Download OSM data (optional)

The datasets are included in the repository.
To download or update the OSM data, run:

```bash
uv run download-osm
```

The application does not call the Overpass API at runtime.

### Run the application

```bash
uv run berlin-bot
```

Open http://localhost:8501 in your browser.

## Project Structure

```text
berlin-bot/
├── datasets/              Historical OSM data and geographical data
├── src/berlin_bot/
│   ├── config.py          Application configuration
│   ├── download_osm.py     OSM data download
│   ├── app.py             Streamlit entry point
│   └── core/
│       ├── methods.py     Data analysis and visualization
│       └── chat.py        AI chatbot integration
├── .env.example           API key template
├── pyproject.toml         Project configuration
├── uv.lock                Dependency lockfile
└── README.md
```

## Technologies

Python, Streamlit, pandas, GeoPandas, OSMnx,
Folium, OpenRouter and uv.

## Data and Limitations

The application uses historical OpenStreetMap data.
Changes in mapped nightclubs do not necessarily
represent actual club openings or closures.

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)
(ODbL).

## Project Context

Developed as part of the OpenStreetMap
Geovisualization Berlin problem set.
