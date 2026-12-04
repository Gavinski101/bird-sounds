-- Bird Sounds: feedback sent from Settings → Send feedback (v2.4.3).
-- Saved in the Supabase SQL editor as "19 - Feedback". Safe to run more than once.
-- Anyone (signed in or not) can ADD feedback; nobody can read, change or delete it except the
-- app owner (checked by the SHA-256 of the signed-in email, the same hash as OWNER_HASHES in
-- js/config.js), who reads it in the app (Settings → Feedback inbox) or with report 16.

create table if not exists public.feedback (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  user_id uuid default auth.uid() references auth.users (id) on delete cascade, -- deleting an account deletes its feedback
  message text not null check (char_length(btrim(message)) between 1 and 2000),
  reply_email text check (reply_email is null or char_length(reply_email) <= 200),
  details jsonb not null default '{}'::jsonb check (pg_column_size(details) < 3000)
);

-- Is the signed-in person the app owner? (Hash only: the owner's email is not in this file.)
create or replace function public.is_app_owner() returns boolean
language sql stable as $$
  select coalesce(encode(sha256(convert_to(lower(btrim(auth.jwt() ->> 'email')), 'UTF8')), 'hex')
    = any (array['fc9bf8fc95018ad76620f923d10fb4c6397e8cc8a7b995e4c99cbfc916a2099d']), false)
$$;

-- Spam guard: at most 30 messages an hour from everyone together, and 10 a day per account.
create or replace function public.feedback_limit() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if (select count(*) from public.feedback where created_at > now() - interval '1 hour') >= 30 then
    raise exception 'Too much feedback right now, please try again later';
  end if;
  if new.user_id is not null and (select count(*) from public.feedback
      where user_id = new.user_id and created_at > now() - interval '1 day') >= 10 then
    raise exception 'Too much feedback today, please try again tomorrow';
  end if;
  new.created_at := now();
  return new;
end $$;

drop trigger if exists feedback_limit on public.feedback;
create trigger feedback_limit before insert on public.feedback
  for each row execute function public.feedback_limit();

alter table public.feedback enable row level security;

drop policy if exists "anyone adds feedback" on public.feedback;
drop policy if exists "owner reads feedback" on public.feedback;

create policy "anyone adds feedback" on public.feedback
  for insert to anon, authenticated
  with check (user_id is null or user_id = (select auth.uid()));

create policy "owner reads feedback" on public.feedback
  for select to authenticated using ((select public.is_app_owner()));

revoke all on public.feedback from anon, authenticated;
grant insert (message, reply_email, details) on public.feedback to anon, authenticated;
grant select on public.feedback to authenticated;

-- CHECK (run after the above; should show 2 policies and the 6 columns):
-- select policyname, cmd, roles from pg_policies where tablename = 'feedback';
-- select column_name from information_schema.columns where table_name = 'feedback' order by ordinal_position;
-- After sending a test message from the app:
-- select created_at, message, reply_email, details->>'v' as version from public.feedback order by created_at desc limit 5;
