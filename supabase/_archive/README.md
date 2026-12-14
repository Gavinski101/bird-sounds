# Archived snippets: delete these from the Supabase SQL editor

These snippets are replaced by newer ones. Running one again would put back an older version of
the shared-totals function `rec_scores()` (dropping newer columns such as skips and votes).

| Archived snippet | Replaced by |
|---|---|
| 3 - Shared recording scores | 21 - Recording votes |
| 10 - Only count people who share | 22 (recording scores) and 9 (bird difficulty, identical copy) |
| 13 - Shared load times | 22 |
| 14 - Slow recordings by share of people | 22 |
| 15 - Listening time | 22 |
| 18 - Flags and ratings from everyone | 22 |
| 20 - Recording skips | 22 |
| 21 - Recording votes | 22 (same totals, cached every 15 minutes: 21 timed out) |

Deleting a saved snippet in Supabase doesn't change the database: the functions they created stay.
