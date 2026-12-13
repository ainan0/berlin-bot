# Berlin's Club Scene Over Time

A Streamlit application for exploring the historical
development of Berlin's nightclub scene since 2013
using OpenStreetMap (OSM) data.

## Live Demo

[Open the Streamlit app](https://berlin-bot-group4.streamlit.app)

## Features

- All clubs of a chosen year, or a comparison of that year with today
- Interactive map of newly mapped and no longer mapped clubs
- Visualization of long-term trends
- Spatial analysis by district and postal code (PLZ)
- Explore view for other places, like restaurants and pharmacies
- Downloadable data tables
- AI chatbot powered by OpenRouter

## Planned Features

- Find the nearest nightclubs based on a postal code
- Interactive trend map showing geographical changes in Berlin's club scene over time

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

Open [http://localhost:8501](http://localhost:8501) in your browser.

## Running Tests

The project uses pytest for unit testing.

Run the tests from the project root:

```bash
uv run pytest
```

The tests are located in `tests/` and mirror the package
structure under `src/berlin_bot/`.

The first unit test checks whether category filtering
correctly handles multiple category values.

## Project Structure

The code follows domain-driven design, with one package per bounded context.
See [AGENTS.md](AGENTS.md) for the rules.

```text
berlin-bot/
├── datasets/                OSM data and area geometries
├── docs/                    Project documentation and diagrams
├── src/berlin_bot/
│   ├── app.py               Streamlit entry point, wires the parts together
│   ├── launcher.py          Starts Streamlit for uv run berlin-bot
│   ├── config.py            Application configuration
│   ├── data_acquisition/    Download of the OSM data
│   ├── geo_analysis/        Snapshots, changes and areas
│   │   └── domain/          Domain logic and filters
│   ├── visualization/       Maps and views (being moved here from core/)
│   ├── assistant/           Chatbot (being moved here from core/)
│   └── core/
│       ├── methods.py       Streamlit views and maps
│       └── chat.py          AI chatbot integration
├── tests/                   Unit tests
│   └── geo_analysis/
│       └── domain/
│           └── test_filters.py
├── AGENTS.md                Rules for structure and tests
├── .env.example             API key template
├── pyproject.toml           Project configuration
├── README.md                Project overview and instructions
└── uv.lock                  Dependency lockfile
```

## Documentation

- [Bounded contexts and context map](docs/bounded-contexts.md)
- [Class diagram](docs/classes.md)
- [Event storming board](docs/assets/Eventstorming.pdf)
- [Glossary](docs/glossary.md)
- [Sequence diagram](docs/sequence-diagram.md)

## Technologies

Python, Streamlit, pandas, GeoPandas, OSMnx,
Folium, OpenRouter, pytest and uv.

## Data and Limitations

The application uses historical OpenStreetMap data.
Changes in mapped nightclubs do not necessarily
represent actual club openings or closures.

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)
(ODbL).

## Project Context

Developed as part of the OpenStreetMap
Geovisualization Berlin problem set.
