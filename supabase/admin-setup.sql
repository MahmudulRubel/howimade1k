-- HowIMade1K secure admin setup — run ONCE in Supabase Dashboard > SQL Editor.
-- Project: ezifpezufcqrlgdhwsdn (howimade1k)
-- What this does:
--  1) Fixes two security holes in the original policies:
--     a) an author could UPDATE their own row to status='published' (self-approve)
--     b) anyone could SELECT all columns of published rows, including private
--        proof_url / submission_data (proof video, contact email)
--  2) Adds owner-only admin: Rubel claims admin once at /admin/ with a one-time
--     code (only its SHA-256 hash is stored here). After claiming, only that
--     Google account's user id can list/read/accept/reject submissions, enforced
--     inside SECURITY DEFINER functions + RLS. No other signed-in user can.
--  3) Public reads go through a safe-columns view only.
-- Safe to re-run (idempotent), except: re-running does NOT reset a claimed admin.

create extension if not exists pgcrypto;

-- columns (in case earlier schema was only partly applied)
alter table public.case_studies add column if not exists submission_data jsonb default '{}'::jsonb;
alter table public.case_studies add column if not exists proof_status text default 'pending'
  check (proof_status in ('pending','verified','rejected'));

-- ---------- admin identity ----------
create table if not exists public.admin_users(
  user_id uuid primary key references auth.users(id) on delete cascade,
  claimed_at timestamptz not null default now()
);
create table if not exists public.admin_claim(
  id int primary key check (id=1),
  code_hash text not null,
  used_at timestamptz
);
insert into public.admin_claim(id, code_hash)
values (1, '67185c94d1fd5231c17d524aceeb186a5bec7a1ba77070f2d3bfb4b726fc2f2d')
on conflict (id) do nothing;

alter table public.admin_users enable row level security;
alter table public.admin_claim enable row level security;
-- no policies on admin_users/admin_claim: direct API access is denied for everyone.
revoke all on public.admin_users from anon, authenticated;
revoke all on public.admin_claim from anon, authenticated;

create or replace function public.is_admin()
returns boolean language sql stable security definer set search_path = public as $$
  select exists(select 1 from public.admin_users where user_id = auth.uid());
$$;

create or replace function public.admin_status()
returns jsonb language sql stable security definer set search_path = public as $$
  select jsonb_build_object(
    'is_admin', public.is_admin(),
    'claimed', exists(select 1 from public.admin_users)
  );
$$;

create or replace function public.claim_admin(p_code text)
returns boolean language plpgsql security definer set search_path = public as $$
declare v_hash text;
begin
  if auth.uid() is null then raise exception 'Sign in with Google first'; end if;
  if exists(select 1 from public.admin_users) then
    raise exception 'Admin already claimed';
  end if;
  select code_hash into v_hash from public.admin_claim where id=1 and used_at is null;
  if v_hash is null then raise exception 'Claim code already used'; end if;
  if encode(digest(coalesce(p_code,''), 'sha256'), 'hex') <> v_hash then
    raise exception 'Wrong claim code';
  end if;
  insert into public.admin_users(user_id) values (auth.uid());
  update public.admin_claim set used_at = now() where id=1;
  return true;
end $$;

-- ---------- admin operations (owner only, checked inside) ----------
create or replace function public.admin_list_submissions()
returns setof public.case_studies language plpgsql stable security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'Not admin'; end if;
  -- strip heavy private video data from the list; detail fetch returns it
  return query
    select (jsonb_populate_record(null::public.case_studies,
      to_jsonb(c) || jsonb_build_object('submission_data',
        coalesce(c.submission_data,'{}'::jsonb) - 'proof_video_data'))).*
    from public.case_studies c
    order by case c.status when 'pending' then 0 when 'published' then 1 else 2 end,
             c.created_at desc
    limit 500;
end $$;

create or replace function public.admin_get_submission(p_id uuid)
returns setof public.case_studies language plpgsql stable security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'Not admin'; end if;
  return query select * from public.case_studies where id = p_id;
end $$;

create or replace function public.admin_set_status(p_id uuid, p_action text)
returns public.case_studies language plpgsql security definer set search_path = public as $$
declare r public.case_studies;
begin
  if not public.is_admin() then raise exception 'Not admin'; end if;
  if p_action = 'accept' then
    update public.case_studies
       set status='published', proof_status='verified', published_at=now()
     where id=p_id returning * into r;
  elsif p_action = 'reject' then
    update public.case_studies
       set status='rejected', proof_status='rejected', published_at=null
     where id=p_id returning * into r;
  elsif p_action = 'unpublish' then
    update public.case_studies
       set status='pending', published_at=null
     where id=p_id returning * into r;
  else
    raise exception 'Unknown action %', p_action;
  end if;
  if r.id is null then raise exception 'Submission not found'; end if;
  return r;
end $$;

revoke execute on function public.is_admin() from public, anon;
revoke execute on function public.admin_status() from public, anon;
revoke execute on function public.claim_admin(text) from public, anon;
revoke execute on function public.admin_list_submissions() from public, anon;
revoke execute on function public.admin_get_submission(uuid) from public, anon;
revoke execute on function public.admin_set_status(uuid,text) from public, anon;
grant execute on function public.is_admin() to authenticated;
grant execute on function public.admin_status() to authenticated;
grant execute on function public.claim_admin(text) to authenticated;
grant execute on function public.admin_list_submissions() to authenticated;
grant execute on function public.admin_get_submission(uuid) to authenticated;
grant execute on function public.admin_set_status(uuid,text) to authenticated;

-- ---------- lock down case_studies ----------
alter table public.case_studies enable row level security;
drop policy if exists "public read published" on public.case_studies;
drop policy if exists "author insert" on public.case_studies;
drop policy if exists "author update own" on public.case_studies;
drop policy if exists "author insert pending only" on public.case_studies;

-- Submitters (Google-authenticated) may ONLY insert their own PENDING row.
-- No select/update/delete for authors or anon: no self-approve, no proof leaks.
create policy "author insert pending only" on public.case_studies
  for insert to authenticated
  with check (
    auth.uid() = author_id
    and status = 'pending'
    and coalesce(proof_status,'pending') = 'pending'
    and published_at is null
  );

revoke all on public.case_studies from anon;
revoke select, update, delete on public.case_studies from authenticated;
grant insert on public.case_studies to authenticated;

-- Public reads: safe columns of published stories only (no proof/contact).
create or replace view public.published_case_studies as
  select id,title,slug,product,product_url,category,revenue_usd,revenue_type,
         cost_to_start,time_to_1k,tools,channels,idea,first_customer,
         what_worked,what_failed,numbers,advice,published_at
  from public.case_studies where status='published';
revoke all on public.published_case_studies from public;
grant select on public.published_case_studies to anon, authenticated;

-- ---------- private proof-video storage bucket (optional but recommended) ----------
insert into storage.buckets(id, name, public) values ('proof','proof',false)
on conflict (id) do update set public=false;

drop policy if exists "proof author upload own folder" on storage.objects;
drop policy if exists "proof admin read" on storage.objects;
create policy "proof author upload own folder" on storage.objects
  for insert to authenticated
  with check (bucket_id='proof' and (storage.foldername(name))[1] = auth.uid()::text);
create policy "proof admin read" on storage.objects
  for select to authenticated
  using (bucket_id='proof' and public.is_admin());

-- verify (results shown in SQL editor):
select 'admin claimed?' as check_name, exists(select 1 from public.admin_users) as result
union all select 'published view rows', (select count(*) > -1 from public.published_case_studies);
