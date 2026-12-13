# Sequence Diagram

## Find Nearest Clubs

The diagram shows how a user can find the nearest nightclubs
by entering a postal code.

```mermaid
sequenceDiagram
    actor User as Clubgoer
    participant App as Streamlit App
    participant Repo as PlaceRepository
    participant Snapshot as PlaceSnapshot

    User->>App: Enter postal code
    App->>Repo: areas("PLZ")
    Repo-->>App: Postal code areas
    App->>App: Determine location from postal code

    App->>Repo: snapshot(place_type, None)
    Repo-->>App: PlaceSnapshot

    App->>Snapshot: nearest(lat, lon, n)
    Snapshot->>Snapshot: Calculate distances
    Snapshot->>Snapshot: Rank clubs by distance
    Snapshot-->>App: List of nearest places

    App-->>User: Display nearest clubs
```

The nearest club search is a planned feature.
The method nearest() will return the closest n clubs
based on the location associated with the entered postal code.