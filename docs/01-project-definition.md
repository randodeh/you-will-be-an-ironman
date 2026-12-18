# Project Definition

Using Newton's (2016) Project Definition template. Draft, 16/12/2026.

**Project name:** You Will Be an Ironman (YWBAI)

## Why am I doing this project?

- My training data is spread across different apps (Garmin, Strava, notes)
- None of them link it to my long-term goals, so I can't tell if I'm actually on track
- My goal is to complete an Ironman in 2028
- I want one place that uses my own data to show whether I'm on track for that goal and the races leading up to it

## What will I have at the end that I don't have now?

- A PostgreSQL database: goals, events (races), results, splits and activities
- A MongoDB database for the raw data
- An ETL pipeline:
  - Strava API (my runs and rides)
  - Race results (scraped or imported)
  - Data quality checks before loading
- A FastAPI backend:
  - CRUD endpoints for everything
  - At least 5 analytical endpoints (e.g. goal progress, predicted race time, weekly training by sport, target vs actual)
- A simple web dashboard that works on my phone
- An ER diagram, API docs (Swagger), a Postman collection and a README

## Will I deliver anything else?

- Element 1: proposal and presentation
- Element 2: technical report and 10-minute video
- PRD, project plan, risk log, issue log and change log
- User research: 3 interviews, a persona and a storyboard
- Tests and CI on GitHub

## What's not included?

- A native mobile app (maybe in the future)
- User accounts and social features
- AI coaching, training plans or medical advice
- Connecting to Garmin directly (it already syncs to Strava)
- Sleep and nutrition data
- Booking races

## Gaps, overlaps or changes

- Changed my topic from "future of tech" to this one (16/12/2026)
- I'm using UX methods (interviews, persona, storyboard) to decide what features to build
- My 2027 races happen after the deadline, so I won't have those results yet
- But I'll keep training through January, so the app will use live Strava data
- I also have a past race result to use (Victoria Park 10k, 12/12/2026)

## Assumptions

- The Strava API is free and its rate limits are fine for one person
- Garmin keeps syncing to Strava
- Race results can be collected legally (I'll check robots.txt and the terms, otherwise I'll import them manually)
- I can spend 3-4 hours a day on this (about 140-190 hours)
- I'll only use free and open-source tools
- I can interview 3 people before Christmas

## Problems I need to overcome

- Matching Strava activities to the right races (triathlons are split into swim, bike and run)
- Personal data and GDPR (my health data, and names in race results)
- APIs or websites changing or limiting access

## Conditions

- Element 1 due 26/01/2027, 2pm
- Element 2 due 02/02/2027, 2pm
- The brief requires: a database, an ETL pipeline, at least 5 data points, CRUD and analytical endpoints, a GitHub repo with a README, a 2000-word proposal and Harvard referencing
- Individual project, £0 budget

| Completed on | Completed by | Agreed by                                   |
| ------------ | ------------ | ------------------------------------------- |
| 16/12/2026   | Rand Odeh    | Kayalvizhi Jayavel (tutor), Slack, 18/12/2026 |
