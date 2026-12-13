# Step 2: What we develop next

We listed ideas from our Event Storming board, from the problem set and from our own thinking.
Then we rated each idea for **value for the users** and **effort for our team** (high, medium, low).

## Candidate functionalities

| Functionality | Where the idea comes from | Value | Effort |
|---|---|---|---|
| **Find the nearest clubs to my postal code** | Board: "Enter PLZ" → "Nearest clubs are shown" | High | Medium |
| **Check the numbers in chatbot answers** | Board hotspot: "Can the chatbot invent numbers?" | High | Medium |
| Show clubs that are open at a given time | Board: "Enter a specific time" → "Open clubs are shown" | High | High |
| Compare two districts side by side | Problem set ideas | Medium | Medium |

We did not choose "open at a given time": only 55 of 138 clubs have opening hours in OSM,
and the hours are free text. Our board already marked it as difficult.
We did not choose "compare two districts": the per-district tab already shows all districts in one table.

## Our priorities

### Priority 1: Find the nearest clubs

> **As a** party person, **I want to** enter my postal code and see the nearest clubs,
> **so that** I can quickly find a club close to me.

**Why this one?** It is the first event on our board and it is useful for normal users, not only for analysts.
It needs only data we already have, and our class diagram already plans `PlaceSnapshot.nearest()`.

How it works: the user types a PLZ, the app takes the centre of this PLZ area,
calculates the distance to every club (in metres) and shows the 5 nearest clubs in a list and on the map.

### Priority 2: Check the numbers in chatbot answers

> **As a** journalist, **I want** the app to check the numbers in the chatbot answer against our data table,
> **so that** I do not publish a wrong number.

**Why this one?** It answers the hotspot on our board ("Can the chatbot invent numbers?").
LLM answers can sound sure and still be wrong. A journalist needs numbers they can trust.

How it works: after the chatbot answers, the app finds all numbers in the answer
and looks for them in the data table. If a number is not in the table, the app shows a warning under the answer.
