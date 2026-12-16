# Issue Log

An **issue** is a problem that *has already happened* and needs action. Many start as risks in the [Risk log](risk-log.md).

| ID | Raised | Issue | Evidence | Action | Owner | Status |
|---|---|---|---|---|---|---|
| I01 | 16/12/2026 | GPS speed spikes in Strava running data (from R03) | Several runs show a max speed of 50+ km/h (a max pace of about 1:08/km), which is impossible on foot. Treadmill and indoor rides have no GPS (max speed = 0). Some activities have large gaps between elapsed and moving time | Add a plausibility rule to the ETL: flag runs whose max speed is above a set threshold; treat indoor activities separately; use moving time for pace | Self | Open |
| I02 | 16/12/2026 | Races are not tagged as races in Strava | A search for the RACE tag returned 0 activities, even though the Victoria Park 10k (12/12/2026) was a confirmed RunThrough event | Match events to activities by date and distance in the ETL, not by tag | Self | Open |
| I03 | 16/12/2026 | RunThrough's live results site blocks automated requests (from R07) | results.runthrough.co.uk returned 403 to an automated fetch. DevTools check: the rankings site uses an API (api.runthroughrankings.com), but it is undocumented, needs my personal login token (expires hourly), only accepts requests from its own website, and returns other runners' names | Don't use the API: a marker couldn't run it without my login, and it raises GDPR issues. Instead, put my own race results in a CSV (my rows only) and load it through the ETL. This also works for bike and tri events that aren't on RunThrough | Self | Decided, CSV to build in Sprint 2 |
| I04 | 16/12/2026 | Strava activity descriptions can contain other people's names | One social run description names the person I ran with | Don't store the description field (or strip names in the ETL) and never show it in the API or the demo | Self | Open |
