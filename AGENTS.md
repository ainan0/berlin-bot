# AGENTS.md

Streamlit app that shows how Berlin's nightclub scene changed since 2013, based on OpenStreetMap data.

## Commands

Run all commands from the project root. Data paths like datasets/ are relative to it.

- uv sync: install dependencies
- uv run berlin-bot: start the app
- uv run download-osm: download the OSM data again
- uv run pytest: run the tests
- uv run ruff check, uv run ruff format, uv run pyright: lint, format, type check

## Structure

We follow domain-driven design, roughly.

- One package per bounded context under src/berlin_bot/.
- Inside a context, split the code into layers: domain, application, infrastructure.
- domain holds the model and the business rules. No Streamlit, no downloads, no file access. Input in, result out.
- application holds the use cases. They connect the domain with the infrastructure.
- infrastructure holds the I/O: downloads, files, map drawing, the LLM client.
- The Streamlit UI sits at the edge. It calls application code and only renders the results.
- Dependencies point inward: UI → application → domain. The domain imports nothing from the other layers.
- Dependency inversion: when the application needs I/O, it defines an interface (a Protocol) for it. Infrastructure implements that interface, and the composition root passes the implementation in. Tests pass a fake.
- Use the terms from the glossary in class and function names.

Note:

The current structure does not match cleanly yet. Refactoring and making it match will be part of the next task. Nevertheless, new code should follow these restraints.

## Separation of concerns

- One concern per module, class and function. A function computes, or loads, or renders, never all three.
- Keep Streamlit views thin. Compute numbers and texts in the domain, then render them in the view.
- No long inline blocks. If a block needs a comment as a heading, make it a function.
- Prefer clear, long names over short ones.

## Tests

- Write every test as arrange, act, assert, with the three parts easy to see.
- Existing code first gets characterization tests. They pin down the current behaviour before we refactor.
- New behaviour follows red, green, refactor: a failing test first, then the code, then clean up.
- Group the tests of a unit by kind: happy path, edge cases, errors, domain rules.
- tests/ mirrors the package layout. Domain tests need no Streamlit, no network and no files.
