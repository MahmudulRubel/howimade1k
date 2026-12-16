# How I Made 1K Online — Launch Checklist (2026-12-14)

Researched: 2026 new-site SEO launch checklists (crawl → index → rank; HTTPS/one host;
sitemap only canonical indexable 200s; unique title/description/one H1; Organization/WebSite/
Breadcrumb/FAQ JSON-LD matching visible content; CWV LCP ≤2.5s INP ≤200ms CLS ≤0.1;
GSC+Bing verify + sitemap) and llms.txt/AI-crawler guides (llms.txt = curated Markdown map,
llms-full.txt = full text; allow AI *search/citation* bots OAI-SearchBot, Claude-SearchBot,
PerplexityBot + user fetchers; training bots are a separate posture choice — this site is
open to all for maximum GEO visibility, per Rubel's order).

## Done + verified live (deployment dpl_WvQEdvLFcvfFtrEhTFsSCyqrKYu1)
- [x] HTTPS, apex canonical host, www → apex, trailing-slash canonicals (308 non-slash → slash)
- [x] Unique title/description/one H1 per page; descriptions trimmed (about/privacy/terms/submit)
- [x] Canonical self-referencing absolute on all 27 pages
- [x] OG complete incl. new 1200×630 /og.png, og:site_name/locale/alt; Twitter summary_large_image
- [x] Schema @graph every page: Organization + WebSite (SearchAction) + WebPage + BreadcrumbList; FAQPage on /faq/
- [x] AEO: answer-first "What is / How do I publish" block on home; FAQ visible = schema
- [x] robots.txt: explicit Allow for Googlebot/Bingbot/DuckDuckBot/Applebot + AI search/user/training bots (20 agents) + Sitemap line
- [x] sitemap.xml: 20 indexable canonical URLs only (demos + 404 excluded), lastmod
- [x] llms.txt (4.1KB curated map, key facts, demo rule) + llms-full.txt (35KB full text of 20 pages)
- [x] Demo decision: 6 DEMO stories = noindex,follow, excluded from sitemap/llms, labelled DEMO everywhere — never indexed as real revenue
- [x] 404 page noindex,follow; real 404 status verified
- [x] Internal links: footer llms/llms-full/sitemap, category cross-links to other 9 categories
- [x] Performance/headers via vercel.json: security headers, cache (css/js 1h+SWR, images 7d immutable), llms text/plain charset, font preconnect + display=swap, defer JS, manifest.webmanifest, theme-color, feed.xml, humans.txt, favicon set
- [x] IndexNow: 20 URLs submitted — api.indexnow.org 200, Bing 200, Yandex 202 (queued, not indexed)
- [x] Live verified 200: /, /submit/, /case-studies/, /og.png, /llms.txt, /llms-full.txt, /robots.txt, /sitemap.xml, /feed.xml, /manifest.webmanifest, demo page

## Needs browser (parent) — not done here
- [ ] GA4 property (DealsCaster account) + install gtag in build.py page(), redeploy, verify tag live
- [ ] Google Search Console: verify howimade1k.online (DNS TXT or HTML file), submit sitemap.xml, request indexing home + submit + case-studies
- [ ] Bing Webmaster Tools: import from GSC / verify, submit sitemap (IndexNow already sent)
- [ ] Social pages + launch-platform submissions + Web 2.0 (separate agents ordered by Rubel)

## Honest limits
- Submitted/queued ≠ indexed; ranking cannot be guaranteed. New domain, zero real stories yet —
  biggest SEO lever is first real case studies + backlinks, not more tags.
- llms.txt is a proposed convention, not a ranking factor; value is AI-citation clarity.

## 2026-12-16 launch-ready pass (deployed dpl_9P4DmAEBUCbTU8ZDS97caVeD8Ti9, GitHub 01f0d97)
- [x] 20 curated profiles (real products, revenue as stated by TrustMRR/Starter Story/Indie Hackers sources, labelled CURATED, not founder-submitted, claim CTA) at /curated/<slug>/, in sitemap (40 URLs), llms, feed
- [x] Real published stories now render from Supabase published_case_studies view on home/case-studies/categories + /case-studies/story/?slug= detail (was: accepted stories never appeared)
- [x] Custom 404 actually served (publish/404.html; was Vercel default)
- [x] Proof-link screenshot/image rejection (other agent), revenue inline error, counters
- [x] About/Privacy/Terms expanded, FAQ/guidelines curated+claim, IndexNow 40 URLs (api/Bing/Yandex 200)
- [ ] Rubel: admin claim sign-in + TEST submission; GA4/GSC/Bing account access
