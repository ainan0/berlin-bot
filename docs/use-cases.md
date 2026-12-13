# Use case diagram

![Use case diagram](assets/use-case-diagram.png)

The diagram shows who uses the app and for what. The source file is `assets/use-case-diagram.drawio` (open it with draw.io).

## Actors

| Actor | Who it is |
|---|---|
| Party people | People who go out and want to find clubs |
| Journalist | Someone who writes about the club scene and needs facts and trends |
| Maintainer | A team member who downloads the OSM data again |
| LLM provider (OpenRouter) | External system that generates the chatbot answers |
| OpenStreetMap (Overpass API) | External system that delivers the OSM data |

## Use cases

- **Blue:** functions the app has today (select a year, compare with today, trend chart, clubs per district or PLZ, data table, chatbot, explore other places, download OSM data).
- **Orange:** our two priorities from Step 2.
  - **Priority 1, Find nearest clubs:** used by party people.
  - **Priority 2, Check chatbot numbers:** «include» means that every time someone asks the chatbot, the app also checks the numbers in the answer.

The names match our Event Storming board (Party people, Journalist, nearest clubs, ask chatbot, trend chart).
