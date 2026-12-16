# Risk Log

A **risk** is something that *might* happen. If it does happen, it moves to the [Issue log](issue-log.md).
Scoring: Likelihood (L) and Impact (I) from 1 (low) to 3 (high). **Score = L × I.** Review every sprint.

| ID | Raised | Risk | L | I | Score | Mitigation | Status |
|---|---|---|---|---|---|---|---|
| R02 | 16/12/2026 | **Scope creep:** adding features beyond the plan | 3 | 2 | **6** | MoSCoW priorities in the PRD; every change goes through the change log | Open |
| R03 | 16/12/2026 | **GPS data quality:** speed spikes, missing segments, indoor activities with no GPS | 3 | 2 | **6** | 7 data quality tests in the ETL; plausibility rules (e.g. maximum running speed); flag rather than delete | **Occurred, see I01** |
| R04 | 16/12/2026 | **Personal data (UK GDPR):** my health data, interviewees' data, and names in scraped results | 2 | 3 | **6** | Remove names during transformation; anonymised interview summaries only; raw notes gitignored; consent from interviewees | Open |
| R05 | 16/12/2026 | **Secrets leaked** to GitHub (Strava client secret, tokens) | 2 | 3 | **6** | `.env` is gitignored and `.env.example` documents the variables; check before every commit | Open |
| R06 | 16/12/2026 | **Strava API** rate limits, changes to terms, or loss of access. Limits for my app: 100 read requests per 15 min / 1,000 per day; only 1 athlete can connect | 1 | 3 | **3** | My full history is about 70 activities, so a first full sync fits in one 15-minute window; store raw JSON in MongoDB so it is never fetched twice; incremental sync; manual Strava data export as a fallback | Open |
| R07 | 16/12/2026 | **Race results site** blocks scraping or its terms forbid it | 2 | 2 | **4** | Check robots.txt and terms first; fallback to a manual CSV import of my own results | Open |
| R08 | 16/12/2026 | **Using two databases** (PostgreSQL + MongoDB) adds complexity | 2 | 2 | **4** | MongoDB only stores raw data; fallback to PostgreSQL JSONB if it slows progress | Open |
| R09 | 16/12/2026 | **Interview bias:** interviewees are family and friends (a convenience sample) | 2 | 1 | **2** | Purposive sample: 3 target users (my sister, an athlete, + 2 runners from UAL Run Club / TrailFam) (see [Project plan](02-project-plan.md)); neutral, open questions; acknowledge as a limitation in the report | Open |
| R10 | 16/12/2026 | **Illness, injury or other commitments** reduce available time | 2 | 2 | **4** | Contingency days in the plan; prioritise Must-have items | Open |
| R11 | 16/12/2026 | **Trademark:** the "IRONMAN" name is owned by The IRONMAN Group | 1 | 1 | **1** | Non-commercial student project; disclaimer in the README; rename if ever released | Mitigated (disclaimer added to README) |
