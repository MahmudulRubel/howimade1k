# howimade1k.online — Research + Plan (14 Dec 2026)

## Rubel spec
Starter Story-like. Only products over $1K online. Builder writes case study via step wizard, submit button, people read free, builder gets visibility + backlink. Every title: "How I made $10K / $4K with [Product]" amount format. Top-class professional design, not slop. Database Supabase, login with his Gmail (Google OAuth). Design inspiration Figma/Behance editorial.

## Competitor analysis (public research 14 Dec 2026)
- Starter Story: searchable database (4,430+ claimed), category databases (41), revenue/cost/time/tools/channels per entry, long interviews, median revenue per category. Weaknesses: deepest content paywalled, revenue self-reported/varies verification, counts inconsistent, skews $10K+/mo Western.
- Indie Hackers: community + revenue stories, weak structured database/filtering.
- Our 10x wedge: (1) $1K bar = reachable, relatable, huge supply; (2) proof-checked before publish, badge shown; (3) builder-written + dofollow backlink = supply incentive competitors don't give; (4) full story free forever, no paywall; (5) amount in every title = SEO + click; (6) structured data per story (revenue, cost, days to $1K, tools, channels) filterable like a database, readable like a magazine.

## Information architecture
Home (hero, live database table, categories, how it works, founding empty state) · /case-studies/ search+filter database · /categories/[10] · /submit/ 5-step wizard · /guidelines/ proof · /template/ · /faq/ · /about /privacy /terms · llms/sitemap/robots/schema/favicon.

## Title format (enforced in wizard + DB)
"How I made $4K with [Product]" / "How I made $10K with [Product]". Amount auto-formatted from revenue field. Slug: how-i-made-4k-with-product.

## Database — Supabase (schema in supabase/schema.sql)
Tables: profiles (auth user), case_studies (title, slug, product, url, category, revenue_usd, revenue_type, proof_url private, cost, days_to_1k, tools[], channels[], story fields, status draft/pending/published/rejected, author_id), categories.
RLS: public read published only; author insert/update own draft/pending; proof_url never exposed publicly (separate private column policy / view).
Auth: Supabase Auth Google provider (Gmail). Admin = Rubel's Gmail, approves pending -> published.
Blocker: no Supabase connector; project creation + Google OAuth setup needs browser signed in with Rubel Gmail. Code ships config-ready (config.js), wizard falls back to submission packet until keys inserted.

## Design system (Figma/Behance editorial, original)
Ink #0B1220, paper #FBFAF7, money green #027A48, mint, amber proof stamp. Fraunces display serif + Inter. Receipt/ledger motif: dashed rules, stamp, mono numbers. Big editorial hero, database table, category grid, responsive, focus-visible, reduced motion.
Not copying Starter Story design/content verbatim.

## SEO/AEO/GEO
Canonical, OG, WebSite+SearchAction, FAQPage, ItemList-ready, sitemap.xml, robots with AI crawlers, llms.txt/llms-full.txt, favicon set. GA/GSC after DNS live (browser).

## Launch sequence
1. Site live Vercel ✓ 2. Spaceship DNS (browser) 3. Supabase project + Google OAuth (browser, Rubel Gmail) + insert keys 4. GA/GSC/IndexNow 5. Founding builders outreach.

## Wizard v2 (14 Dec 2026)
Research: Starter Story = mandatory public revenue, questionnaire (business+revenue, backstory/idea, build v1, channel for first customers, advice), structured fields (cost, time to $1K, pricing, channels). Indie Hackers = verified-revenue ranking, product fields (start date, founders, model, funding), milestone/failure posts with real numbers.
Our 6-step proof-first wizard: 1 Eligibility+proof (ownership: domain email/DNS TXT/meta/payment dashboard/analytics; revenue: Stripe/Gumroad/Paddle/etc screenshot+period, >$1000 validated) 2 Timeline+numbers (launch, first sale, first $1K, cost, pricing, customers, team, stack) 3 Exact channels (checkboxes) + first 10 + first customer 4 Idea+build 5 Worked/failed/numbers/lessons 6 Review, auto title, confirm ownership/revenue, autosave draft, packet + Supabase insert (submission_data jsonb private).
