# Layer map

- The table shows where the most important parts of the current code go.
- Target files are relative to src/berlin_bot/. The folder name tells the layer; ui/ holds the Streamlit code.
- function that is split gets one row for each part.

| # | Function / module | Target file | Split needed? |
|---|---|---|---|
| 1 | filter_category | geo_analysis/domain/filters.py | no, it only uses pandas |
| 2 | assign_area | geo_analysis/infrastructure/spatial_join.py | no, the whole function is a GeoPandas spatial join |
| 3 | make_place_map | visualization/infrastructure/place_maps.py | no, it only draws with Folium |
| 4 | prepare_source: st.cache_data | ui/cached_queries.py | yes, caching belongs to the interface |
| 5 | prepare_source: load places and check quality | geo_analysis/application/show_snapshot.py | yes, a use case calls the repository and the quality checks |
| 6 | quality_report: checks | geo_analysis/domain/quality_report.py | yes, the checks return numbers and do not read the config |
| 7 | quality_report: search for near-duplicates | geo_analysis/infrastructure/near_pairs.py | yes, reprojection and spatial join stay in the adapter |
| 8 | quality_report: labels and result texts | ui/quality_table.py | yes, the UI turns the numbers into a table |
| 9 | _change_view: load, filter and compare | geo_analysis/application/compare_with_today.py | yes, the use case returns one result object |
| 10 | _change_view: biggest loss and gain | geo_analysis/domain/place_change.py | yes, the key figures leave the view |
| 11 | _change_view: cards, tabs, tables | ui/change_view.py | yes, the view only renders the result |
| 12 | render_chat: widgets and chat history | ui/chat_panel.py | yes, only Streamlit code stays here |
| 13 | render_chat: build the messages | assistant/application/ask_chatbot.py | yes, a use case builds them and calls the LLMClient port |
| 14 | render_chat: OpenAI client | assistant/infrastructure/openrouter_client.py | yes, the adapter implements the LLMClient port |

_snapshot_view mixes the same layers as _change_view and is split in the same way.

## Package diagram

![Package diagram](assets/package-diagram.png)

- An arrow from A to B means that A may import B.
- Every layer may also import shared. 
- No other imports between layers are allowed.
- Domain doesnt import any of the other packages (except shared)
- app.py is the composition root, which means that it may import all other packages and drive the app
