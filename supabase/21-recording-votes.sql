-- Saved in the Supabase SQL editor as "21 - Recording votes". Safe to run more than once.

-- App v2.4.6 (user: early on, the few people who rate must be able to clear out bad recordings):
-- shared scores also return voters (people who rated or flagged a recording) and bad_votes
-- (people who flagged it or gave it 1-2 stars). The app now judges recordings by the share of
-- the people who RATED them, not of everyone who heard them. Same as snippet 20 otherwise
-- (it still includes the skips). The older versions (3, 10, 13, 14, 15, 18, 20) are in supabase/_archive: delete them from the SQL editor.

drop function if exists public.rec_scores();
create function public.rec_scores()
returns table (rec text, flags int, raters int, avg_stars numeric, right_answers int, wrong_answers int,
               plays int, waits int, wait_people int, size_kb int, play_people int, listen_secs int, listens int,
               skips int, skip_people int, voters int, bad_votes int)
language sql
stable
security definer
set search_path = ''
as $$
  -- fb = flags and star ratings count: everyone who saved privacy version 5+ (app v2.0.5: they
  -- are given on purpose) or who shares. sh = everything else: only accounts that share.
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
         -- voters: people who rated or flagged it; bad_votes: who flagged it or gave 1-2 stars (v2.4.6)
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

revoke all on function public.rec_scores() from public;
grant execute on function public.rec_scores() to anon, authenticated;

-- CHECK (the last two columns should be voters and bad_votes):
-- select rec, flags, raters, avg_stars, voters, bad_votes from public.rec_scores() where voters > 0 order by bad_votes desc limit 10;
