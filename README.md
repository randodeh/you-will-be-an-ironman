# You Will Be an Ironman (YWBAI)

A backend that connects personal training data to a long-term goal and the milestone events on the way to it. It answers one question: *am I on track?*

The first use case is a real one which is building up from a first run (October 2026) to a full IRONMAN in 2028, through a 2027 season of milestone events (a half marathon, a relay, a trail run, a short-course triathlon, a 70.3 and more).

> Status: **Sprint 0, project definition and setup.** This README will grow with the project.

## What it does (planned)

- **Gets data** from the Strava API (OAuth 2.0) and by scraping public race results
- **Stores the raw data** in MongoDB, then **cleans and validates it** (the 7 data quality tests) into PostgreSQL
- **Serves a REST API** (FastAPI) with CRUD endpoints for goals, events, results and activities, plus analytical endpoints (goal progress, event readiness and predicted finish time, training volume, target vs actual)

## Project structure

```
app/        FastAPI application (API layer)
etl/        Extract, transform, load: Strava client, scrapers, validation
db/         PostgreSQL schema, migrations, seed data
tests/      Automated tests (pytest)
docs/       Project management documents (definition, PRD, plan, logs)
research/   User research (anonymised summaries only)
```

## Setup

*Coming in Sprint 2.* Requirements: Python 3.12, PostgreSQL, MongoDB (or Docker).

```bash
cp .env.example .env   # then add your Strava API credentials
```

## Project documents

- [Project Definition](docs/01-project-definition.md) · [Project Plan](docs/02-project-plan.md)
- [Change log](docs/change-log.md) · [Risk log](docs/risk-log.md) · [Issue log](docs/issue-log.md)

---

*A student project for UAL BSc Data Science & AI, Critical Project 3. Not affiliated with or endorsed by The IRONMAN Group. "IRONMAN" is a registered trademark of its owner and is used here only to describe the goal.*
