-- Saved in the Supabase SQL editor as "22 - Recording scores cached". Safe to run more than once.
-- Run it as ONE block (Run all). Supersedes 21 (move 21 to the archive / delete it from the SQL editor).

-- Found 2026-12-14: rec_scores() (snippet 21) was failing with "canceling statement due to statement
-- timeout" for every app user: it totals every account's recordings on each call, and the app's role
-- may only run a query for a few seconds. So the app got no shared ratings, flags or load times.
-- Now the totals are worked out every 15 minutes in the background (pg_cron) into a cached table,
-- and rec_scores() just reads that table: same columns, answers at once.

-- 1. The calculation itself (same as snippet 21), no longer callable by the app.
drop function if exists public.rec_scores_compute() cascade;
create function public.rec_scores_compute()
returns table (rec text, flags int, raters int, avg_stars numeric, right_answers int, wrong_answers int,
               plays int, waits int, wait_people int, size_kb int, play_people int, listen_secs int, listens int,
               skips int, skip_people int, voters int, bad_votes int)
language sql
stable
security definer
set search_path = ''
as $$
  with p as (
    select data,
           coalesce(data->'prefs'->'privacy'->>'share' = 'true', false) as sh,
           coalesce(data->'prefs'->'privacy'->>'share' = 'true', false)
             or coalesce(data->'prefs'->'privacy'->>'v', '') ~ '^([5-9]|[1-9][0-9]+)$' as fb
    from public.progress
  )
  select r.key,
         (count(*) filter (where p.fb and coalesce(r.value->>'flag', '') <> ''))::int,
         (count(*) filter (where p.fb and r.value->>'stars' ~ '^[1-5]$'))::int,
         round(avg(case when p.fb and r.value->>'stars' ~ '^[1-5]$' then (r.value->>'stars')::numeric end), 2),
         coalesce(sum(case when p.sh and r.value->>'ok' ~ '^[0-9]+$' then (r.value->>'ok')::int end), 0)::int,
         coalesce(sum(case when p.sh and r.value->>'no' ~ '^[0-9]+$' then (r.value->>'no')::int end), 0)::int,
         (coalesce(sum(case when p.sh and r.value->>'pw' ~ '^[0-9]+$' then (r.value->>'pw')::int end), 0)
          + coalesce(sum(case when p.sh and r.value->>'lw' ~ '^[0-9]+$' then (r.value->>'lw')::int end), 0))::int,
         coalesce(sum(case when p.sh and r.value->>'lw' ~ '^[0-9]+$' then (r.value->>'lw')::int end), 0)::int,
         (count(*) filter (where p.sh and r.value->>'lw' ~ '^[1-9][0-9]*$'))::int,
         (max(case when p.sh and r.value->>'sz' ~ '^[0-9]+$' then (r.value->>'sz')::bigint end) / 1024)::int,
         (count(*) filter (where p.sh and (r.value->>'pw' ~ '^[1-9][0-9]*$' or r.value->>'lw' ~ '^[1-9][0-9]*$')))::int,
         coalesce(sum(case when p.sh and r.value->>'ls' ~ '^[0-9]+$' then (r.value->>'ls')::int end), 0)::int,
         coalesce(sum(case when p.sh and r.value->>'lc' ~ '^[0-9]+$' then (r.value->>'lc')::int end), 0)::int,
         coalesce(sum(case when p.sh and r.value->>'sk' ~ '^[0-9]+$' then (r.value->>'sk')::int end), 0)::int,
         (count(*) filter (where p.sh and r.value->>'sk' ~ '^[1-9][0-9]*$'))::int,
         (count(*) filter (where p.fb and (coalesce(r.value->>'flag', '') <> '' or r.value->>'stars' ~ '^[1-5]$')))::int,
         (count(*) filter (where p.fb and (coalesce(r.value->>'flag', '') <> '' or r.value->>'stars' ~ '^[12]$')))::int
  from p
  cross join lateral jsonb_each(case when jsonb_typeof(p.data->'recs') = 'object' then p.data->'recs' else '{}'::jsonb end) r
  where (p.sh or p.fb) and jsonb_typeof(r.value) = 'object'
  group by r.key
  having count(*) filter (where (p.fb and (coalesce(r.value->>'flag', '') <> '' or r.value->>'stars' ~ '^[1-5]$'))
                             or (p.sh and (r.value->>'ok' ~ '^[0-9]+$' or r.value->>'no' ~ '^[0-9]+$'
                                           or r.value->>'pw' ~ '^[0-9]+$' or r.value->>'lw' ~ '^[0-9]+$'
                                           or r.value->>'lc' ~ '^[0-9]+$' or r.value->>'sk' ~ '^[0-9]+$'))) > 0;
$$;
revoke all on function public.rec_scores_compute() from public, anon, authenticated;

-- 2. The cached totals (only readable through rec_scores()).
create materialized view public.rec_scores_cache as select * from public.rec_scores_compute();
create unique index rec_scores_cache_rec on public.rec_scores_cache (rec);
revoke all on public.rec_scores_cache from public, anon, authenticated;

-- 3. What the app calls: same name and columns as before, reads the cache.
drop function if exists public.rec_scores();
create function public.rec_scores()
returns table (rec text, flags int, raters int, avg_stars numeric, right_answers int, wrong_answers int,
               plays int, waits int, wait_people int, size_kb int, play_people int, listen_secs int, listens int,
               skips int, skip_people int, voters int, bad_votes int)
language sql
stable
security definer
set search_path = ''
as $$ select * from public.rec_scores_cache; $$;
revoke all on function public.rec_scores() from public;
grant execute on function public.rec_scores() to anon, authenticated;

-- 4. Refresh every 15 minutes (pg_cron is built into Supabase; this turns it on if it isn't yet).
create extension if not exists pg_cron;
select cron.schedule('refresh-rec-scores', '*/15 * * * *', 'refresh materialized view concurrently public.rec_scores_cache');

-- CHECKS (run one at a time after the block above):
-- a) the cache has rows (a few thousand expected):
--    select count(*) from public.rec_scores();
-- b) the refresh job is there, every 15 minutes:
--    select jobname, schedule, active from cron.job where jobname = 'refresh-rec-scores';
-- c) after 15+ minutes, the last refresh succeeded:
--    select status, start_time, end_time from cron.job_run_details where command like '%rec_scores_cache%' order by start_time desc limit 3;
