# Bounded contexts

Each context is one package under src/berlin_bot/.

| Context | Holds |
|---|---|
| data_acquisition | Download of OSM data and its history from Overpass |
| geo_analysis | Filters, aggregation per area, comparison over time, data quality |
| visualization | Maps and the Streamlit views |
| assistant | The chatbot and the context it gets |

## Context map

![Context map](assets/context-map.png)

Arrows point in the direction the data flows. Dashed boxes are external systems.

- OpenStreetMap delivers the raw data to data_acquisition through the Overpass API.
- data_acquisition delivers the OSM files to geo_analysis.
- geo_analysis delivers the indicators and changes per area to visualization.
- visualization delivers the selected view and its numbers to assistant.
- The LLM provider generates the answers of assistant.
