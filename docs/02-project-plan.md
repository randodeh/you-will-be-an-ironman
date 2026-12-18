# Project Plan

Draft, 16/12/2026.

## How I'm working

- Agile (Scrum), with 1-week sprints
- Logs (change, risk and issue) updated at the end of every sprint
- 3-4 hours a day, about 140-190 hours in total
- Element 1 due 26/01/2027, Element 2 due 02/02/2027

## Sprints

| Sprint | Dates        | What I'm doing                                                            |
| ------ | ------------ | ------------------------------------------------------------------------- |
| 0      | 16-20 Dec    | Project definition, repo setup, register the Strava API app, survey, 3 interviews |
| 1      | 21-27 Dec    | Persona, storyboard, user stories, research questions, ER diagram, PRD with success criteria |
| 2      | 28 Dec-3 Jan | ETL: Strava to MongoDB to PostgreSQL, race results, data quality checks   |
| 3      | 4-10 Jan     | API: CRUD and analytical endpoints, Postman                               |
| 4      | 11-17 Jan    | Tests, CI, web dashboard                                                  |
| 5      | 18-25 Jan    | Finish the proposal (sections 1-4 and 6) and presentation                 |
| 6      | 26 Jan-1 Feb | Add section 5 (implementation) to the proposal, table linking endpoints to requirements, database export, README, video, submit |

- Element 2 goes in the same document as the proposal: sections 1 Introduction, 2 Background, 3 Plan, 4 Methodology, 5 Implementation, 6 References
- The database has to be submitted too: export Postgres and MongoDB with the GPS data removed
- The success criteria in the PRD are what I'll check the project against at the end

- "Sprint 0" is a setup sprint. It's not in the official Scrum Guide, but it's common practice
- I'll write the proposal as I go, not all at the end

## Interviews

- 3 people, about 20 minutes each
- My sister: an athlete
- 2 runners from UAL Run Club or TrailFam running club
- All 3 train and have goals, so they're my target users
- Limitation: a small sample, I know some of them, and they're all athletes
- I'll ask for consent first, and only upload anonymised notes

## Priorities (MoSCoW)

- **Must:** goals, events, results and activities; Strava ETL; race results; CRUD; at least 5 analytical endpoints; ER diagram; README; tests
- **Should:** predicted race time; registration deadlines; API key login; CI; web dashboard
- **Could:** Redis caching; deploying online; habit tracking
- **Won't:** mobile app; social features; AI coaching
