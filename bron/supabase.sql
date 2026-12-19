-- Eenmalig uitvoeren in Supabase: SQL Editor → New query → plakken → Run.
-- Eén rij per account met de hele voortgang als JSON. Iedereen kan alleen zijn eigen rij zien en wijzigen.
create table if not exists public.progress (
  user_id    uuid primary key references auth.users on delete cascade,
  data       jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.progress enable row level security;
create policy "eigen voortgang lezen"     on public.progress for select using (auth.uid() = user_id);
create policy "eigen voortgang toevoegen" on public.progress for insert with check (auth.uid() = user_id);
create policy "eigen voortgang bijwerken" on public.progress for update using (auth.uid() = user_id) with check (auth.uid() = user_id);
