create table if not exists public.case_studies(
 id uuid primary key default gen_random_uuid(),
 author_id uuid references auth.users(id),
 title text not null, slug text unique not null,
 product text not null, product_url text not null, category text not null,
 revenue_usd numeric not null check (revenue_usd>1000), revenue_type text,
 proof_url text, cost_to_start text, time_to_1k text,
 tools text[] default '{}', channels text[] default '{}',
 idea text, first_customer text, what_worked text, what_failed text,
 numbers text, advice text,
 status text not null default 'pending' check (status in ('draft','pending','published','rejected')),
 created_at timestamptz default now(), published_at timestamptz);
alter table public.case_studies enable row level security;
create policy "public read published" on public.case_studies for select using (status='published');
create policy "author insert" on public.case_studies for insert with check (auth.uid()=author_id);
create policy "author update own" on public.case_studies for update using (auth.uid()=author_id);
-- Admin (Rubel Gmail) approves via Supabase dashboard / service role. proof_url: expose only via admin; public view excludes it:
create or replace view public.published_case_studies as
 select id,title,slug,product,product_url,category,revenue_usd,revenue_type,cost_to_start,time_to_1k,tools,channels,idea,first_customer,what_worked,what_failed,numbers,advice,published_at
 from public.case_studies where status='published';
alter table public.case_studies add column if not exists submission_data jsonb default '{}'::jsonb;
alter table public.case_studies add column if not exists proof_status text default 'pending' check (proof_status in ('pending','verified','rejected'));
comment on column public.case_studies.submission_data is 'Private wizard extras: short screen video proof only, no screenshots (link, storage path, or small video data), provider, pricing, customers, social, contact. Never expose publicly. No technical ownership proof (Rubel 2026-12-14).';
-- Optional private Storage bucket named "proof": if created in dashboard with author-insert/admin-read policies, wizard uploads the short screen video there; otherwise it stores a small (<=8MB) video in submission_data, larger videos via link.

-- ===== 2026-12-14 secure admin (supersedes policies above) =====
-- The original "public read published" + "author update own" policies were
-- unsafe (author self-approve; private proof/contact columns readable on
-- published rows). The secure model lives in supabase/admin-setup.sql:
-- run that file once in the Supabase SQL editor. Summary: authors may only
-- INSERT their own pending row; public reads only the safe-columns
-- published_case_studies view; only Rubel's claimed Google account can
-- list/read/accept/reject via is_admin()-checked SECURITY DEFINER RPCs
-- (admin_status, claim_admin, admin_list_submissions, admin_get_submission,
-- admin_set_status). Admin UI: /admin/ (noindex, Google sign-in gate).
