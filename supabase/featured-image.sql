-- HowIMade1K featured image — run ONCE in Supabase Dashboard > SQL Editor.
-- Project: ezifpezufcqrlgdhwsdn (howimade1k)
-- Exposes ONLY the featured image (url/data/alt) from submission_data in the
-- public safe view, so published story cards/detail can render it.
-- Proof video, contact email and all other submission_data stay private.
create or replace view public.published_case_studies as
  select id,title,slug,product,product_url,category,revenue_usd,revenue_type,
         cost_to_start,time_to_1k,tools,channels,idea,first_customer,
         what_worked,what_failed,numbers,advice,published_at,
         submission_data->>'featured_image_url' as featured_image_url,
         submission_data->>'featured_image_data' as featured_image_data,
         submission_data->>'featured_image_alt' as featured_image_alt
  from public.case_studies where status='published';
revoke all on public.published_case_studies from public;
grant select on public.published_case_studies to anon, authenticated;
