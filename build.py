#!/usr/bin/env python3
import os, json, hashlib, datetime
ROOT=os.path.expanduser("~/workspace/howimade1k/publish")
BASE="https://howimade1k.online"
os.makedirs(ROOT,exist_ok=True)
CATS=[("micro-saas","Micro SaaS","Lean software, recurring revenue"),("ai-tools","AI Tools","Products built on AI models"),("digital-products","Digital Products","Templates, ebooks, kits and courses"),("apps","Apps & Extensions","Mobile apps, plugins and browser extensions"),("content-sites","Content Sites","Blogs, directories and niche sites"),("ecommerce","E-commerce","Stores and print-on-demand"),("services","Productized Services","Services packaged like products"),("no-code","No-Code","Built without writing code"),("solo-builders","Solo Builders","One founder, real revenue"),("side-projects","Side Projects","Built alongside a day job")]
CSS=r"""
:root{--ink:#101828;--paper:#fbfaf7;--green:#067647;--green2:#027a48;--mint:#dcfae6;--amber:#b54708;--amberbg:#fffaeb;--line:#e4e0d5;--muted:#5b6472;--card:#fff}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--paper);line-height:1.6}
a{color:var(--green2);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1160px;margin:0 auto;padding:0 22px}

/* ===== Premium logo + glass header (Figma/Behance-inspired, Starter Story clarity) ===== */
.topbar{background:#0b2e1f;color:#d3f8df;font-size:12.5px;font-weight:700;letter-spacing:.02em}
.topbar .wrap{display:flex;justify-content:center;gap:8px;padding-top:7px;padding-bottom:7px;text-align:center}
.topbar .dot{color:#32d583}
header.site{position:sticky;top:0;z-index:50;background:rgba(251,250,247,.82);backdrop-filter:blur(18px) saturate(1.5);-webkit-backdrop-filter:blur(18px) saturate(1.5);border-bottom:1px solid rgba(16,24,40,.08);transition:box-shadow .25s,background .25s}
header.site.scrolled{background:rgba(255,255,255,.92);box-shadow:0 12px 36px rgba(16,24,40,.10)}
.nav{display:flex;align-items:center;gap:18px;min-height:72px;padding:10px 0}header.site .wrap,.topbar .wrap{max-width:1280px}
.logo{display:inline-flex;align-items:center;gap:11px;color:var(--ink)!important;text-decoration:none!important;flex:0 0 auto;line-height:1}
.logo-mark{width:44px;height:44px;flex:0 0 auto;filter:drop-shadow(0 8px 16px rgba(2,122,72,.28))}
.logo-word{display:flex;flex-direction:column;gap:3px}
.logo-name{font-size:21px;font-weight:900;letter-spacing:-.9px;white-space:nowrap}
.logo-name .k{color:var(--green2)}
.logo-name .tld{color:#98a2b3;font-size:15px;letter-spacing:-.4px}
.logo-sub{font-size:9.5px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#98a2b3;white-space:nowrap}
.nav nav.mainnav{display:flex;align-items:center;gap:2px;margin-left:8px;background:rgba(255,255,255,.72);border:1px solid rgba(16,24,40,.08);border-radius:999px;padding:4px;box-shadow:inset 0 1px 0 #fff}
.nav nav.mainnav a{color:#344054;font-size:14.5px;font-weight:700;padding:8px 14px;border-radius:999px;white-space:nowrap;text-decoration:none!important;transition:background .18s,color .18s}
.nav nav.mainnav a:hover{background:#ecfdf3;color:var(--green)}
.nav nav.mainnav a.active{background:var(--ink);color:#fff}
.head-actions{display:flex;align-items:center;gap:9px;margin-left:auto}
.head-search{display:flex;align-items:center;gap:7px;background:rgba(255,255,255,.85);border:1px solid rgba(16,24,40,.10);border-radius:999px;padding:0 8px 0 13px;height:44px;width:178px;transition:width .25s,border-color .2s,box-shadow .2s}
.head-search:focus-within{width:228px;border-color:#32d583;box-shadow:0 0 0 4px rgba(50,213,131,.18)}
.head-search svg{flex:0 0 auto;color:#98a2b3}
.head-search input{border:0!important;outline:0;background:transparent;padding:0!important;min-height:0!important;font-size:14px;font-weight:600;width:100%}
.head-search input::placeholder{color:#98a2b3}
.head-search kbd{font-family:inherit;font-size:11px;font-weight:800;color:#98a2b3;background:#f4f1e8;border:1px solid var(--line);border-bottom-width:2px;border-radius:6px;padding:2px 6px}
.login-btn{display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 16px;border-radius:999px;border:1px solid rgba(16,24,40,.12);background:rgba(255,255,255,.85);color:var(--ink)!important;font-size:14.5px;font-weight:800;white-space:nowrap;text-decoration:none!important}
.login-btn:hover{border-color:#32d583;background:#ecfdf3}
.g-dot{width:18px;height:18px;border-radius:50%;display:inline-grid;place-items:center;background:#fff;border:1px solid var(--line);font-size:11px;font-weight:900;color:#ea4335}
.submit-cta{display:inline-flex;align-items:center;gap:8px;height:46px;padding:0 20px;border-radius:999px;background:linear-gradient(135deg,#12b76a,#027a48);color:#fff!important;font-size:14.5px;font-weight:900;white-space:nowrap;text-decoration:none!important;box-shadow:0 10px 22px rgba(2,122,72,.30),inset 0 1px 0 rgba(255,255,255,.35);transition:transform .18s,box-shadow .18s}
.submit-cta:hover{transform:translateY(-1px);box-shadow:0 14px 28px rgba(2,122,72,.36),inset 0 1px 0 rgba(255,255,255,.35)}
.icon-btn{display:none;width:44px;height:44px;border-radius:50%;border:1px solid rgba(16,24,40,.12);background:rgba(255,255,255,.9);color:var(--ink);cursor:pointer;place-items:center;flex:0 0 auto}
.mobile-panel{display:none}
@media(max-width:1080px){.head-search{width:132px}.head-search:focus-within{width:168px}.head-search kbd{display:none}.nav nav.mainnav a{padding:8px 10px}}
@media(max-width:900px){
 .topbar{font-size:11.5px}.topbar .wrap span:nth-child(n+2){display:none}.topbar .wrap{padding-top:6px;padding-bottom:6px}
 .nav{min-height:64px;gap:9px;padding:8px 0}
 .logo-mark{width:40px;height:40px}.logo-name{font-size:19px}.logo-name .tld{font-size:13.5px}.logo-sub{display:none}
 .nav nav.mainnav,.head-search,.login-btn{display:none}
 .icon-btn{display:grid}
 .submit-cta{height:42px;padding:0 15px;font-size:13.5px}
 .mobile-panel{display:block;max-height:0;overflow:hidden;opacity:0;transition:max-height .32s ease,opacity .25s}
 header.site.menu-open .mobile-panel{max-height:430px;opacity:1}
 .mobile-inner{padding:4px 0 16px;display:grid;gap:8px}
 .mobile-search{display:flex;align-items:center;gap:8px;background:#fff;border:1px solid rgba(16,24,40,.12);border-radius:16px;padding:0 14px;height:52px}
 .mobile-search input{border:0!important;outline:0;padding:0!important;min-height:0!important;font-size:16px;font-weight:600}
 .mobile-links{display:grid;grid-template-columns:1fr 1fr;gap:8px}
 .mobile-links a{display:flex;align-items:center;justify-content:space-between;background:#fff;border:1px solid rgba(16,24,40,.09);border-radius:16px;padding:15px 16px;color:var(--ink)!important;font-weight:800;font-size:15px;text-decoration:none!important}
 .mobile-links a.active{background:var(--ink);color:#fff!important}
 .mobile-login{display:flex;align-items:center;justify-content:center;gap:9px;height:52px;border-radius:16px;background:#ecfdf3;border:1px solid #a6f4c5;color:var(--green)!important;font-weight:900;text-decoration:none!important}
}
@media(max-width:430px){.logo-name{font-size:17.5px}.logo-name .tld{display:none}.submit-cta{padding:0 13px}.nav{gap:7px}}
.btn{display:inline-block;background:var(--green2);color:#fff!important;padding:12px 22px;border-radius:999px;font-weight:800;border:0;cursor:pointer;font-size:15px}.btn:hover{background:var(--green);text-decoration:none}
.btn.ghost{background:#fff;color:var(--ink)!important;border:1px solid var(--line)}
.hero{padding:72px 0 44px}.kicker{display:inline-block;background:var(--mint);color:var(--green);font-weight:800;font-size:13px;padding:6px 12px;border-radius:999px}
h1{font-family:Fraunces,Georgia,serif;font-size:clamp(40px,6vw,72px);line-height:1.02;letter-spacing:-1.5px;margin:20px 0 18px;max-width:880px}
h2{font-family:Fraunces,Georgia,serif;font-size:clamp(28px,3.6vw,42px);letter-spacing:-.8px;line-height:1.12;margin:0 0 14px}
h3{font-size:19px;margin:0 0 8px}.lead{font-size:19px;color:var(--muted);max-width:720px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:38px 0}.stat{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}.stat strong{font-size:30px;display:block;letter-spacing:-1px}.stat span{color:var(--muted);font-size:14px}
section{padding:48px 0}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px}.card p{color:var(--muted);margin:6px 0 0}
.tag{display:inline-block;background:var(--amberbg);color:var(--amber);font-size:12px;font-weight:800;padding:4px 10px;border-radius:999px}
.receipt{background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px;box-shadow:0 18px 40px rgba(16,24,40,.07);font-family:ui-monospace,Menlo,monospace;font-size:14px}
.receipt div{display:flex;justify-content:space-between;border-bottom:1px dashed var(--line);padding:9px 0}.stamp{color:var(--green2);border:2px solid var(--green2);border-radius:8px;padding:4px 10px;font-weight:900;transform:rotate(-3deg);display:inline-block}
table{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}th,td{padding:14px 16px;text-align:left;border-bottom:1px solid var(--line);font-size:15px}th{background:#f4f1e8}
input,select,textarea{width:100%;padding:13px 14px;border:1px solid var(--line);border-radius:12px;font:inherit;background:#fff}label{font-weight:700;font-size:14px;display:block;margin:18px 0 6px}
.filters{display:grid;grid-template-columns:2fr 1fr 1fr;gap:12px;margin:22px 0}
.empty{border:2px dashed var(--line);border-radius:20px;padding:44px;text-align:center;background:#fff}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.step{background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px}.step b{font-size:28px;color:var(--green2)}
footer{border-top:1px solid var(--line);padding:44px 0;color:var(--muted);font-size:14px}footer .cols{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:24px}footer a{color:var(--muted);display:block;margin:6px 0}
.prose{max-width:780px}.prose p,.prose li{color:#344054}.faq details{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:10px 0}.faq summary{font-weight:800;cursor:pointer}
.wizbar{display:flex;gap:8px;margin:24px 0}.wizbar span{flex:1;height:6px;border-radius:99px;background:var(--line)}.wizbar span.on{background:var(--green2)}
.hint{color:var(--muted);font-size:13px;margin:4px 0 0}.field-error{color:#b42318;font-size:13.5px;font-weight:700;margin:6px 0 0}input[aria-invalid="true"]{border-color:#f04438!important;outline:2px solid #fecdca}.count{float:right;color:var(--muted);font-size:12px;font-weight:600}.proofbox{background:var(--amberbg);border:1px solid #fedf89;border-radius:16px;padding:18px;margin-top:18px}.checkgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}.checkgrid label{margin:0;font-weight:600;background:#fff;border:1px solid var(--line);border-radius:10px;padding:9px 11px}.checkgrid input{width:auto;margin-right:7px}.gridform{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}@media(max-width:620px){.checkgrid,.gridform{grid-template-columns:1fr}}
.uploadbox{display:grid;gap:5px;justify-items:center;text-align:center;background:#fff;border:2px dashed #a6f4c5;border-radius:16px;padding:24px 18px;margin:14px 0 4px;cursor:pointer;transition:border-color .18s,background .18s}
.uploadbox:hover,.uploadbox.drag{border-color:var(--green2);background:#ecfdf3}
.uploadbox strong{font-size:17px}.uploadbox small{color:var(--muted);font-size:13px;line-height:1.45}
.upload-ico{width:52px;height:52px;border-radius:50%;background:var(--mint);display:grid;place-items:center;color:var(--green);font-size:24px;font-weight:900}
.sr-only-file{position:absolute!important;width:1px!important;height:1px;opacity:0;overflow:hidden;min-height:0!important;padding:0!important}
.proof-preview{margin-top:14px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px}
.proof-preview img,.proof-preview video{display:block;width:100%;max-height:340px;object-fit:contain;border-radius:11px;background:#101828}
.proof-file{display:flex;align-items:center;gap:10px;margin-top:10px;font-size:13.5px;font-weight:700;overflow-wrap:anywhere}
.proof-file span{flex:1}.proof-remove{flex:0 0 auto;border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 13px;font:inherit;font-size:13px;font-weight:800;cursor:pointer;min-height:40px}
.orline{display:flex;align-items:center;gap:12px;color:var(--muted);font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:.08em;margin:20px 0 2px}
.orline:before,.orline:after{content:"";flex:1;height:1px;background:var(--line)}
.story-img{width:100%;aspect-ratio:1200/630;object-fit:cover;border-radius:14px;display:block;margin-bottom:14px;background:#f2f4f7}
.story-hero-img{width:100%;aspect-ratio:1200/630;object-fit:cover;border-radius:20px;display:block;margin:22px 0}
.curated-badge{display:inline-block;background:#175cd3;color:#fff;font-size:11px;font-weight:900;letter-spacing:.08em;padding:4px 10px;border-radius:999px}
.curated-banner{background:#eff8ff;border:2px solid #b2ddff;border-radius:16px;padding:16px 18px;margin:22px 0;font-weight:600}
.curated-banner strong{color:#175cd3}
.source-box{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px;margin:18px 0}
.demo-badge{display:inline-block;background:#b54708;color:#fff;font-size:11px;font-weight:900;letter-spacing:.1em;padding:4px 10px;border-radius:999px}
.story-card{display:block;color:var(--ink)!important;text-decoration:none!important;transition:transform .18s,box-shadow .18s}
.story-card:hover{transform:translateY(-3px);box-shadow:0 16px 36px rgba(16,24,40,.10)}
.story-rev{font-family:Fraunces,Georgia,serif;font-size:38px;font-weight:900;letter-spacing:-1px;color:var(--green2);margin:14px 0 2px!important}
.story-meta{font-size:13.5px;font-weight:700}
.demo-banner{background:#fffaeb;border:2px solid #fedf89;border-radius:16px;padding:16px 18px;margin:22px 0;font-weight:700}
.demo-banner strong{color:#b54708}
.story-receipt{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:26px 0}
.story-receipt .stat strong{font-size:22px}
@media(max-width:820px){.story-receipt{grid-template-columns:1fr 1fr}}
.wstep{display:none}.wstep.active{display:block}.wnav{display:flex;justify-content:space-between;margin-top:28px;gap:12px}
.wrap.hero,.wrap.nav,.topbar .wrap,.mobile-panel .wrap{padding-left:22px;padding-right:22px}
html,body{overflow-x:clip}img,svg,video{max-width:100%}p,li,td,th,h1,h2,h3,a{overflow-wrap:break-word}.btn{display:inline-flex;align-items:center;justify-content:center;text-align:center;min-height:48px;line-height:1.25}a.card{display:block}.nav .login{white-space:nowrap}
@media(max-width:820px){.stats,.grid,.grid2,.steps{grid-template-columns:1fr 1fr}.filters{grid-template-columns:1fr}footer .cols{grid-template-columns:1fr 1fr}
}
@media(max-width:620px){
.wrap{padding:0 18px}.wrap.hero,.wrap.nav,.topbar .wrap,.mobile-panel .wrap{padding-left:18px;padding-right:18px}.hero{padding-top:34px;padding-bottom:30px}section{padding:34px 0}
h1{font-size:clamp(34px,10vw,44px);letter-spacing:-1px;margin:16px 0 14px}h2{font-size:29px}h3{font-size:18px}.lead{font-size:17px;line-height:1.55}
.kicker{font-size:12px;line-height:1.35}
.hero>p:has(>.btn){display:grid;gap:10px;margin-top:22px!important}.hero>p>.btn{width:100%}
.stats{grid-template-columns:1fr 1fr;gap:10px;margin:26px 0 4px}.stat{padding:15px;border-radius:14px}.stat strong{font-size:24px}.stat span{font-size:13px;line-height:1.4;display:block}
.grid,.grid2,.steps{grid-template-columns:1fr;gap:12px}.card,.step{padding:19px;border-radius:16px}
.receipt{padding:19px;font-size:13px}.receipt div{gap:14px}.receipt strong{text-align:right;overflow-wrap:anywhere}
.filters{gap:10px;margin:18px 0}input,select,textarea{font-size:16px;min-height:52px;padding:13px 14px;border-radius:13px}textarea{min-height:0;line-height:1.55}
.empty{padding:28px 19px;border-radius:18px}.empty .btn{width:100%}
table{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}th,td{padding:12px 13px;font-size:14px;min-width:138px}
footer{padding:34px 0 42px}footer .cols{grid-template-columns:1fr 1fr;gap:22px 16px}footer .cols>div:first-child{grid-column:1/-1}footer a{padding:3px 0}
.prose ul{padding-left:21px}.faq details{padding:16px}
.wstep{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px 17px;box-shadow:0 10px 28px rgba(16,24,40,.05)}
.wstep h2{font-size:26px}.wizbar{gap:5px;margin:18px 0}.proofbox{padding:16px 14px;border-radius:15px}
.checkgrid{grid-template-columns:1fr 1fr;gap:8px}.checkgrid label{font-size:13.5px;line-height:1.35;padding:11px 10px;display:flex;align-items:center;min-height:48px}.checkgrid input{width:20px;height:20px;flex:0 0 auto}
label{margin-top:16px}.count{float:none;display:block;margin-top:2px}
.wnav{display:grid;grid-template-columns:1fr;gap:10px;margin-top:24px}.wnav .btn{width:100%}.wnav>span{display:grid;gap:10px}
#packet{font-size:13px;min-height:300px}
}
@media(max-width:380px){.wrap{padding:0 15px}.wrap.hero,.wrap.nav,.topbar .wrap,.mobile-panel .wrap{padding-left:15px;padding-right:15px}.stats{gap:8px}.stat{padding:13px}.checkgrid{grid-template-columns:1fr 1fr}.wstep{padding:18px 14px}}
:focus-visible{outline:3px solid #32d583;outline-offset:2px}
/* ===== Admin panel ===== */
.admin-shell{max-width:1080px;margin:0 auto;padding:34px 22px 70px}
.admin-head{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-end;justify-content:space-between;margin-bottom:20px}
.admin-head h1{font-size:clamp(32px,5vw,52px);margin:10px 0 6px}
.admin-card{background:#fff;border:1px solid var(--line);border-radius:20px;padding:26px;box-shadow:0 14px 36px rgba(16,24,40,.06)}
.admin-card.center{max-width:520px;margin:40px auto;text-align:center}
.admin-card.center .btn{width:100%;margin-top:16px}
.admin-tabs{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0}
.admin-tabs button{border:1px solid var(--line);background:#fff;border-radius:999px;padding:10px 16px;font:inherit;font-weight:800;cursor:pointer;min-height:44px}
.admin-tabs button.on{background:var(--ink);color:#fff}
.admin-tools{display:grid;grid-template-columns:1fr auto;gap:10px;margin-bottom:16px}
.sub-list{display:grid;gap:14px}
.sub-item{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px}
.sub-top{display:flex;flex-wrap:wrap;gap:10px;align-items:flex-start;justify-content:space-between}
.sub-top h3{font-size:21px;margin:2px 0}
.pill{display:inline-block;border-radius:999px;padding:4px 11px;font-size:12px;font-weight:900;letter-spacing:.04em;text-transform:uppercase}
.pill.pending{background:var(--amberbg);color:var(--amber);border:1px solid #fedf89}
.pill.published{background:var(--mint);color:var(--green);border:1px solid #a6f4c5}
.pill.rejected{background:#fef3f2;color:#b42318;border:1px solid #fecdca}
.pill.draft{background:#f2f4f7;color:#475467;border:1px solid var(--line)}
.sub-meta{color:var(--muted);font-size:14px;margin:6px 0}
.sub-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:14px 0}
.sub-grid .stat{padding:13px}.sub-grid .stat strong{font-size:19px}
.sub-body{white-space:pre-wrap;overflow-wrap:anywhere;color:#344054;font-size:15px}
.sub-body h4{margin:18px 0 4px;color:var(--ink)}
.proof-player{width:100%;max-height:420px;background:#101828;border-radius:14px;margin:10px 0}
.sub-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.btn.danger{background:#b42318}.btn.danger:hover{background:#912018}
.btn:disabled{opacity:.55;cursor:not-allowed}
.admin-msg{border-radius:14px;padding:14px 16px;margin:14px 0;font-weight:700;background:var(--amberbg);border:1px solid #fedf89;color:#7a2e0e}
.admin-msg.ok{background:#ecfdf3;border-color:#a6f4c5;color:var(--green)}
.admin-msg.err{background:#fef3f2;border-color:#fecdca;color:#b42318}
.submit-status{border-radius:14px;padding:14px 16px;margin-top:16px;font-weight:700;display:none}
.submit-status.show{display:block;background:#ecfdf3;border:1px solid #a6f4c5;color:var(--green)}
.submit-status.err{background:#fef3f2;border-color:#fecdca;color:#b42318}
@media(max-width:720px){.admin-shell{padding:24px 16px 56px}.admin-card{padding:20px 16px}.sub-grid{grid-template-columns:1fr 1fr}.admin-tools{grid-template-columns:1fr}.sub-actions .btn{flex:1}.admin-tabs button{flex:1;padding:10px 8px}}
/* ===== 2026-12-17 design fix: images, header, cards, story stats, receipt ===== */
img{height:auto}
.story-img,.story-hero-img{height:auto}
body{background:radial-gradient(1100px 520px at 85% -120px,rgba(50,213,131,.14),transparent 60%),radial-gradient(900px 480px at -10% 0,rgba(254,223,137,.16),transparent 55%),var(--paper)}
.grid{grid-template-columns:repeat(3,minmax(0,1fr));align-items:stretch}
.grid2{grid-template-columns:repeat(2,minmax(0,1fr))}
.stats{grid-template-columns:repeat(4,minmax(0,1fr))}
.steps{grid-template-columns:repeat(4,minmax(0,1fr))}
.story-receipt{grid-template-columns:repeat(4,minmax(0,1fr));align-items:stretch}
.checkgrid{grid-template-columns:repeat(3,minmax(0,1fr))}
.sub-grid{grid-template-columns:repeat(4,minmax(0,1fr))}
.stat{min-width:0;box-shadow:0 6px 18px rgba(16,24,40,.04)}
.stat strong{overflow-wrap:anywhere;line-height:1.2}
.story-receipt .stat{display:flex;flex-direction:column;gap:4px}
.story-receipt .stat strong{font-size:21px}
.story-receipt .stat .stat-text{font-size:14.5px;line-height:1.55;color:#344054;font-weight:600;overflow-wrap:anywhere}
.story-receipt .stat .stat-label{padding-bottom:2px;font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#98a2b3}
.story-card{display:flex;flex-direction:column;height:100%}
.story-card>p:last-child{margin-top:auto;padding-top:14px;color:var(--green2)}
.card .story-rev{color:var(--green2);font-size:clamp(27px,2.7vw,35px);line-height:1.12;overflow-wrap:anywhere}
.card .story-rev.rev-long{font-size:clamp(21px,2vw,26px);line-height:1.22}
.story-card h3{line-height:1.35}
h2 .curated-badge,h2 .demo-badge{vertical-align:middle;margin-right:10px;position:relative;top:-5px}
.prose h2{margin-top:40px}
.receipt{font-family:inherit}
.receipt div{display:grid;grid-template-columns:168px minmax(0,1fr);gap:18px;align-items:baseline;padding:11px 0}
.receipt div>span{font-family:ui-monospace,Menlo,monospace;font-size:12px;font-weight:700;letter-spacing:.07em;color:#98a2b3}
.receipt div>strong{font-size:15px;font-weight:600;color:#1d2939;line-height:1.55;overflow-wrap:anywhere;text-align:left}
.filters input,.filters select{min-height:52px}
.hero>p:has(>.btn){display:flex;flex-wrap:wrap;gap:10px}
footer a{padding:5px 0}
.topbar .wrap{flex-wrap:wrap}
.head-search{width:196px}
.head-search:focus-within{width:238px}
@media(max-width:1320px){.logo-sub{display:none}.head-search{width:152px}.head-search:focus-within{width:186px}.head-search kbd{display:none}.nav{gap:12px}.nav nav.mainnav a{padding:8px 11px}}
@media(max-width:1180px){.head-search{display:none}}
@media(max-width:1020px){.nav nav.mainnav a{padding:8px 9px;font-size:14px}.login-btn{padding:0 13px}.submit-cta{padding:0 16px}}
@media(max-width:900px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:820px){.stats{grid-template-columns:repeat(2,minmax(0,1fr))}.grid2{grid-template-columns:minmax(0,1fr)}.story-receipt{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:620px){
 .grid,.steps{grid-template-columns:minmax(0,1fr)}
 .receipt div{grid-template-columns:minmax(0,1fr);gap:3px;padding:10px 0}
 .receipt div>strong{font-size:14.5px}
 .story-receipt .stat{padding:14px}
 .story-receipt .stat strong{font-size:19px}
 .hero>p:has(>.btn){display:grid}
 .topbar{font-size:11px;line-height:1.45}
 footer a{padding:7px 0}
}
@media(max-width:430px){
 .logo-mark{width:36px;height:36px}.logo{gap:7px}.logo-name{font-size:16px}
 .submit-cta{height:42px;padding:0 12px;font-size:13px;gap:5px}
 .submit-cta span{display:none}
 .nav{gap:7px}.head-actions{gap:7px}
}
@media(max-width:380px){
 .wrap{padding:0 14px}.wrap.hero,.wrap.nav,.topbar .wrap,.mobile-panel .wrap{padding-left:14px;padding-right:14px}
 .logo-mark{width:34px;height:34px}.logo-name{font-size:15px}
 .submit-cta{padding:0 11px;font-size:12.5px}
 .icon-btn{width:42px;height:42px}
 .stats{grid-template-columns:repeat(2,minmax(0,1fr))}
 .stat strong{font-size:21px}
}
@media(max-width:340px){.story-receipt{grid-template-columns:minmax(0,1fr)}.checkgrid{grid-template-columns:minmax(0,1fr)}}
"""

JS=r"""
document.addEventListener('DOMContentLoaded',()=>{
 const hdr=document.getElementById('siteHeader'),mb=document.getElementById('menuBtn');
 const onScroll=()=>hdr&&hdr.classList.toggle('scrolled',window.scrollY>8);onScroll();addEventListener('scroll',onScroll,{passive:true});
 if(mb)mb.onclick=()=>{const open=hdr.classList.toggle('menu-open');mb.setAttribute('aria-expanded',open);mb.setAttribute('aria-label',open?'Close menu':'Open menu');if(open){const i=document.querySelector('.mobile-search input');setTimeout(()=>i&&i.focus({preventScroll:true}),280)}};
 document.querySelectorAll('.mobile-panel a').forEach(a=>a.addEventListener('click',()=>hdr.classList.remove('menu-open')));
 document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();const i=document.querySelector('.head-search input');if(i&&offsetParent!==null)i.focus();else if(mb&&!hdr.classList.contains('menu-open'))mb.click()}});
 const path=location.pathname;document.querySelectorAll('.mainnav a,.mobile-links a').forEach(a=>{const h=a.getAttribute('href');if(h===path||(h!=='/'&&path.startsWith(h)))a.classList.add('active')});
 const q0=new URLSearchParams(location.search).get('q');if(q0){const q=document.getElementById('q');if(q)q.value=q0}
 const q=document.getElementById('q'),cat=document.getElementById('fcat'),rev=document.getElementById('frev');
 function filt(){const s=(q?.value||'').toLowerCase();let n=0;document.querySelectorAll('[data-card]').forEach(c=>{const ok=c.textContent.toLowerCase().includes(s)&&(!cat||!cat.value||c.dataset.cat===cat.value)&&(!rev||!rev.value||c.dataset.rev===rev.value);c.style.display=ok?'':'none';if(ok)n++});const e=document.getElementById('nores');if(e)e.style.display=n?'none':''}
 [q,cat,rev].forEach(x=>x&&x.addEventListener('input',filt));filt();
 // wizard — short screen video only (no screenshots), autosaved
 let cur=0;const steps=[...document.querySelectorAll('.wstep')],bars=[...document.querySelectorAll('.wizbar span')];
 function val(id){return (document.getElementById(id)?.value||'').trim()}
 function channels(){return [...document.querySelectorAll('input[name=channel]:checked')].map(x=>x.value)}
 function amt(){return parseFloat((val('revenue')||'').replace(/[^0-9.]/g,''))||0}
 function fmt(a){return a>=1000?'$'+(Math.round(a/100)/10).toString().replace(/\.0$/,'')+'K':'$'+a}
 function title(){return `How I made ${fmt(amt())} with ${val('product')||'your product'}`}
 function show(i){cur=Math.max(0,Math.min(i,steps.length-1));steps.forEach((s,j)=>s.classList.toggle('active',j===cur));bars.forEach((b,j)=>b.classList.toggle('on',j<=cur));const t=document.getElementById('wtitle');if(t)t.textContent='Step '+(cur+1)+' of '+steps.length+' — '+steps[cur].dataset.title;build();window.scrollTo({top:0,behavior:'smooth'})}
 function fail(el,msg){el.setCustomValidity(msg);el.setAttribute('aria-invalid','true');const box=el.id?document.getElementById(el.id+'error'):null;if(box){box.textContent=msg;box.hidden=false}el.reportValidity();el.focus();el.addEventListener('input',()=>{el.setCustomValidity('');el.removeAttribute('aria-invalid');if(box){box.textContent='';box.hidden=true}},{once:true});return false}
 function proofLinkError(link){
  const raw=(link||'').trim();if(!raw)return '';
  if(/^data:image\//i.test(raw))return 'Screenshots are not accepted. Paste a link to your short screen video (Drive, Loom or YouTube unlisted), or upload the video file.';
  if(!/^https?:\/\/[^\s]+\.[^\s]+/.test(raw))return 'Paste a full video link starting with https:// — or upload the short screen video instead.';
  let u;try{u=new URL(raw)}catch(e){return 'Paste a full video link starting with https:// — or upload the short screen video instead.'}
  const host=u.hostname.toLowerCase(),path=decodeURIComponent(u.pathname||'').toLowerCase(),full=(host+path+'?'+(u.search||'').toLowerCase());
  const videoHosts=['drive.google.com','docs.google.com','loom.com','www.loom.com','youtube.com','www.youtube.com','m.youtube.com','youtu.be','vimeo.com','player.vimeo.com','streamable.com','wistia.com','fast.wistia.net','dropbox.com','www.dropbox.com'];
  if(videoHosts.some(h=>host===h||host.endsWith('.'+h)))return '';
  if(/\.(mp4|mov|webm|m4v|avi|mkv)(?:$|[?#])/i.test(path+(u.search||'')))return '';
  const imgExt=/\.(png|jpe?g|gif|webp|svg|bmp|avif|ico|tiff?|heic|heif)(?:$|[?#&])/i;
  const imgHosts=['imgur.com','i.imgur.com','ibb.co','i.ibb.co','postimages.org','i.postimg.cc','imgbb.com','pbs.twimg.com','images.unsplash.com','upload.wikimedia.org','staticflickr.com','live.staticflickr.com','cdn.pixabay.com','images.pexels.com'];
  const imgPath=/(screenshot|screen[-_ ]?shot|screen[-_ ]?capture|\/images?\/|\/img\/|\/photos?\/|\/pictures?\/|image[-_ ]?upload|photo[-_ ]?upload)/i;
  if(imgExt.test(path+(u.search||''))||imgHosts.some(h=>host===h||host.endsWith('.'+h))||host.startsWith('images.')||host.startsWith('img.')||imgPath.test(full))
   return 'Screenshots are not accepted. That link looks like an image, not a video. Paste a link to your short screen video (Drive, Loom or YouTube unlisted), or upload the video file.';
  return ''}
 function validStep(){for(const r of steps[cur].querySelectorAll('[required]')){if(r.type==='checkbox'){if(!r.checked)return fail(r,'Please confirm this to continue.')}else if(!r.value.trim()||(r.minLength>0&&r.value.trim().length<r.minLength)){return fail(r,r.minLength>0?`Please write at least ${r.minLength} characters — specific beats generic.`:'Please fill this in.')}else if(!r.checkValidity()){r.reportValidity();r.focus();return false}}
  if(cur===0&&amt()<=1000)return fail(document.getElementById('revenue'),'Revenue must be over $1,000 online to publish here. Come back when you cross it.');
  if(cur===0){const link=val('proof');const linkErr=proofLinkError(link);if(linkErr)return fail(document.getElementById('proof'),linkErr);
   if(!proofFile&&!link){const d=document.getElementById('proofdrop');if(d){d.scrollIntoView({behavior:'smooth',block:'center'});d.style.borderColor='#f04438'}return fail(document.getElementById('proof'),'Upload a short screen-record video showing your result — or paste a link to the video. Screenshots are not accepted. That video is the only proof we need.')}
   if(proofFile&&proofFile.type.startsWith('video/')&&proofFile.size>8*1024*1024&&!link)return fail(document.getElementById('proof'),'This video is over 8 MB. Paste a Drive, Loom or YouTube unlisted link for it instead.');
   const imgLink=val('imgurl');
   if(imgLink&&!/^https?:\/\/[^\s]+\.[^\s]+/.test(imgLink))return fail(document.getElementById('imgurl'),'Paste a full featured image link starting with https:// — or upload the image instead.');
   if(!imgData&&!imgLink){const d=document.getElementById('imgdrop');if(d){d.scrollIntoView({behavior:'smooth',block:'center'});d.style.borderColor='#f04438'}return fail(document.getElementById('imgurl'),'Every story needs a featured image. Upload one or paste an image link.')}}
  if(cur===2&&channels().length===0){alert('Pick at least one channel that actually brought customers.');return false}
  return true}
 document.querySelectorAll('[data-next]').forEach(b=>b.onclick=()=>{if(validStep())show(cur+1)});
 document.querySelectorAll('[data-back]').forEach(b=>b.onclick=()=>show(cur-1));
 let proofFile=null,proofURL='';
 let imgData='',imgName='';
 function setImg(file){const box=document.getElementById('imgpreview'),prompt=document.getElementById('imgprompt');if(!box)return;
  if(!file){imgData='';imgName='';box.hidden=true;box.innerHTML='';if(prompt)prompt.textContent='Tap to upload featured image';build();return}
  if(!/^image\/(jpeg|png|webp)$/.test(file.type)){alert('Please upload a JPG, PNG or WebP featured image.');return}
  const url=URL.createObjectURL(file),im=new Image();
  im.onload=()=>{const scale=Math.min(1,1200/im.width),cv=document.createElement('canvas');
   cv.width=Math.round(im.width*scale);cv.height=Math.round(im.height*scale);
   cv.getContext('2d').drawImage(im,0,0,cv.width,cv.height);
   imgData=cv.toDataURL('image/jpeg',0.82);imgName=file.name;URL.revokeObjectURL(url);
   box.innerHTML=`<img src="${imgData}" alt="Featured image preview" style="width:100%;border-radius:14px;display:block"><div class="proof-file"><span>✓ Featured image ready: ${file.name}</span><button class="proof-remove" id="imgremove" type="button">Remove</button></div>`;
   box.hidden=false;if(prompt)prompt.textContent='Tap to replace featured image';
   const rm=document.getElementById('imgremove');if(rm)rm.onclick=()=>{const inp=document.getElementById('imgfile');if(inp)inp.value='';setImg(null)};
   try{localStorage.setItem('howimade1k-img',imgData)}catch(e){}
   build()};
  im.onerror=()=>alert('That image could not be read. Try another JPG, PNG or WebP.');
  im.src=url}
 const imgInput=document.getElementById('imgfile');if(imgInput)imgInput.addEventListener('change',()=>setImg(imgInput.files[0]||null));
 try{const savedImg=localStorage.getItem('howimade1k-img');if(savedImg){imgData=savedImg;const box=document.getElementById('imgpreview');if(box){box.innerHTML=`<img src="${imgData}" alt="Featured image preview" style="width:100%;border-radius:14px;display:block"><div class="proof-file"><span>✓ Featured image restored from your draft</span><button class="proof-remove" id="imgremove" type="button">Remove</button></div>`;box.hidden=false;const rm=document.getElementById('imgremove');if(rm)rm.onclick=()=>{try{localStorage.removeItem('howimade1k-img')}catch(e){}setImg(null)}}}}catch(e){}
 function proofKind(){return proofFile?'Short screen video':(val('proof')?'Screen video link':'')}
 function proofDesc(){const bits=[];if(proofFile)bits.push(`${proofKind()} attached: ${proofFile.name} (${(proofFile.size/1048576).toFixed(1)} MB)`);if(val('proof'))bits.push(val('proof'));return bits.join(' · ')}
 function setProof(file){const box=document.getElementById('proofpreview'),prompt=document.getElementById('proofprompt'),drop=document.getElementById('proofdrop');if(!box)return;
  if(!file){proofFile=null;if(proofURL)URL.revokeObjectURL(proofURL);proofURL='';box.hidden=true;box.innerHTML='';if(prompt)prompt.textContent='Tap to upload short screen video';const inp=document.getElementById('prooffile');if(inp)inp.value='';idbProof('del');build();return}
  const isVid=file.type.startsWith('video/');
  if(!isVid){alert('Screenshots are not accepted. Please upload a short screen-record video (30-60 seconds) showing your result.');return}
  if(file.size>25*1024*1024){alert('Video is over 25 MB. Please paste a Drive, Loom or YouTube unlisted link instead.');return}
  proofFile=file;if(proofURL)URL.revokeObjectURL(proofURL);proofURL=URL.createObjectURL(file);
  box.innerHTML=`<video src="${proofURL}" controls muted playsinline preload="metadata"></video><div class="proof-file"><span>✓ Short screen video ready: ${file.name} (${(file.size/1048576).toFixed(1)} MB) <span id="proofdur"></span>${file.size>8*1024*1024?' — over 8 MB, so also paste a link below':''}</span><button class="proof-remove" id="proofremove" type="button">Remove</button></div>`;
  const vid=box.querySelector('video');if(vid)vid.onloadedmetadata=()=>{const d=document.getElementById('proofdur');if(d&&isFinite(vid.duration))d.textContent='· '+Math.round(vid.duration)+' seconds'+(vid.duration>120?' (please keep it under 2 minutes)':'')};
  box.hidden=false;if(prompt)prompt.textContent='Tap to replace screen video';if(drop)drop.style.borderColor='';
  idbProof('put',file);
  const rm=document.getElementById('proofremove');if(rm)rm.onclick=()=>setProof(null);build()}
 const proofInput=document.getElementById('proof');
 if(proofInput)proofInput.addEventListener('blur',()=>{const err=proofLinkError(proofInput.value);const box=document.getElementById('prooferror');if(err){proofInput.setCustomValidity(err);proofInput.setAttribute('aria-invalid','true');if(box){box.textContent=err;box.hidden=false}}else{proofInput.setCustomValidity('');proofInput.removeAttribute('aria-invalid');if(box){box.textContent='';box.hidden=true}}});
 const pf=document.getElementById('prooffile');if(pf)pf.addEventListener('change',()=>setProof(pf.files[0]||null));
 const pd=document.getElementById('proofdrop');
 if(pd){['dragenter','dragover'].forEach(ev=>pd.addEventListener(ev,e=>{e.preventDefault();pd.classList.add('drag')}));['dragleave','drop'].forEach(ev=>pd.addEventListener(ev,e=>{e.preventDefault();pd.classList.remove('drag')}));
 pd.addEventListener('drop',e=>{const f=e.dataTransfer.files[0];if(f){try{const dt=new DataTransfer();dt.items.add(f);pf.files=dt.files}catch(err){}setProof(f)}})}
 function build(){const o=document.getElementById('packet');if(!o)return;const tt=document.getElementById('storytitle');if(tt)tt.textContent=title();
  document.querySelectorAll('[data-count]').forEach(c=>{const el=document.getElementById(c.dataset.count);if(el)c.textContent=el.value.trim().length+' / '+el.minLength+' min'});
  o.value=`# ${title()}\n\n## Receipt\nBuilder: ${val('builder')} (${val('role')})\nProduct: ${val('product')} — ${val('url')}\nOne-liner: ${val('tagline')}\nCategory: ${val('category')} | Business model: ${val('model')}\nRevenue: ${val('revenue')} (${val('revtype')}, ${val('revperiod')}) via ${val('provider')}\nResult screen video (private, never published): ${proofDesc()}\nFeatured image: ${imgName?('uploaded '+imgName):val('imgurl')}\nFeatured image alt: ${val('imgalt')}\nLaunched: ${val('launch')} | Time to first sale: ${val('firstsale')} | Time to first $1K: ${val('timeline')}\nCost to start: ${val('cost')} | Monthly costs now: ${val('monthlycost')}\nPricing: ${val('pricing')} | Paying customers: ${val('customers')} | Team: ${val('team')}\nTools/stack: ${val('tools')}\nChannels (ranked by customers): ${channels().join(', ')}\nFirst 10 customers: ${val('first10')}\n\n## The idea\n${val('idea')}\n\n## Building it\n${val('buildstory')}\n\n## Launch + first customer\n${val('first')}\n\n## What worked (exact tactics + numbers)\n${val('worked')}\n\n## What failed / mistakes\n${val('failed')}\n\n## Numbers breakdown\n${val('numbers')}\n\n## Lessons + advice\n${val('advice')}\n\n## Links\nProduct/backlink: ${val('url')}\nBuilder social: ${val('social')}\nContact (private): ${val('email')}\n`}
 // autosave draft locally
 const form=document.getElementById('wizard');
 if(form){try{const saved=JSON.parse(localStorage.getItem('howimade1k-draft')||'{}');Object.entries(saved).forEach(([k,v])=>{const el=document.getElementById(k);if(el&&el.type!=='checkbox'&&el.type!=='file')el.value=v});(saved._channels||[]).forEach(c=>{const el=document.querySelector(`input[name=channel][value="${c}"]`);if(el)el.checked=true})}catch(e){}
 form.addEventListener('input',()=>{const d={_channels:channels()};form.querySelectorAll('input[id],textarea[id],select[id]').forEach(el=>{if(el.type!=='checkbox'&&el.type!=='file')d[el.id]=el.value});try{localStorage.setItem('howimade1k-draft',JSON.stringify(d))}catch(e){}build()})}

 function idbProof(op,file){return new Promise(res=>{try{const rq=indexedDB.open('howimade1k',1);
  rq.onupgradeneeded=()=>rq.result.createObjectStore('proof');
  rq.onerror=()=>res(null);rq.onsuccess=()=>{const db=rq.result;const tx=db.transaction('proof',op==='get'?'readonly':'readwrite');const st=tx.objectStore('proof');
   const r=op==='put'?st.put(file,'video'):op==='del'?st.delete('video'):st.get('video');
   r.onsuccess=()=>res(r.result||null);r.onerror=()=>res(null)}}catch(e){res(null)}})}
 // restore proof video + draft after Google sign-in redirect back to /submit/
 if(steps.length){idbProof('get').then(f=>{if(f&&f.type&&f.type.startsWith('video/'))setProof(f)});
  if(sessionStorage.getItem('howimade1k-awaiting-auth')){sessionStorage.removeItem('howimade1k-awaiting-auth');
   const st=document.getElementById('submitstatus');if(st){st.className='submit-status show';st.textContent='You are signed in and your draft is restored. Check the review step, then tap Submit case study.'}
   show(steps.length-1)}}
 const dl=document.getElementById('download');if(dl)dl.onclick=()=>{build();const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([document.getElementById('packet').value],{type:'text/markdown'}));a.download='howimade1k-submission.md';a.click()};
 const cp=document.getElementById('copy');if(cp)cp.onclick=async()=>{build();await navigator.clipboard.writeText(document.getElementById('packet').value);cp.textContent='Copied ✓'};
 if(steps.length)show(0);
 async function proofPayload(db,user){if(!proofFile)return{};
  // Prefer private Supabase Storage bucket "proof" if it exists; fall back to compressed private submission_data.
  try{const safe=proofFile.name.replace(/[^a-zA-Z0-9._-]+/g,'-');const path=user.id+'/'+Date.now()+'-'+safe;
   const {error}=await db.storage.from('proof').upload(path,proofFile,{contentType:proofFile.type,upsert:false});
   if(!error)return{proof_storage_bucket:'proof',proof_storage_path:path}}catch(e){}
  if(proofFile.size<=8*1024*1024){const data=await new Promise((res,rej)=>{const r=new FileReader();r.onload=()=>res(r.result);r.onerror=rej;r.readAsDataURL(proofFile)});
   return{proof_video_data:data}}
  throw new Error('Video too large to attach directly. Paste a Drive, Loom or YouTube unlisted link to the video.')}

 async function supa(){const c=window.HOWIMADE1K||{};
 if(!window.supabase||!window.supabase.createClient){
  const parts=await Promise.all([1,2,3].map(i=>fetch('/supabase-part'+i+'.js').then(r=>{if(!r.ok)throw new Error('database library failed to load');return r.arrayBuffer()})));
  const total=parts.reduce((a,b)=>a+b.byteLength,0),buf=new Uint8Array(total);let off=0;
  parts.forEach(b=>{buf.set(new Uint8Array(b),off);off+=b.byteLength});
  (0,eval)(new TextDecoder().decode(buf));}
 return window.supabase.createClient(c.supabaseUrl,c.supabaseAnonKey)}
 const ga=document.getElementById('googleauth');
 if(ga){ga.onclick=async()=>{ga.disabled=true;ga.textContent='Redirecting to Google…';
   try{sessionStorage.setItem('howimade1k-auth-return','1')}catch(e){}
   try{const db=await supa();const {error}=await db.auth.signInWithOAuth({provider:'google',options:{redirectTo:location.origin+'/submit/'}});
    if(error)throw error}catch(e){ga.disabled=false;ga.innerHTML='<span class="g-dot">G</span>&nbsp; Sign in / sign up with Google';
    const st=document.getElementById('authstatus');if(st)st.textContent='Google sign-in failed: '+(e.message||e)+'. Please try again.'}};
  // show live session state (Google OAuth enabled in Supabase Auth)
  supa().then(async db=>{const {data:{user}}=await db.auth.getUser();
   const st=document.getElementById('authstatus');
   if(user&&st){st.textContent='Signed in with Google as '+(user.email||'your account')+'. Your session is saved — fill the wizard and tap Submit case study.';
    ga.innerHTML='✓ Signed in with Google';ga.disabled=true}
  }).catch(()=>{})}
 const sb=document.getElementById('submitdb');
 function submitMsg(msg,err){const st=document.getElementById('submitstatus');if(st){st.className='submit-status show'+(err?' err':'');st.textContent=msg;st.scrollIntoView({behavior:'smooth',block:'center'})}}
 if(sb)sb.onclick=async()=>{if(sb.disabled)return;
  for(let i=0;i<steps.length;i++){cur=i;if(!validStep()){show(i);return}}
  build();const c=window.HOWIMADE1K||{};
  if(!c.supabaseUrl||!c.supabaseAnonKey){submitMsg('Submission database is not connected yet. Download or copy your packet and attach your short screen video.',true);return}
  sb.disabled=true;sb.textContent='Submitting…';
  try{const db=await supa();
   const {data:{user}}=await db.auth.getUser(); // signed-out returns AuthSessionMissing error + no user: that means redirect to Google, not fail
   if(!user){sb.textContent='Redirecting to Google sign-in…';
    try{sessionStorage.setItem('howimade1k-awaiting-auth','1')}catch(e){}
    const {error}=await db.auth.signInWithOAuth({provider:'google',options:{redirectTo:location.origin+'/submit/'}});
    if(error)throw error;return}
   const extra={builder:val('builder'),role:val('role'),tagline:val('tagline'),model:val('model'),revperiod:val('revperiod'),provider:val('provider'),proof_type:proofKind(),proof_link:val('proof'),proof_file_name:proofFile?proofFile.name:'',proof_file_size:proofFile?proofFile.size:0,launch:val('launch'),firstsale:val('firstsale'),monthlycost:val('monthlycost'),pricing:val('pricing'),customers:val('customers'),team:val('team'),first10:val('first10'),buildstory:val('buildstory'),social:val('social'),email:val('email'),featured_image_url:val('imgurl'),featured_image_data:imgData,featured_image_alt:val('imgalt')};
   Object.assign(extra,await proofPayload(db,user));
   const baseSlug=title().toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,80);
   let lastErr=null;
   for(let attempt=0;attempt<4;attempt++){
    const slug=attempt===0?baseSlug:baseSlug+'-'+Math.random().toString(36).slice(2,8);
    const row={author_id:user.id,title:title(),slug,product:val('product'),product_url:val('url'),category:val('category'),revenue_usd:amt(),revenue_type:val('revtype'),proof_url:val('proof')||null,cost_to_start:val('cost'),time_to_1k:val('timeline'),tools:val('tools').split(',').map(x=>x.trim()).filter(Boolean),channels:channels(),idea:val('idea'),first_customer:val('first'),what_worked:val('worked'),what_failed:val('failed'),numbers:val('numbers'),advice:val('advice'),status:'pending',proof_status:'pending',submission_data:extra};
    const {error}=await db.from('case_studies').insert(row);
    if(!error){lastErr=null;break}
    lastErr=error;
    if(!/duplicate|unique|slug/i.test(error.message||''))break;
   }
   if(lastErr)throw lastErr;
   sb.textContent='Submitted ✓ Pending review';
   submitMsg('Submitted ✓ Your case study is now pending review. We check your short screen video privately — it is never published. You will hear from us at your contact email.',false);
   try{localStorage.removeItem('howimade1k-draft');localStorage.removeItem('howimade1k-img')}catch(e){}
   idbProof('del');
  }catch(e){sb.disabled=false;sb.textContent='Submit case study';
   submitMsg('Submission failed: '+((e&&e.message)||'please try again')+'. Your draft is still saved on this device — you can also download the packet below.',true)}};

 // Real published stories from Supabase public view (safe columns only)
 const realBox=document.getElementById('realstories');
 if(realBox){
  const catFilter=realBox.dataset.category||'';
  const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const bucket=v=>v>=10000?'10k-plus':v>=5000?'5k-10k':'1k-5k';
  const catSlug={'Micro SaaS':'micro-saas','AI Tools':'ai-tools','Digital Products':'digital-products','Apps & Extensions':'apps','Content Sites':'content-sites','E-commerce':'ecommerce','Productized Services':'services','No-Code':'no-code','Solo Builders':'solo-builders','Side Projects':'side-projects'};
  fetch((window.HOWIMADE1K||{}).supabaseUrl+'/rest/v1/published_case_studies?select=*&order=published_at.desc',
   {headers:{apikey:(window.HOWIMADE1K||{}).supabaseAnonKey,Authorization:'Bearer '+(window.HOWIMADE1K||{}).supabaseAnonKey}})
  .then(r=>r.ok?r.json():[]).then(rows=>{
   rows=(rows||[]).filter(r=>!catFilter||r.category===catFilter);
   const empty=document.getElementById('realempty');
   if(!rows.length){realBox.innerHTML='';return}
   if(empty)empty.style.display='none';
   realBox.innerHTML=rows.map(r=>`<a class="card story-card" data-card data-cat="${esc(catSlug[r.category]||'')}" data-rev="${bucket(r.revenue_usd)}" href="/case-studies/story/?slug=${encodeURIComponent(r.slug)}"><img class="story-img" src="${esc(r.featured_image_data||r.featured_image_url||'/og.png')}" alt="${esc(r.featured_image_alt||r.title)}" width="1200" height="630" loading="lazy"><span class="tag">✓ Screen video checked</span> <span class="tag">${esc(r.category)}</span><p class="story-rev">$${Number(r.revenue_usd).toLocaleString()}</p><h3>${esc(r.title)}</h3><p class="story-meta">${esc(r.revenue_type||'')} · ${esc(r.time_to_1k||'')} to first $1K · Cost to start ${esc(r.cost_to_start||'')}</p><p><strong>Read case study →</strong></p></a>`).join('');
   filt();
  }).catch(()=>{});
 }
 // Dynamic real story detail
 const storyBox=document.getElementById('storydetail');
 if(storyBox){
  const slug=new URLSearchParams(location.search).get('slug')||'';
  const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  fetch((window.HOWIMADE1K||{}).supabaseUrl+'/rest/v1/published_case_studies?slug=eq.'+encodeURIComponent(slug)+'&select=*',
   {headers:{apikey:(window.HOWIMADE1K||{}).supabaseAnonKey,Authorization:'Bearer '+(window.HOWIMADE1K||{}).supabaseAnonKey}})
  .then(r=>r.ok?r.json():[]).then(rows=>{
   const r=(rows||[])[0];
   if(!r){storyBox.innerHTML='<h1>Story not found.</h1><p class="lead">It may not be published yet.</p><p><a class="btn" href="/case-studies/">Browse case studies</a></p>';return}
   document.title=r.title+' | How I Made 1K Online';
   const sec=(t,v)=>v?`<h2 style="margin-top:36px">${t}</h2><p>${esc(v).replace(/\n/g,'<br>')}</p>`:'';
   storyBox.innerHTML=`<span class="tag">✓ Short screen video checked</span> <span class="tag">${esc(r.category)}</span>
   <h1>${esc(r.title)}</h1><img class="story-hero-img" src="${esc(r.featured_image_data||r.featured_image_url||'/og.png')}" alt="${esc(r.featured_image_alt||r.title)}" width="1200" height="630">
   <div class="story-receipt"><div class="stat"><strong>$${Number(r.revenue_usd).toLocaleString()}</strong><span>${esc(r.revenue_type||'revenue')}</span></div><div class="stat"><strong>${esc(r.time_to_1k||'—')}</strong><span>time to first $1K</span></div><div class="stat"><strong>${esc(r.cost_to_start||'—')}</strong><span>cost to start</span></div><div class="stat"><strong>${esc(r.product)}</strong><span>product</span></div></div>
   ${sec('The idea',r.idea)}${sec('First customer',r.first_customer)}
   <h2 style="margin-top:36px">Channels that worked</h2><p>${esc((r.channels||[]).join(', '))}</p>
   <h2 style="margin-top:36px">Tools / stack</h2><p>${esc((r.tools||[]).join(', '))}</p>
   ${sec('What worked',r.what_worked)}${sec('What failed',r.what_failed)}${sec('Numbers breakdown',r.numbers)}${sec('Lessons + advice',r.advice)}
   <p style="margin-top:36px"><a class="btn" href="${esc(r.product_url)}" rel="noopener">Visit ${esc(r.product)} →</a> <a class="btn ghost" href="/submit/">Publish your case study</a></p>`;
  }).catch(()=>{storyBox.innerHTML='<h1>Could not load this story.</h1><p><a class="btn" href="/case-studies/">Browse case studies</a></p>'});
 }
 // Claim prefill from curated profile
 const claimProduct=new URLSearchParams(location.search).get('claim');
 if(claimProduct){const pr=document.getElementById('product');if(pr&&!pr.value)pr.value=claimProduct;
  const u=new URLSearchParams(location.search).get('url');const ue=document.getElementById('url');if(u&&ue&&!ue.value)ue.value=u;
  const st=document.getElementById('authstatus');if(st)st.textContent='Claiming '+claimProduct+': sign in with Google, complete the wizard, and upload your short screen video. We will replace the featured profile with your builder-written case study.';}

});
"""

LOGO_MARK = """<svg class="logo-mark" viewBox="0 0 64 64" role="img" aria-label="How I Made 1K logo"><defs><linearGradient id="lgm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#12b76a"/><stop offset="1" stop-color="#027a48"/></linearGradient></defs><rect x="2" y="2" width="60" height="60" rx="17" fill="url(#lgm)"/><rect x="2" y="2" width="60" height="60" rx="17" fill="none" stroke="rgba(255,255,255,.35)"/><path d="M20 13h24v31l-4-3-4 3-4-3-4 3-4-3-4 3z" fill="#fff"/><path d="M25 21h14M25 27h9" stroke="#d0d5dd" stroke-width="3" stroke-linecap="round"/><path d="M25 39l5-6 4 4 6-8" fill="none" stroke="#027a48" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M35 29h6v6" fill="none" stroke="#027a48" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="47" cy="47" r="11" fill="#101828" stroke="#fbfaf7" stroke-width="3"/><text x="47" y="51.5" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-size="10.5" font-weight="900" fill="#32d583">1K</text></svg>"""
LOGO = f'<a class="logo" href="/" aria-label="How I Made 1K Online home"><img class="logo-mark" src="/logo.svg" alt="" width="44" height="44"><span class="logo-word"><span class="logo-name">howimade<span class="k">1k</span><span class="tld">.online</span></span><span class="logo-sub">Real builder case studies</span></span></a>'
SEARCH_SVG = '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg>'

ORG={"@type":"Organization","@id":BASE+"/#org","name":"How I Made 1K Online","url":BASE+"/","logo":BASE+"/logo.svg","description":"Builder-written case studies from products that made over $1,000 online. Only proof: a short screen video of the result, checked privately."}
def page(path,title,desc,body,schema=None,noindex=False,og_image=None):
    og=og_image or (BASE+"/og.png")
    url=BASE+("/"+path+"/" if path else "/")
    crumbs=[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"}]
    parts=[x for x in path.split("/") if x]
    for i,part in enumerate(parts):
        crumbs.append({"@type":"ListItem","position":i+2,"name":part.replace("-"," ").title(),"item":BASE+"/"+"/".join(parts[:i+1])+"/"})
    graph=[ORG,{"@type":"WebSite","@id":BASE+"/#site","name":"How I Made 1K Online","url":BASE+"/","publisher":{"@id":BASE+"/#org"},"inLanguage":"en","potentialAction":{"@type":"SearchAction","target":BASE+"/case-studies/?q={query}","query-input":"required name=query"}},
           {"@type":"WebPage","@id":url+"#page","name":title,"description":desc,"url":url,"isPartOf":{"@id":BASE+"/#site"},"about":{"@id":BASE+"/#org"},"inLanguage":"en","primaryImageOfPage":BASE+"/og.png"}]
    if len(crumbs)>1: graph.append({"@type":"BreadcrumbList","itemListElement":crumbs})
    if schema:
        extra=schema if isinstance(schema,list) else [schema]
        for e in extra:
            e={k:v for k,v in e.items() if k!="@context"}
            if e.get("@type") not in ("WebSite","WebPage"): graph.append(e)
    sch={"@context":"https://schema.org","@graph":graph}
    robots="noindex,follow" if noindex else "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"
    html=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="{robots}"><link rel="canonical" href="{url}">
<meta name="theme-color" content="#027a48"><meta name="author" content="How I Made 1K Online">
<meta property="og:site_name" content="How I Made 1K Online"><meta property="og:locale" content="en_US"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="How I Made 1K Online — real builder case studies over $1,000">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{og}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">
<link rel="alternate" type="application/rss+xml" title="How I Made 1K Online case studies" href="/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,900&family=Inter:wght@400;600;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css?v=20261217a"><script type="application/ld+json">{json.dumps(sch)}</script></head><body>
<div class="topbar"><div class="wrap"><span><span class="dot">●</span> Only products over $1,000 online</span><span aria-hidden="true">·</span><span>Short screen video checked before publishing</span></div></div>
<header class="site" id="siteHeader"><div class="wrap nav">{LOGO}<nav class="mainnav" aria-label="Main"><a href="/case-studies/">Case studies</a><a href="/categories/">Categories</a><a href="/guidelines/">Guidelines</a><a href="/faq/">FAQ</a></nav>
<div class="head-actions"><form class="head-search" action="/case-studies/" method="get" role="search">{SEARCH_SVG}<input name="q" type="search" placeholder="Search stories" aria-label="Search case studies"><kbd>⌘K</kbd></form>
<a class="login-btn" href="/submit/"><span class="g-dot">G</span>Log in</a><a class="submit-cta" href="/submit/">Submit story <span aria-hidden="true">→</span></a>
<button class="icon-btn" id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobilePanel"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h10"/></svg></button></div></div>
<div class="mobile-panel" id="mobilePanel"><div class="wrap mobile-inner">
<form class="mobile-search" action="/case-studies/" method="get" role="search">{SEARCH_SVG}<input name="q" type="search" placeholder="Search case studies…" aria-label="Search case studies"></form>
<nav class="mobile-links" aria-label="Mobile"><a href="/case-studies/">Case studies <span>→</span></a><a href="/categories/">Categories <span>→</span></a><a href="/guidelines/">Guidelines <span>→</span></a><a href="/faq/">FAQ <span>→</span></a></nav>
<a class="mobile-login" href="/submit/"><span class="g-dot">G</span>Log in with Gmail</a>
</div></div></header>
<main>{body}</main>
<footer><div class="wrap cols"><div>{LOGO}<p>Real products. Real first $1K. Written by the builder. Short screen video checked before publishing.</p><p style="font-size:12px">Featured profiles: revenue verified on TrustMRR, or founder-reported on Indie Hackers / Starter Story, with the source linked on each profile.</p></div>
<div><strong>Read</strong><a href="/case-studies/">Case studies</a><a href="/categories/">Categories</a><a href="/template/">Case study template</a></div>
<div><strong>Builders</strong><a href="/submit/">Submit a case study</a><a href="/guidelines/">Eligibility</a><a href="/faq/">FAQ</a></div>
<div><strong>Site</strong><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/llms.txt">llms.txt</a><a href="/llms-full.txt">llms-full.txt</a><a href="/sitemap.xml">Sitemap</a></div></div></footer>
<script src="/config.js"></script><script src="/app.js?v=20261217a" defer></script></body></html>"""
    p=os.path.join(ROOT,path,"index.html") if path else os.path.join(ROOT,"index.html")
    os.makedirs(os.path.dirname(p),exist_ok=True);open(p,"w").write(html);return url

# ===== DEMO stories (examples only, clearly labelled, never claimed real) =====
DEMOS=[
 dict(slug="demo-invoiceping",product="InvoicePing",cat="micro-saas",catname="Micro SaaS",rev="$4.2K",revfull="$4,240 total revenue",bucket="1k-5k",
  tagline="Automatic invoice reminders for freelancers who hate chasing late payments.",
  builder="Demo builder",role="Solo founder",launch="March 2026",firstsale="6 days after launch",time1k="47 days",cost="$38",pricing="$9/month",customers="63 paying customers",monthly="$31/month",team="Solo",
  tools="Next.js, Supabase, Stripe, Resend, Vercel",
  channels="Reddit, Indie Hackers, SEO, word of mouth",
  first10="Posted a build log in two freelancer communities with the exact reminder email template. 214 upvotes, 38 trial signups, 9 paid in the first week. Then emailed 40 freelancers from a public directory; 3 more paid.",
  idea="Freelancers lose hours chasing late invoices and feel awkward doing it. Existing accounting tools were heavy and expensive. The demo product sends polite, escalating reminders automatically so the freelancer never has to write the awkward email.",
  build="Version one took 12 evenings: connect Stripe invoices, pick a reminder schedule, done. No dashboard analytics, no teams, no mobile app. The hardest part was making reminders sound human, not threatening, so five templates were tested with real freelancers.",
  first="The first customer came from a Reddit comment answering 'how do you chase late payments?' with the template, not a sales pitch. She paid $9 the same day and replied that a client paid a 41-day-old invoice within 3 hours.",
  worked="Community posts with a free template converted at 4.2%. A comparison page, 'InvoicePing vs spreadsheets', brought 11 customers from Google over two months. Raising the trial from 7 to 14 days lifted trial-to-paid from 18% to 27%.",
  failed="Paid ads lost $120 with zero customers. A Product Hunt launch brought 400 visits and 2 trials. Building a mobile app in month two wasted three weeks nobody asked for.",
  numbers="$9/month x 63 customers, with lifetime deals removed after month one. Revenue $4,240 over five months, costs $38 to start plus $31/month, churn about 6% monthly, mostly freelancers who paused work.",
  advice="Sell the awkward moment, not the software. Post the free template first, charge from day one, and do not build the app."),
 dict(slug="demo-promptshelf",product="PromptShelf",cat="ai-tools",catname="AI Tools",rev="$12.4K",revfull="$12,410 total revenue",bucket="10k-plus",
  tagline="Save, search and reuse your best AI prompts inside your browser.",
  builder="Demo builder",role="Indie maker",launch="January 2026",firstsale="Day 2",time1k="19 days",cost="$64",pricing="$12/month or $79 lifetime",customers="412 customers",monthly="$88/month",team="Solo",
  tools="Chrome extension, Supabase, Lemon Squeezy, OpenAI API",
  channels="X / Twitter, Product Hunt, directories, SEO",
  first10="A 40-second demo video on X showing a prompt saved and reused in 3 clicks got 92K views in this demo scenario. 61 people joined the waitlist, first 10 paid within 48 hours of launch.",
  idea="People using AI daily kept losing good prompts in chat history and notes apps. PromptShelf puts a searchable shelf one click away, with folders by job: marketing, code, writing, support.",
  build="Built in 9 days as a browser extension plus a simple web dashboard. Search had to feel instant, so prompts sync locally first. The AI auto-tagging came later; version one was folders and full-text search only.",
  first="First customer was a copywriter from the waitlist who bought the lifetime deal and immediately asked for team folders. That request became the roadmap for month two.",
  worked="Short demo videos beat every other channel: 7 videos, 3 crossed 50K views, each brought 30-80 customers. Lifetime deal early created cash to pay API bills. Directory listings added steady 5-10 signups a week.",
  failed="A free tier with unlimited prompts attracted abuse and $210 in API costs in one weekend. It became 20 free prompts. Launching on five directories the same day split attention; staggering worked better.",
  numbers="$12/month and $79 lifetime mix: 412 customers, $12,410 in six months. API and hosting $88/month. Lifetime buyers were 58% of revenue but almost zero support load.",
  advice="Show the product working in 40 seconds, in public, every week. Cap anything that costs you money per user."),
 dict(slug="demo-freelancer-hq",product="Freelancer HQ Template",cat="digital-products",catname="Digital Products",rev="$2.8K",revfull="$2,860 total revenue",bucket="1k-5k",
  tagline="A Notion-style template pack for freelancers: clients, invoices, projects, taxes.",
  builder="Demo builder",role="Solo founder",launch="February 2026",firstsale="Day 1",time1k="33 days",cost="$0",pricing="$29 one-time",customers="104 customers",monthly="$12/month",team="Solo",
  tools="Notion, Gumroad, Canva, ConvertKit",
  channels="TikTok / Reels, Gumroad discover, Pinterest, email",
  first10="Posted a 30-second screen video of the template organising a messy client list. In this demo it reached 48K views, 26 sales in 3 days, then a Pinterest pin kept selling 2-4 copies a week.",
  idea="Freelancers juggle clients, invoices and tax receipts across five apps. One template that holds the whole business, built from the system the demo builder already used for client work.",
  build="Took one weekend to clean up a personal workspace into a product: remove private data, add instructions on every page, record a 6-minute walkthrough. The instructions mattered more than the template itself.",
  first="First sale came 4 hours after posting, from a designer who commented asking for the link. She later sent a testimonial screenshot used on the sales page, with permission.",
  worked="Before/after screen videos, a $19 launch price for 72 hours then $29, and a free mini-template as a lead magnet that built a 900-person email list. Each email launch of an add-on sold 15-30 copies.",
  failed="A $49 premium bundle sold 3 copies; buyers wanted the simple version. Posting daily burned out fast; 3 videos a week performed the same.",
  numbers="$29 x 104 customers minus fees and launch discount = $2,860. Costs near zero, $12/month email tool. Refunds: 2, both bought by mistake.",
  advice="Productise the system you already use. Teach it on video, keep one simple price, collect emails from day one."),
 dict(slug="demo-tabtamer",product="TabTamer",cat="apps",catname="Apps & Extensions",rev="$6.7K",revfull="$6,730 total revenue",bucket="5k-10k",
  tagline="A browser extension that auto-groups and sleeps tabs to stop browser slowdowns.",
  builder="Demo builder",role="Co-founder",launch="April 2026",firstsale="11 days after launch",time1k="58 days",cost="$25",pricing="$4/month or $39 lifetime",customers="289 customers",monthly="$19/month",team="2 founders",
  tools="TypeScript, Chrome Web Store, Paddle, Sentry",
  channels="Chrome Web Store search, YouTube, Reddit, SEO",
  first10="Optimised the store listing for 'tab manager' searches and answered every review within a day. First 10 customers came from store search plus one Reddit thread about browsers eating RAM.",
  idea="Knowledge workers keep 60+ tabs open and their laptop fans scream. TabTamer groups tabs by project and sleeps the rest, restoring them exactly as they were.",
  build="Version one was auto-grouping only, shipped in 3 weeks. Sleeping tabs came after 200 users asked. The hard part was never losing a tab: every state change is saved locally before anything closes.",
  first="First paying customer was a researcher with 140 tabs who wrote 'my laptop is quiet for the first time in a year' in the review. That quote, with permission, went on the listing.",
  worked="Store search optimisation: title, screenshots with captions, weekly updates. A YouTube reviewer demo brought 90 customers in a week. Lifetime deal at $39 converted researchers and students who hate subscriptions.",
  failed="Firefox version took a month and brought 4% of revenue. A referral program nobody used. Pricing at $2/month signalled 'toy'; $4 converted better.",
  numbers="289 customers, $6,730 in seven months, $19/month costs. Store fees and taxes already removed in this demo figure. Rating held at 4.8 from 1,900 users.",
  advice="In app stores, the listing is the landing page. Screenshots with captions, answer reviews fast, update weekly."),
 dict(slug="demo-bakery-guide",product="City Bakery Guide",cat="content-sites",catname="Content Sites",rev="$3.1K",revfull="$3,140 total revenue",bucket="1k-5k",
  tagline="A local guide site listing independent bakeries, monetised with featured listings.",
  builder="Demo builder",role="Solo founder",launch="November 2025",firstsale="26 days after launch",time1k="74 days",cost="$46",pricing="$19/month featured listing",customers="38 paying bakeries",monthly="$24/month",team="Solo",
  tools="WordPress, Google Maps embeds, Stripe, Instagram",
  channels="SEO / Google, Instagram, local outreach, word of mouth",
  first10="Visited 30 bakeries in person with a printed one-pager showing their free listing. 6 upgraded to featured on the spot or that week. Google searches like 'best sourdough near me' did the rest.",
  idea="Great independent bakeries are invisible on delivery apps dominated by chains. A simple guide with real photos, opening hours and a map, built city by city, starting with one city done properly.",
  build="Two weekends: 120 listings written from visits and menus, each with photos taken on a phone. No scraped data. Featured listings get top placement, a photo gallery and a 'order ahead' link.",
  first="First paying bakery upgraded after the owner saw 43 clicks to her Instagram from the free listing in the first week. Proof of traffic sold the upgrade, not the pitch.",
  worked="In-person visits converted at 20%. Pages for each neighbourhood ranked within weeks. Instagram reels of bakery counters drove weekend traffic spikes that owners could feel in the shop.",
  failed="Email outreach to bakeries: 200 emails, 1 reply. Expanding to a second city too early halved quality. Banner ads earned $11 total and were removed.",
  numbers="38 bakeries at $19/month with churn, $3,140 over eight months, $24/month hosting and tools. Weekend traffic 4x weekday traffic.",
  advice="Local businesses buy proof, not promises. Show them their own clicks, in person, with a one-pager."),
 dict(slug="demo-logo-sprint",product="Logo Sprint Studio",cat="services",catname="Productized Services",rev="$9.3K",revfull="$9,320 total revenue",bucket="5k-10k",
  tagline="A fixed-price logo delivered in 5 days for new businesses, sold like a product.",
  builder="Demo builder",role="Solo founder",launch="December 2025",firstsale="Day 3",time1k="12 days",cost="$30",pricing="$290 fixed price",customers="34 clients",monthly="$40/month",team="Solo",
  tools="Figma, Stripe payment links, Notion, Loom",
  channels="Cold outreach, X / Twitter, communities, referrals",
  first10="Messaged 60 new businesses that had just registered or launched with a placeholder logo, offering a fixed price and 5-day delivery. 4 bought. Before/after posts brought the next 6.",
  idea="New founders need a decent logo fast but fear open-ended agency quotes. One package, one price, one deadline: 3 concepts, 2 revision rounds, full files, 5 days.",
  build="The 'build' was packaging: a one-page site, a payment link, an intake form, and a delivery checklist. Templates for the boring parts, custom work where it shows. No calls unless the client asks.",
  first="First client was a coffee cart owner from outreach who paid the same evening. Her before/after post in a local business group brought 3 more clients that month.",
  worked="Fixed price removed negotiation. Before/after posts with the client's story outperformed portfolio posts 5 to 1. A $90 rush option was taken by a third of clients.",
  failed="Unlimited revisions nearly killed month one; capped at 2 rounds. Discounting for 'exposure' brought the hardest clients. A second service, brand guidelines, confused the offer and was cut.",
  numbers="34 clients, average $274 after rush fees and one discount, $9,320 in six months. About 6 hours per logo, so roughly $45/hour and rising as templates improve.",
  advice="Package the service until buying feels like checkout. Fixed price, fixed deadline, show before and after."),
]
def demo_card(d,filterable=False):
    attrs=f' data-card data-cat="{d["cat"]}" data-rev="{d["bucket"]}"' if filterable else ''
    return (f'<a class="card story-card"{attrs} href="/case-studies/{d["slug"]}/">'
      f'<img class="story-img" src="/featured/{d["slug"]}.webp" alt="Demo story: How I made {d["rev"]} with {d["product"]} — example image" width="1200" height="630" loading="lazy">'
      f'<span class="demo-badge">DEMO</span> <span class="tag">{d["catname"]}</span>'
      f'<p class="story-rev">{d["rev"]}</p><h3>How I made {d["rev"]} with {d["product"]}</h3>'
      f'<p>{d["tagline"]}</p><p class="story-meta">Demo story · {d["time1k"]} to first $1K · Cost to start {d["cost"]}</p>'
      f'<p><strong>Read demo story →</strong></p></a>')
DEMO_CARDS="".join(demo_card(d) for d in DEMOS)
DEMO_CARDS_FILTER="".join(demo_card(d,True) for d in DEMOS)

# ===== CURATED profiles: real products, revenue as stated by public source, founder has NOT submitted yet =====
import html as _h
def esc(x): return _h.escape(str(x or ""),quote=True)
_cur_path=os.path.expanduser("~/workspace/howimade1k/curated.json")
CURATED=json.load(open(_cur_path)) if os.path.exists(_cur_path) else []
CATSLUG={n:s for s,n,d in CATS}
def bucket_of(v):
    try: v=float(v)
    except: return "1k-5k"
    return "10k-plus" if v>=10000 else "5k-10k" if v>=5000 else "1k-5k"
def featured_label(c):
    src=c.get("source_name","")
    if src.startswith("TrustMRR via"): return "Featured · Revenue verified via TrustMRR"
    if src.startswith("TrustMRR"): return "Featured · Revenue verified on TrustMRR"
    if "Indie Hackers" in src: return "Featured · Founder-reported on Indie Hackers"
    if "Starter Story" in src: return "Featured · Founder-reported on Starter Story"
    return "Featured · Revenue as stated by "+src
def rev_short(v):
    try: v=float(v)
    except: return "$1K"
    return ("$"+f"{v/1000:.1f}".replace(".0","")+"K") if v>=1000 else f"${v:,.0f}"
def story_title(c): return f"How I made {rev_short(c.get('revenue_value'))} with {c['product']}"
def featured_img(c): return f"/featured/{c['slug']}.webp"
def curated_card(c,filterable=False):
    attrs=f' data-card data-cat="{CATSLUG.get(c["category"],"")}" data-rev="{bucket_of(c.get("revenue_value"))}"' if filterable else ''
    return (f'<a class="card story-card"{attrs} href="/curated/{c["slug"]}/">'
      f'<img class="story-img" src="{featured_img(c)}" alt="{esc(story_title(c))} — featured image" width="1200" height="630" loading="lazy">'
      f'<span class="curated-badge">FEATURED</span> <span class="tag">{esc(c["category"])}</span>'
      f'<p class="story-rev{" rev-long" if len(c["revenue_display"])>18 else ""}">{esc(c["revenue_display"])}</p><h3>{esc(story_title(c))}</h3>'
      f'<p>{esc(c["tagline"])}</p>'
      f'<p><strong>Read the story →</strong></p></a>')

def stat_box(value,label):
    v=str(value or "—").strip()
    if len(v)<=30:
        inner=f"<strong>{esc(v)}</strong>"
    else:
        excerpt=v[:117].rsplit(" ",1)[0]+"…" if len(v)>120 else v
        inner=f'<div class="stat-text">{esc(excerpt)}</div>'
    return f'<div class="stat"><span class="stat-label">{label}</span>{inner}</div>'
CURATED_CARDS="".join(curated_card(c) for c in CURATED)
CURATED_CARDS_FILTER="".join(curated_card(c,True) for c in CURATED)


urls=[]
# HOME
catcards="".join(f'<a class="card" data-card data-cat="{s}" href="/categories/{s}/"><span class="tag">{n}</span><h3 style="margin-top:12px">{n} case studies</h3><p>{d}. Every story crossed $1K online first.</p></a>' for s,n,d in CATS)
body=f"""
<div class="wrap hero"><span class="kicker">Only products that made over $1,000 online</span>
<h1>How real builders made their first $1K online.</h1>
<p class="lead">No guru theory. No rented Lamborghinis. Builders write their own case study, show a short screen video of crossing $1K, and get visibility plus a backlink. You read exactly what worked.</p>
<p style="margin-top:26px"><a class="btn" href="/submit/">Publish your case study</a> <a class="btn ghost" href="/case-studies/">Browse case studies</a></p>
<div class="stats"><div class="stat"><strong>$1,000+</strong><span>minimum revenue to publish</span></div><div class="stat"><strong>100%</strong><span>builder-written stories</span></div><div class="stat"><strong>Free</strong><span>to read, free to submit</span></div><div class="stat"><strong>1</strong><span>dofollow backlink per story</span></div></div></div>
<section><div class="wrap grid2"><div><h2>The receipt is the entry ticket.</h2><p class="lead">Most case study sites interview winners and hide the playbook behind a paywall. We flip it: the builder writes, a short screen video of the result is checked, the full story stays free, and the builder earns the backlink.</p>
<p><a href="/guidelines/">See the proof rules</a> · <a href="/template/">See the template</a></p></div>
<div class="receipt"><div><span>PRODUCT</span><strong>Your product here</strong></div><div><span>REVENUE</span><strong>Over $1,000 online</strong></div><div><span>SCREEN VIDEO</span><strong>Checked before publish</strong></div><div><span>YOU GET</span><strong>Visibility + backlink</strong></div><div><span>READERS GET</span><strong>The full playbook, free</strong></div><p><span class="stamp">OVER $1K ✓</span></p></div></div></section>
<section><div class="wrap"><h2>Pick a category. Steal the playbook.</h2><p class="lead">Filter by what you want to build. Each category collects only products that already crossed $1K.</p>
<div class="filters"><input id="q" type="search" placeholder="Search categories, tools, channels…" aria-label="Search"><select id="fcat"><option value="">All categories</option>{''.join(f'<option value="{s}">{n}</option>' for s,n,d in CATS)}</select><select id="frev"><option value="">Any revenue</option><option value="1k-5k">$1K–$5K</option><option value="5k-10k">$5K–$10K</option><option value="10k-plus">$10K+</option></select></div>
<div class="grid">{catcards}</div><div class="empty" id="nores" style="display:none"><h3>No match yet</h3><p>Try another search, or be the first in this category.</p></div></div></section>
<section><div class="wrap"><h2>How publishing works</h2><div class="steps">
<div class="step"><b>1</b><h3>Cross $1K</h3><p>Your product made over $1,000 online. Total or monthly, both count.</p></div>
<div class="step"><b>2</b><h3>Write it</h3><p>Use the 6-step wizard. Timeline, exact channels, numbers, mistakes, lessons.</p></div>
<div class="step"><b>3</b><h3>Show the result</h3><p>Upload a short screen-record video showing over $1K. That is it — no technical checks. It stays private.</p></div>
<div class="step"><b>4</b><h3>Get published</h3><p>Your story goes live free to read, with a backlink to your product.</p></div></div></div></section>
<section><div class="wrap"><h2>Real published case studies</h2><p class="lead">Builder-written, short screen video checked before publishing.</p><div class="grid" id="realstories" style="margin-top:26px"></div><div class="empty" id="realempty" style="margin-top:20px"><h3>Founding real stories are being collected now.</h3><p>Yours could be the first builder-written, screen-video-checked story here.</p><a class="btn" href="/submit/">Publish yours</a></div></div></section>
<section><div class="wrap"><span class="curated-badge">FEATURED</span><h2 style="margin-top:12px">Featured products over $1K.</h2><p class="lead">Real products that crossed $1K online. Founders can claim their profile by submitting their own case study and short screen video.</p><div class="grid" style="margin-top:26px">{CURATED_CARDS}</div></div></section>
<section><div class="wrap"><span class="demo-badge">DEMO</span><h2 style="margin-top:12px">Demo stories — see how it looks.</h2><p class="lead">These 6 stories are <strong>examples only, clearly labelled DEMO</strong> — not real builders and not real revenue. They show the exact format your real story will get.</p><div class="grid" style="margin-top:26px">{DEMO_CARDS}</div></div></section>
<section><div class="wrap prose"><h2>What is How I Made 1K Online?</h2><p class="lead">How I Made 1K Online is a free case-study database where builders publish how their product made over $1,000 online. Every real story is builder-written, shows revenue, cost to start, time to first $1K, exact channels and mistakes, and is checked with one short screen video of the result before publishing. Screenshots are not accepted and there are no technical ownership checks.</p>
<h2>How do I publish my case study?</h2><p>Cross $1,000 online, complete the <a href="/submit/">6-step wizard</a>, and upload a short screen-record video showing the result. Your story publishes free to read with a dofollow backlink to your product. See <a href="/guidelines/">eligibility</a> and the <a href="/template/">case study template</a>.</p></div></section>
<section><div class="wrap"><div class="empty"><span class="tag">Founding stories</span><h2 style="margin-top:14px">The first real case studies are being collected now.</h2><p class="lead" style="margin:0 auto 22px">Demo stories above are examples only. Real stories publish only when a builder crosses $1K and shows a short screen video of the result. Yours could be the first real one.</p><a class="btn" href="/submit/">Be the first real case study</a></div></div></section>
"""
urls.append(page("","How I Made $1K Online — Real Builder Case Studies Over $1,000","Builder-written case studies from products that made over $1,000 online. Short screen video checked, free to read, backlink for every builder.",body,{"@context":"https://schema.org","@type":"WebSite","name":"How I Made 1K Online","url":BASE+"/","description":"Builder-written case studies from products that made over $1,000 online.","potentialAction":{"@type":"SearchAction","target":BASE+"/case-studies/?q={query}","query-input":"required name=query"}}))
# CASE STUDIES
body=f"""<div class="wrap hero"><span class="kicker">Case study database</span><h1>Every story here crossed $1K.</h1><p class="lead">Search and filter by category and revenue. No story is published without a short screen video of the result, Demo stories are labelled DEMO; the real list grows only with real builders.</p>
<div class="filters"><input id="q" type="search" placeholder="Search product, tool, channel…"><select id="fcat"><option value="">All categories</option>{''.join(f'<option value="{s}">{n}</option>' for s,n,d in CATS)}</select><select id="frev"><option value="">Any revenue</option><option value="1k-5k">$1K–$5K</option><option value="5k-10k">$5K–$10K</option><option value="10k-plus">$10K+</option></select></div>
<h2 style="margin-top:30px">Real published case studies</h2><p>Builder-written, short screen video checked.</p>
<div class="grid" id="realstories"></div><div class="empty" id="realempty" style="margin-top:16px"><h3>No real published stories yet — founding spots open.</h3><p><a class="btn" href="/submit/">Submit the first real case study</a></p></div>
<h2 style="margin-top:44px"><span class="curated-badge">FEATURED</span> Featured products over $1K</h2>
<p>Founders: claim your profile with your own case study + short screen video.</p>
<div class="grid">{CURATED_CARDS_FILTER}</div>
<h2 style="margin-top:44px"><span class="demo-badge">DEMO</span> Demo stories</h2>
<p><strong>The 6 stories below are demos</strong> — examples of the format, not real builders or real revenue.</p>
<div class="grid">{DEMO_CARDS_FILTER}</div><div class="empty" id="nores" style="display:none;margin-top:16px"><h3>No demo match</h3><p>Try another search or filter.</p></div>
<div class="empty" style="margin-top:28px"><h2>Crossed $1K? Publish the real story.</h2><p class="lead" style="margin:0 auto 22px">That is on purpose. Demos are labelled, real revenue is never faked. If your product made over $1K online, publish the first real story and take the founding spot.</p><a class="btn" href="/submit/">Submit the first real case study</a></div></div>"""
urls.append(page("case-studies","Case Studies Over $1K | How I Made 1K Online","Browse builder-written case studies from products that made over $1,000 online, filtered by category and revenue.",body))
# CATEGORIES index + each
urls.append(page("categories","Categories | How I Made 1K Online","Browse $1K+ case studies by category: micro SaaS, AI tools, digital products, apps, content sites and more.",f'<div class="wrap hero"><h1>Categories</h1><p class="lead">Pick what you want to build. Read only from builders who already got paid.</p><div class="grid" style="margin-top:30px">{catcards}</div></div>'))
for s,n,d in CATS:
    _demo=[x for x in DEMOS if x["cat"]==s]
    _cur=[c for c in CURATED if c["category"]==n]
    cur_html=(f'<h2 style="margin-top:36px"><span class="curated-badge">FEATURED</span> Featured {n} products over $1K</h2><div class="grid">'+ "".join(curated_card(c) for c in _cur) +'</div>') if _cur else ''
    real_html=f'<h2 style="margin-top:36px">Real published {n} case studies</h2><div class="grid" id="realstories" data-category="{n}"></div><div class="empty" id="realempty" style="margin-top:16px"><h3>First real {n} story wanted.</h3><p><a class="btn" href="/submit/">Submit yours</a></p></div>'
    demo_html=(f'<p style="margin-top:26px"><span class="demo-badge">DEMO</span> <strong>Example {n} story</strong> — not a real builder.</p><div class="grid">'+ "".join(demo_card(x) for x in _demo) +'</div>') if _demo else ''
    body=f"""<div class="wrap hero"><span class="kicker">{n}</span><h1>{n} that made over $1K online</h1><p class="lead">{d}. Case studies in this category are written by the builder, with a short screen video of the result checked before publishing: revenue, cost to start, time to first $1K, tools and channels.</p>
    {real_html}{cur_html}{demo_html}
    <div class="empty" style="margin-top:28px"><h2>First real {n} story wanted.</h2><p>Built a {n.lower()} product that crossed $1,000 online? Publish your case study, get visibility and a backlink.</p><a class="btn" href="/submit/">Submit your case study</a></div>
    <p style="margin-top:22px"><strong>Other categories:</strong> {' · '.join(f'<a href="/categories/{x}/">{y}</a>' for x,y,z in CATS if x!=s)}</p>
    <section><h2>What every {n} case study must show</h2><div class="grid"><div class="card"><h3>Short screen video</h3><p>Over $1,000 earned online, shown in one short screen-record video, checked privately. Screenshots are not accepted.</p></div><div class="card"><h3>Cost and timeline</h3><p>What it cost to start and how long the first $1K actually took.</p></div><div class="card"><h3>Tools and channels</h3><p>The exact stack and where the first customers came from.</p></div></div></section></div>"""
    urls.append(page(f"categories/{s}",f"{n} Case Studies Over $1K | How I Made 1K Online",f"Builder-written {n} case studies from products that made over $1,000 online. Short screen video checked, free to read.",body))

# DEMO detail pages (noindex, excluded from sitemap/llms)
for d in DEMOS:
    banner='<div class="demo-banner"><span class="demo-badge">DEMO</span> <strong>Demo story — example only.</strong> This is not a real builder, product or revenue. It shows exactly how a real published case study will look.</div>'
    body=f"""<div class="wrap hero prose" style="max-width:860px"><span class="demo-badge">DEMO</span> <span class="tag">{d['catname']}</span>
<h1>How I made {d['rev']} with {d['product']}</h1><p class="lead">{d['tagline']}</p><img class="story-hero-img" src="/featured/{d['slug']}.webp" alt="Demo story: How I made {d['rev']} with {d['product']} — example image" width="1200" height="630">{banner}
<div class="story-receipt"><div class="stat"><strong>{d['rev']}</strong><span>{d['revfull']} (demo)</span></div><div class="stat"><strong>{d['time1k']}</strong><span>time to first $1K</span></div><div class="stat"><strong>{d['cost']}</strong><span>cost to start</span></div><div class="stat"><strong>{d['customers'].split()[0]}</strong><span>paying customers</span></div></div>
<div class="receipt"><div><span>PRODUCT</span><strong>{d['product']} (demo)</strong></div><div><span>BUILDER</span><strong>{d['builder']} · {d['role']}</strong></div><div><span>LAUNCHED</span><strong>{d['launch']}</strong></div><div><span>FIRST SALE</span><strong>{d['firstsale']}</strong></div><div><span>PRICING</span><strong>{d['pricing']}</strong></div><div><span>MONTHLY COSTS</span><strong>{d['monthly']}</strong></div><div><span>TEAM</span><strong>{d['team']}</strong></div><p><span class="stamp">DEMO · OVER $1K</span></p></div>
<h2 style="margin-top:40px">The idea</h2><p>{d['idea']}</p>
<h2>Building the first version</h2><p>{d['build']}</p>
<h2>First customer</h2><p>{d['first']}</p>
<h2>First 10 customers</h2><p>{d['first10']}</p>
<h2>Channels that worked</h2><p>{d['channels']}.</p>
<h2>Tools / stack</h2><p>{d['tools']}.</p>
<h2>What worked</h2><p>{d['worked']}</p>
<h2>What failed</h2><p>{d['failed']}</p>
<h2>Numbers breakdown</h2><p>{d['numbers']}</p>
<h2>Lessons + advice</h2><p>{d['advice']}</p>
{banner}
<p><a class="btn" href="/submit/">Publish your real case study</a> <a class="btn ghost" href="/case-studies/">All stories</a></p></div>"""
    urls.append(page(f"case-studies/{d['slug']}",f"[DEMO] How I made {d['rev']} with {d['product']} | How I Made 1K Online",f"Demo example story (not real): how a {d['catname'].lower()} product could make {d['rev']} online. Real stories need a short screen video of the result.",body,noindex=True))

# CURATED detail pages: full form sections from public sources, featured image, title format
for c in CURATED:
    claim=f"/submit/?claim={esc(c['product'])}&url={esc(c['product_url'])}"
    nd="Not publicly disclosed yet — the founder can add this when claiming the profile."
    def f(key,fallback=None): return esc(c.get(key) or fallback or nd)
    def sec(title,key,fallback=None):
        return f'<h2 style="margin-top:40px">{title}</h2><p>{f(key,fallback)}</p>'
    chans=c.get("channels") or []
    chans_html=", ".join(esc(x) for x in chans) if chans else nd
    receipt_rows=[("PRODUCT",c["product"]),("BUILDER",c.get("founder") or nd),("CATEGORY",c["category"]),
      ("BUSINESS MODEL",c.get("model") or nd),("REVENUE",c["revenue_display"]),("LAUNCHED",c.get("launch") or nd),
      ("FIRST SALE",c.get("first_sale") or nd),("TIME TO FIRST $1K",c.get("time_to_1k") or nd),
      ("COST TO START",c.get("cost_to_start") or nd),("PRICING",c.get("pricing") or nd),
      ("PAYING CUSTOMERS",c.get("customers") or nd),("MONTHLY COSTS",c.get("monthly_costs") or nd),
      ("TEAM",c.get("team") or nd),("TOOLS / STACK",c.get("tools") or nd)]
    receipt="".join(f"<div><span>{k}</span><strong>{esc(v)}</strong></div>" for k,v in receipt_rows)
    body=f"""<div class="wrap hero prose" style="max-width:860px"><span class="curated-badge">FEATURED</span> <span class="tag">{esc(c['category'])}</span>
<h1>{esc(story_title(c))}</h1><p class="lead">{esc(c['tagline'])}</p>
<img class="story-hero-img" src="{featured_img(c)}" alt="{esc(story_title(c))} — featured image" width="1200" height="630">
<div class="story-receipt">{stat_box(c['revenue_display'],'revenue')}{stat_box(c.get('time_to_1k') or '—','time to first $1K')}{stat_box(c.get('cost_to_start') or '—','cost to start')}{stat_box(c.get('customers') or '—','paying customers')}</div>
<div class="receipt">{receipt}<p><span class="stamp">FEATURED · OVER $1K</span></p></div>
{sec("The idea","idea",c["tagline"]+" "+c.get("about",""))}
{sec("Building the first version","build")}
{sec("First customer","first_customer")}
{sec("First 10 customers","first10")}
<h2 style="margin-top:40px">Channels that worked</h2><p>{chans_html}</p>
{sec("Tools / stack","tools")}
{sec("What worked","worked")}
{sec("What failed","failed")}
{sec("Numbers breakdown","numbers",f"{c['product']} is at {c['revenue_display']} ({featured_label(c).lower()}). Pricing: {c.get('pricing') or nd}")}
{sec("Lessons + advice","advice")}
<p style="margin-top:36px"><a class="btn" href="{esc(c['product_url'])}" rel="noopener" target="_blank">Visit {esc(c['product'])} →</a> <a class="btn ghost" href="/case-studies/">All stories</a></p>
<p class="hint" style="font-size:13px;margin-top:36px;border-top:1px solid var(--line);padding-top:14px">{esc(featured_label(c))} · Source: <a href="{esc(c['source_url'])}" rel="noopener" target="_blank">{esc(c['source_name'])}{(' · '+esc(c['source_date'])) if c.get('source_date') else ''} ↗</a>{''.join(f' · <a href="{esc(u)}" rel="noopener" target="_blank">source ↗</a>' for u in (c.get('sources') or [])[:4])}<br>Featured profile compiled from public sources, not a builder-written case study submitted to How I Made 1K Online. Figures change over time. Founder? <a href="{claim}">Claim this profile</a> with your own case study and short screen video.</p></div>"""
    urls.append(page(f"curated/{c['slug']}",f"{story_title(c)} | How I Made 1K Online",f"{story_title(c)}: {c['tagline']} {featured_label(c)}. Source: {c['source_name']}.",body,{"@type":"Article","headline":story_title(c),"image":BASE+featured_img(c),"about":{"@type":"Product","name":c['product'],"url":c['product_url']},"citation":c['source_url'],"author":{"@id":BASE+"/#org"}},og_image=BASE+featured_img(c)))
# Dynamic real story page (client-rendered from public view)
urls.append(page("case-studies/story","Case study | How I Made 1K Online","Builder-written case study from a product that made over $1,000 online, short screen video checked before publishing.",'<div class="wrap hero prose" style="max-width:860px" id="storydetail"><h1>Loading case study…</h1></div>',noindex=True))

# SUBMIT WIZARD — 6 steps, short screen video only (no technical ownership proof, per Rubel 2026-12-14)
opts="".join(f'<option value="{n}">{n}</option>' for s,n,d in CATS)
chans=["SEO / Google","X / Twitter","Reddit","Product Hunt","Indie Hackers","YouTube","TikTok / Reels","Newsletter / email","Communities / Discord","App store search","Paid ads","Affiliates / partners","Directories / launch sites","Word of mouth","Cold outreach"]
checkgrid="".join(f'<label><input type="checkbox" name="channel" value="{c}">{c}</label>' for c in chans)
body=f"""<div class="wrap hero"><span class="kicker">Builder submission wizard</span><h1>Publish your $1K case study.</h1><p class="lead">Six short steps, about 10 minutes. Specific numbers beat long essays. Your draft autosaves on this device. The only proof we ask for is a short screen-record video showing your result. Screenshots are not accepted. Nothing technical. It is checked privately and never published.</p>
<div class="proofbox" style="margin:22px 0"><h3>Sign in with Google to submit</h3><p class="hint" style="font-size:14px" id="authstatus">You can fill the wizard first — your draft autosaves. Submitting uses Google sign-in / sign-up (no password), then returns you here with your draft and proof video restored.</p><p style="margin:12px 0 0"><button class="btn" id="googleauth" type="button"><span class="g-dot">G</span>&nbsp; Sign in / sign up with Google</button></p></div>
<p><strong id="wtitle">Step 1 of 6</strong></p><div class="wizbar"><span></span><span></span><span></span><span></span><span></span><span></span></div>
<form id="wizard" onsubmit="return false" novalidate>
<div class="wstep" data-title="Product + result"><h2>1. Your product and your result</h2>
<div class="gridform"><div><label>Product name *</label><input id="product" required maxlength="80" placeholder="e.g. BooklierAI"></div>
<div><label>Product URL (gets the backlink) *</label><input id="url" required type="url" placeholder="https://yourproduct.com"></div></div>
<label>One-liner: what it does, for whom *</label><input id="tagline" required maxlength="120" placeholder="e.g. Turns a book idea into a KDP-ready paperback for first-time authors">
<div class="gridform"><div><label>Category *</label><select id="category" required>{opts}</select></div>
<div><label>Business model *</label><select id="model" required><option>Subscription (SaaS)</option><option>One-time sales</option><option>Freemium</option><option>Ads / sponsorship</option><option>Affiliate</option><option>Marketplace / commission</option><option>Productized service</option><option>Other</option></select></div></div>
<div class="gridform"><div><label>Revenue made online (USD) *</label><input id="revenue" required inputmode="decimal" placeholder="e.g. 4240" aria-describedby="revenueerror"><p class="field-error" id="revenueerror" role="alert" hidden></p><p class="hint">Must be over $1,000. This becomes your title: How I made $4K with [Product].</p></div>
<div><label>Revenue type + period *</label><select id="revtype" required><option>Total revenue</option><option>Monthly revenue</option><option>Monthly recurring revenue</option></select><input id="revperiod" required placeholder="Period, e.g. Jan–Jun 2026 / last 30 days" style="margin-top:8px"></div></div>
<div class="proofbox"><h3>Show your result — short screen video *</h3>
<p class="hint" style="font-size:14px">That is the only proof. No ownership checks, nothing technical. Record your screen for <strong>30-60 seconds</strong> showing revenue over $1K, then upload that video. Screenshots are not accepted. Private, never published. Hide customer names, emails and bank details.</p>
<label class="uploadbox" id="proofdrop" for="prooffile"><span class="upload-ico" aria-hidden="true">↑</span><strong id="proofprompt">Tap to upload short screen video</strong><small>MP4, MOV or WebM · 30-60 seconds is perfect · up to 8 MB direct (bigger video? paste a link below)</small></label>
<input id="prooffile" class="sr-only-file" type="file" accept="video/mp4,video/quicktime,video/webm">
<div class="proof-preview" id="proofpreview" hidden></div>
<p class="orline">or paste a link</p>
<label>Link to your screen video</label><input id="proof" type="url" inputmode="url" placeholder="https://drive.google.com/… or Loom / YouTube unlisted link" aria-describedby="prooferror"><p class="field-error" id="prooferror" role="alert" hidden></p>
<p class="hint">The video link must open for us and show the amount over $1K. Make sure sharing is set so anyone with the link can view it.</p>
<label>Where is the video from?</label><select id="provider"><option>Stripe</option><option>Gumroad</option><option>Paddle</option><option>Lemon Squeezy</option><option>PayPal</option><option>App Store / Google Play</option><option>Shopify / WooCommerce</option><option>Other</option></select></div>
<div class="proofbox"><h3>Featured image for your story *</h3>
<p class="hint" style="font-size:14px">Every story shows an image. Upload a product screenshot, dashboard-free product visual, or brand image you own (JPG/PNG/WebP, landscape works best), or paste an image link. This one <strong>is published</strong> with your story — unlike your private proof video.</p>
<label class="uploadbox" id="imgdrop" for="imgfile"><span class="upload-ico" aria-hidden="true">↑</span><strong id="imgprompt">Tap to upload featured image</strong><small>JPG, PNG or WebP · landscape 1200×630 ideal · we resize it for you</small></label>
<input id="imgfile" class="sr-only-file" type="file" accept="image/jpeg,image/png,image/webp">
<div class="proof-preview" id="imgpreview" hidden></div>
<p class="orline">or paste a link</p>
<label>Featured image link</label><input id="imgurl" type="url" inputmode="url" placeholder="https://yourproduct.com/og-image.png" aria-describedby="imgurlerror"><p class="field-error" id="imgurlerror" role="alert" hidden></p>
<label>Image alt text</label><input id="imgalt" maxlength="140" placeholder="e.g. BooklierAI dashboard turning a manuscript into a paperback"></div>
<div class="wnav"><span></span><button class="btn" data-next type="button">Continue</button></div></div>

<div class="wstep" data-title="Timeline + numbers"><h2>2. Timeline and the numbers readers came for</h2>
<div class="gridform"><div><label>Your name *</label><input id="builder" required autocomplete="name"></div>
<div><label>Contact email (private) *</label><input id="email" required type="email" autocomplete="email"></div></div>
<div class="gridform"><div><label>Your role *</label><select id="role" required><option>Solo founder</option><option>Co-founder</option><option>Indie maker</option><option>Team member</option></select></div>
<div><label>Team size</label><input id="team" placeholder="e.g. Solo / 2 founders, no employees"></div></div>
<div class="gridform"><div><label>Launch month *</label><input id="launch" required type="month"></div>
<div><label>Time to first sale *</label><input id="firstsale" required placeholder="e.g. 9 days after launch"></div></div>
<div class="gridform"><div><label>Time to first $1K *</label><input id="timeline" required placeholder="e.g. 47 days"></div>
<div><label>Cost to start (USD) *</label><input id="cost" required placeholder="e.g. $38 domain + hosting"></div></div>
<div class="gridform"><div><label>Pricing *</label><input id="pricing" required placeholder="e.g. $19/mo, $49 lifetime"></div>
<div><label>Paying customers so far *</label><input id="customers" required inputmode="numeric" placeholder="e.g. 86"></div></div>
<label>Monthly costs now</label><input id="monthlycost" placeholder="e.g. $42/mo hosting + tools">
<label>Tools / stack (with what each costs, if you can)</label><input id="tools" placeholder="e.g. Next.js, Supabase free, Stripe, Vercel $20/mo">
<div class="wnav"><button class="btn ghost" data-back type="button">Back</button><button class="btn" data-next type="button">Continue</button></div></div>

<div class="wstep" data-title="Customers + channels"><h2>3. Exactly where customers came from</h2>
<label>Channels that brought paying customers * <span class="hint">(tick all that worked)</span></label><div class="checkgrid">{checkgrid}</div>
<label>First 10 customers — exact tactic, post, or outreach that got them <span class="count" data-count="first10"></span></label><textarea id="first10" rows="4" required minlength="120" placeholder="e.g. Posted the build log in r/SaaS on 3 Mar, 214 upvotes, 11 trials, 4 paid. Link the post if public."></textarea>
<label>First customer story * <span class="count" data-count="first"></span></label><textarea id="first" rows="4" required minlength="120" placeholder="Who were they, how did they find you, what did they pay, what did they say?"></textarea>
<div class="wnav"><button class="btn ghost" data-back type="button">Back</button><button class="btn" data-next type="button">Continue</button></div></div>

<div class="wstep" data-title="Idea + build"><h2>4. The idea and building it</h2>
<label>The idea — problem, customer, why you? * <span class="count" data-count="idea"></span></label><textarea id="idea" rows="5" required minlength="200" placeholder="What painful problem, who had it, how did you know, what existed before?"></textarea>
<label>Building the first version * <span class="count" data-count="buildstory"></span></label><textarea id="buildstory" rows="5" required minlength="200" placeholder="How long, what you cut, hardest part, what the v1 could and could not do."></textarea>
<div class="wnav"><button class="btn ghost" data-back type="button">Back</button><button class="btn" data-next type="button">Continue</button></div></div>

<div class="wstep" data-title="Playbook + lessons"><h2>5. What worked, what failed, the numbers</h2>
<label>What worked — exact tactics with numbers * <span class="count" data-count="worked"></span></label><textarea id="worked" rows="5" required minlength="200" placeholder="Channel, action, date, result. e.g. 20 SEO pages in May brought 3,100 visits and 41 sales."></textarea>
<label>What failed / biggest mistakes * <span class="count" data-count="failed"></span></label><textarea id="failed" rows="4" required minlength="120" placeholder="Money or time wasted, channel that flopped, pricing mistake. Honesty gets published."></textarea>
<label>Numbers breakdown * <span class="count" data-count="numbers"></span></label><textarea id="numbers" rows="4" required minlength="80" placeholder="Price x customers, conversion rate, churn/refunds, profit after costs."></textarea>
<label>Lessons + advice if starting today * <span class="count" data-count="advice"></span></label><textarea id="advice" rows="4" required minlength="120" placeholder="The 3 things you would do first, in order."></textarea>
<div class="wnav"><button class="btn ghost" data-back type="button">Back</button><button class="btn" data-next type="button">Review</button></div></div>

<div class="wstep" data-title="Review + send"><h2 id="storytitle">How I made $1K with your product</h2><p><span class="tag">Auto title: How I made $4K / $10K with [Product]</span></p>
<label>Builder social link (X, Indie Hackers, LinkedIn)</label><input id="social" type="url" placeholder="https://x.com/you">
<label style="font-weight:600"><input type="checkbox" id="confirm" required style="width:auto;margin-right:8px"> I confirm revenue is over $1,000 online and my screen video shows the real result. *</label>
<p class="lead">Submit, or download/copy the packet and attach your short screen video. It stays private; the story publishes free with a backlink to your product.</p>
<textarea id="packet" rows="18" readonly></textarea>
<div class="submit-status" id="submitstatus" role="status" aria-live="polite"></div>
<div class="wnav"><button class="btn ghost" data-back type="button">Back</button><span><button class="btn ghost" id="copy" type="button">Copy packet</button> <button class="btn ghost" id="download" type="button">Download packet</button> <button class="btn" id="submitdb" type="button">Submit case study</button></span></div></div>
</form></div>"""
urls.append(page("submit","Submit Your $1K Case Study | How I Made 1K Online","Builders over $1,000 online: upload a short screen video of your result, share exact channels and numbers, get visibility and a backlink.",body))
# GUIDELINES
body="""<div class="wrap hero prose"><span class="kicker">Guidelines</span><h1>Eligibility: show the result.</h1>
<p class="lead">One rule keeps this site honest: only products that made over $1,000 online get published.</p>
<h2>Who can publish</h2><ul><li>Your product earned <strong>over $1,000 online</strong> — total, monthly, or recurring.</li><li>You are the builder or a co-founder who can tell the real story.</li><li>The money came from customers online, not salary, grants, or selling the business.</li></ul>
<h2>The only proof: a short screen video</h2><p>Upload <strong>one short screen-record video</strong> (30-60 seconds is perfect) showing your result. <strong>Screenshots are not accepted.</strong> For example, record your Stripe, Gumroad, Paddle, Lemon Squeezy, PayPal, app store or store dashboard with revenue over $1K. You can upload the file in the wizard or paste a link to it (Drive, Loom, YouTube unlisted).</p><p><strong>No ownership proof. Nothing technical.</strong> We do not ask for DNS records, meta tags, domain email codes or analytics access. Just show the result.</p><ul><li>It should show the amount over $1,000 and, if visible, the product/account name and date range.</li><li>Hide customer names, emails and bank details before sending.</li><li>If you paste a link, make sure anyone with the link can open it.</li></ul><p>Your screen video is checked privately and never published.</p>
<h2>What gets rejected</h2><ul><li>Revenue claims with no screen video, a screenshot instead of a video, or a link that does not open or does not show over $1K.</li><li>Copied or invented stories submitted as real. (Our 6 DEMO stories are labelled examples, never presented as real.)</li><li>Products that have not crossed $1K yet. Come back when you do — we will celebrate with you.</li></ul>
<h2>Featured profiles</h2><p>Some profiles are labelled <strong>FEATURED</strong>: real products over $1K with revenue verified on TrustMRR, or founder-reported on Indie Hackers / Starter Story, with the source named and linked. Featured does not mean the founder submitted to us; only builder-submitted stories carry the screen-video-checked mark. Founders can claim a featured profile via the wizard.</p>
<h2>What you get</h2><p>A published case study, free for anyone to read, with a dofollow backlink to your product and visibility to builders looking for their next idea.</p>
<p><a class="btn" href="/submit/">Start the wizard</a></p></div>"""
urls.append(page("guidelines","Eligibility Over $1K | How I Made 1K Online","Only products that made over $1,000 online can publish. Show a short screen video of the result — no technical ownership checks.",body))
# TEMPLATE
body="""<div class="wrap hero prose"><span class="kicker">Template</span><h1>The case study template.</h1><p class="lead">This is the exact structure every published story follows, so readers can compare playbooks fast. It is a template, not a real story.</p>
<table><tr><th>Section</th><th>What to write</th></tr>
<tr><td>Receipt</td><td>Product, revenue over $1K, cost to start, time to first $1K</td></tr>
<tr><td>The idea</td><td>Problem, customer, why you built it</td></tr>
<tr><td>First customer</td><td>Exactly how the first sale happened</td></tr>
<tr><td>Tools</td><td>Stack and what each tool cost</td></tr>
<tr><td>Channels</td><td>Where customers came from, ranked</td></tr>
<tr><td>What worked / failed</td><td>Honest wins and mistakes</td></tr>
<tr><td>Numbers</td><td>Price, customers, conversion, costs</td></tr>
<tr><td>Advice</td><td>What you would do first today</td></tr></table>
<p style="margin-top:24px"><a class="btn" href="/submit/">Write yours in the wizard</a></p></div>"""
urls.append(page("template","Case Study Template | How I Made 1K Online","The exact case study structure: receipt, idea, first customer, tools, channels, numbers and advice.",body))
# FAQ
faqs=[("Who can publish a case study?","Any builder whose product made over $1,000 online and can show a short screen video of the result. Total, monthly or recurring revenue all count."),("Is it free?","Yes. Reading is free and submitting is free. Builders get visibility and a backlink."),("What proof do I need?","Just a short screen-record video (30-60 seconds) showing revenue over $1K. Screenshots are not accepted. Upload the video in the wizard or paste a link to it. No ownership proof and nothing technical — no DNS, meta tags, email codes or analytics access. It is checked privately and never published."),("What if I made under $1K?","Keep building. The $1K bar is what makes every story here trustworthy. Submit once you cross it."),("Do I write it myself?","Yes. Builder-written is the point. The wizard guides you section by section."),("What is a featured profile?","A real product over $1K labelled FEATURED, with revenue verified on TrustMRR or founder-reported on Indie Hackers / Starter Story and the source linked. It is not a builder-written case study submitted to us. Founders can claim it by submitting their own case study and short screen video."),("How do I claim my featured profile?","Tap Claim on your profile, sign in with Google, complete the wizard and upload a short screen-record video of your result. Once checked, your builder-written story replaces the featured profile with a backlink to your product."),("What backlink do I get?","A dofollow link from your published case study to your product URL.")]
body='<div class="wrap hero prose faq"><h1>Frequently asked questions</h1>'+"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faqs)+'</div>'
urls.append(page("faq","FAQ | How I Made 1K Online","Who can publish, the short-screen-video rule, cost, backlinks and how the $1K case study site works.",body,{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}))
TRUST={
"about":("About","Builder-written case studies from products over $1,000 online, checked by short screen video, free to read, backlink per builder.",
"""<p class="lead">How I Made 1K Online collects builder-written case studies from products that made over $1,000 online.</p>
<h2>Why $1K?</h2><p>The first $1,000 is the hardest proof that strangers will pay. Below it, advice is theory. Above it, every tactic in the story has a receipt behind it. That bar keeps this database small, honest and useful.</p>
<h2>Three kinds of stories, always labelled</h2><ul><li><strong>Real published case studies</strong> — written by the builder, short screen video of the result checked privately before publishing.</li><li><strong>Featured profiles</strong> — real products over $1K, revenue verified on TrustMRR or founder-reported on Indie Hackers / Starter Story, source linked.</li><li><strong>Demo stories</strong> — labelled examples showing the format. Not real builders, not real revenue, excluded from search indexing.</li></ul>
<h2>What we never do</h2><p>We never invent revenue, users or stories. We never present a featured or demo profile as founder-submitted to us. Screenshots are not accepted as proof, and there are no technical ownership checks — just a short screen video showing the result.</p>
<p><a class="btn" href="/submit/">Publish your case study</a> <a class="btn ghost" href="/case-studies/">Browse stories</a></p>"""),
"privacy":("Privacy","How we handle submissions: your screen video is checked privately, never published, and personal data is never sold.",
"""<p class="lead">We collect only what you send in a submission.</p>
<h2>Your proof video</h2><p>Your short screen video is checked privately to verify revenue over $1K. It is never published, never shared, and only the site owner can view it in the admin panel. Hide customer names, emails and bank details before recording.</p>
<h2>Account and contact</h2><p>Submitting uses Google sign-in. We store your submission, product details and contact email so we can review and publish your story. Your contact email is never published.</p>
<h2>Drafts</h2><p>Wizard drafts autosave in your own browser (local storage / IndexedDB for the proof video) until you submit. Clearing browser data deletes them.</p>
<h2>Featured profiles</h2><p>Featured profiles use only public information with the source named and linked. Founders can claim, correct or request removal of a featured profile by submitting their case study or contacting us via the product site.</p>
<h2>Analytics</h2><p>We may use privacy-respecting analytics to count page views. We do not sell personal data.</p>"""),
"terms":("Terms","Submission terms: confirm your revenue is true and shown in a short screen video; stories publish free to read.",
"""<p class="lead">By submitting, you confirm your revenue claim is true and your screen video shows the real result.</p>
<h2>Submissions</h2><ul><li>Revenue must be over $1,000 online, from customers, shown in a short screen-record video. Screenshots are not accepted.</li><li>You must be the builder or co-founder, with the right to share the story.</li><li>We may edit for clarity, reject claims we cannot verify, and unpublish stories later found to be false.</li></ul>
<h2>Published stories</h2><p>Stories publish free for anyone to read, with a dofollow backlink to your product. You keep ownership of your story; you grant us the right to publish and promote it on this site.</p>
<h2>Featured profiles</h2><p>Featured profiles summarise public sources with links and name the revenue source. Founders may claim, correct or request removal.</p>
<h2>Demo stories</h2><p>Demo stories are fictional examples, labelled DEMO, and make no claim about any real product.</p>"""),
}
for slug,(title,desc,html) in TRUST.items():
    urls.append(page(slug,f"{title} | How I Made 1K Online",desc,f'<div class="wrap hero prose"><h1>{title}</h1>{html}</div>'))
_404url=page("404","Not found | How I Made 1K Online","Page not found. Browse case studies over $1K or publish yours.",'<div class="wrap hero"><h1>That page has not made $1K yet.</h1><p class="lead">It does not exist. Browse case studies or publish yours.</p><p><a class="btn" href="/case-studies/">Browse</a></p></div>',noindex=True)
open(os.path.join(ROOT,"404.html"),"w").write(open(os.path.join(ROOT,"404","index.html")).read())
urls.append(_404url)

# ===== ADMIN PANEL (noindex, not in sitemap/nav, RLS/RPC-gated to Rubel only) =====
ADMIN_JS=r"""
const $=id=>document.getElementById(id);
const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const safeUrl=u=>/^https?:\/\//i.test(u||'')?u:'';
let db=null,rows=[],filter='pending',query='';
function msg(t,cls){const m=$('adminmsg');if(!m)return;m.className='admin-msg '+(cls||'');m.textContent=t;m.style.display=t?'':'none'}
function show(id){['gate','claim','denied','panel'].forEach(x=>{const e=$(x);if(e)e.style.display=x===id?'':'none'})}
async function client(){if(db)return db;const c=window.HOWIMADE1K||{};
 if(!window.supabase||!window.supabase.createClient){
  const parts=await Promise.all([1,2,3].map(i=>fetch('/supabase-part'+i+'.js').then(r=>{if(!r.ok)throw new Error('Could not load database library');return r.arrayBuffer()})));
  const total=parts.reduce((a,b)=>a+b.byteLength,0),buf=new Uint8Array(total);let off=0;
  parts.forEach(b=>{buf.set(new Uint8Array(b),off);off+=b.byteLength});
  (0,eval)(new TextDecoder().decode(buf))}
 db=window.supabase.createClient(c.supabaseUrl,c.supabaseAnonKey);return db}
async function signIn(){const d=await client();msg('Redirecting to Google sign-in…');
 const {error}=await d.auth.signInWithOAuth({provider:'google',options:{redirectTo:location.origin+'/admin/'}});
 if(error)msg('Sign-in failed: '+error.message,'err')}
async function signOut(){const d=await client();await d.auth.signOut();location.reload()}
function fmtDate(x){return x?new Date(x).toLocaleString():'—'}
function money(x){const n=Number(x);return isFinite(n)?'$'+n.toLocaleString():'—'}
async function boot(){
 const d=await client();
 const {data:{user}}=await d.auth.getUser();
 if(!user){show('gate');msg('');$('who').textContent='';const so=$('signout');if(so)so.style.display='none';return}
 {const so=$('signout');if(so)so.style.display=''}
 $('who').textContent='Signed in as '+(user.email||'your Google account');
 const {data,error}=await d.rpc('admin_status');
 if(error){show('denied');$('deniedtitle').textContent='Admin setup not finished yet';
  $('deniedbody').textContent='The secure admin database setup has not been applied yet, so no one can see or approve submissions from here. Run supabase/admin-setup.sql once in the Supabase SQL editor, then reload this page.';
  msg('Database setup pending: '+error.message,'err');return}
 const st=Array.isArray(data)?data[0]:data;
 if(st&&st.is_admin){show('panel');await load();return}
 if(st&&!st.claimed){show('claim');msg('One-time setup: enter the admin claim code Muse gave you. After this, only this Google account can approve submissions.');return}
 show('denied');$('deniedtitle').textContent='This account is not the admin';
 $('deniedbody').textContent='Submissions are private. Only the site owner Google account can view or accept them. Sign out and sign in with the owner account.';
 msg('Access denied for this account.','err');
}
async function claim(){const code=$('claimcode').value.trim();if(!code)return msg('Enter the claim code.','err');
 const d=await client();$('claimbtn').disabled=true;msg('Claiming admin access…');
 const {error}=await d.rpc('claim_admin',{p_code:code});
 $('claimbtn').disabled=false;
 if(error)return msg('Claim failed: '+error.message,'err');
 msg('Admin claimed ✓ Loading submissions…','ok');await boot()}
async function load(){const d=await client();msg('Loading submissions…');
 const {data,error}=await d.rpc('admin_list_submissions');
 if(error)return msg('Could not load submissions: '+error.message,'err');
 rows=data||[];msg('');render()}
function counts(){const c={pending:0,published:0,rejected:0,all:rows.length};
 rows.forEach(r=>{if(c[r.status]!==undefined)c[r.status]++});return c}
function render(){const c=counts();
 document.querySelectorAll('[data-filter]').forEach(b=>{const f=b.dataset.filter;
  b.classList.toggle('on',f===filter);b.textContent=f[0].toUpperCase()+f.slice(1)+' ('+(c[f]??0)+')'});
 const q=query.toLowerCase();
 const list=rows.filter(r=>(filter==='all'||r.status===filter)&&(!q||JSON.stringify(r).toLowerCase().includes(q)));
 $('list').innerHTML=list.length?list.map(card).join(''):'<div class="empty"><h2>Nothing here.</h2><p>No '+esc(filter)+' submissions match.</p></div>';
 document.querySelectorAll('[data-act]').forEach(b=>b.onclick=()=>act(b.dataset.id,b.dataset.act,b));
 document.querySelectorAll('[data-detail]').forEach(b=>b.onclick=()=>detail(b.dataset.detail,b));
}
function card(r){const x=r.submission_data||{};
 return `<article class="sub-item"><div class="sub-top"><div><span class="pill ${esc(r.status)}">${esc(r.status)}</span>
 <h3>${esc(r.title)}</h3><p class="sub-meta">${esc(x.builder||'Builder')} · ${esc(r.category)} · submitted ${esc(fmtDate(r.created_at))}</p></div>
 <strong style="font-size:24px">${esc(money(r.revenue_usd))}</strong></div>
 <div class="sub-grid"><div class="stat"><strong>${esc(money(r.revenue_usd))}</strong><span>${esc(r.revenue_type||'Revenue')}</span></div>
 <div class="stat"><strong>${esc(r.time_to_1k||'—')}</strong><span>Time to first $1K</span></div>
 <div class="stat"><strong>${esc(r.cost_to_start||'—')}</strong><span>Cost to start</span></div>
 <div class="stat"><strong>${esc(x.customers||'—')}</strong><span>Paying customers</span></div></div>
 <p class="sub-meta">Product: ${safeUrl(r.product_url)?`<a href="${esc(r.product_url)}" target="_blank" rel="noopener noreferrer">${esc(r.product_url)}</a>`:esc(r.product_url)}
 ${x.email?` · Contact: <a href="mailto:${esc(x.email)}">${esc(x.email)}</a>`:''}
 ${x.tagline?`<br>${esc(x.tagline)}`:''}</p>
 ${x.featured_image_data||x.featured_image_url?`<img class="story-img" src="${esc(x.featured_image_data||x.featured_image_url)}" alt="${esc(x.featured_image_alt||r.title)}" width="1200" height="630" loading="lazy">`:'<p class="admin-msg err">No featured image on this submission.</p>'}
 <div id="detail-${esc(r.id)}"></div>
 <div class="sub-actions"><button class="btn ghost" data-detail="${esc(r.id)}" type="button">Read full story + proof video</button>
 ${r.status!=='published'?`<button class="btn" data-act="accept" data-id="${esc(r.id)}" type="button">✓ Accept &amp; publish</button>`:''}
 ${r.status==='published'?`<button class="btn ghost" data-act="unpublish" data-id="${esc(r.id)}" type="button">Unpublish</button>`:''}
 ${r.status!=='rejected'?`<button class="btn danger" data-act="reject" data-id="${esc(r.id)}" type="button">Reject</button>`:''}
 </div></article>`}
async function detail(id,btn){const d=await client();btn.disabled=true;btn.textContent='Loading…';
 const {data,error}=await d.rpc('admin_get_submission',{p_id:id});
 btn.disabled=false;btn.textContent='Read full story + proof video';
 if(error)return msg('Could not load story: '+error.message,'err');
 const r=Array.isArray(data)?data[0]:data;if(!r)return msg('Submission not found.','err');
 const x=r.submission_data||{};let proof='';
 if(x.proof_video_data)proof=`<video class="proof-player" controls playsinline src="${esc(x.proof_video_data)}"></video>`;
 else if(x.proof_storage_path){const {data:s}=await d.storage.from(x.proof_storage_bucket||'proof').createSignedUrl(x.proof_storage_path,3600);
  if(s&&s.signedUrl)proof=`<video class="proof-player" controls playsinline src="${esc(s.signedUrl)}"></video>`}
 const link=safeUrl(r.proof_url||x.proof_link);
 if(link)proof+=`<p><a class="btn ghost" href="${esc(link)}" target="_blank" rel="noopener noreferrer">Open private proof video link ↗</a></p>`;
 if(!proof)proof='<p class="admin-msg err">No proof video attached or linked. Do not accept until the builder sends a short screen video.</p>';
 const sec=(t,v)=>v?`<h4>${esc(t)}</h4><div>${esc(v)}</div>`:'';
 $('detail-'+id).innerHTML=`<div class="sub-body"><h4>Private proof video (never published)</h4>${proof}
 ${sec('One-liner',x.tagline)}${sec('Pricing',x.pricing)}${sec('Launch / first sale',[(x.launch||''),(x.firstsale||'')].filter(Boolean).join(' · '))}
 ${sec('Tools',(r.tools||[]).join(', '))}${sec('Channels',(r.channels||[]).join(', '))}
 ${sec('First 10 customers',x.first10)}${sec('The idea',r.idea)}${sec('Building it',x.buildstory)}
 ${sec('First customer',r.first_customer)}${sec('What worked',r.what_worked)}${sec('What failed',r.what_failed)}
 ${sec('Numbers',r.numbers)}${sec('Lessons + advice',r.advice)}
 ${x.social&&safeUrl(x.social)?`<h4>Builder social</h4><div><a href="${esc(x.social)}" target="_blank" rel="noopener noreferrer">${esc(x.social)}</a></div>`:''}
 </div>`}
async function act(id,action,btn){const labels={accept:'Accept and publish this story?',reject:'Reject this submission?',unpublish:'Unpublish this story (back to pending)?'};
 if(!confirm(labels[action]))return;
 const d=await client();btn.disabled=true;msg('Saving…');
 const {error}=await d.rpc('admin_set_status',{p_id:id,p_action:action});
 if(error){btn.disabled=false;return msg('Failed: '+error.message,'err')}
 msg(action==='accept'?'Accepted ✓ Story is published.':action==='reject'?'Rejected.':'Unpublished — back to pending.','ok');
 await load()}
document.addEventListener('DOMContentLoaded',()=>{
 $('signin').onclick=signIn;$('signout').onclick=signOut;$('signout2').onclick=signOut;$('signout3').onclick=signOut;
 $('claimbtn').onclick=claim;$('refresh').onclick=load;
 document.querySelectorAll('[data-filter]').forEach(b=>b.onclick=()=>{filter=b.dataset.filter;render()});
 $('search').addEventListener('input',e=>{query=e.target.value;render()});
 msg('Checking sign-in…');boot().catch(e=>{show('gate');msg('Admin failed to load: '+(e.message||e)+' — reload, or sign in again.','err')});

});
"""
admin_body="""<div class="admin-shell">
<div class="admin-head"><div><span class="kicker">Private · owner only</span><h1>Admin — submissions</h1>
<p class="lead" style="margin:0">Go through each story, watch the private proof video, then Accept or Reject.</p>
<p class="hint" id="who"></p></div><button class="btn ghost" id="signout" type="button" style="display:none">Sign out</button></div>
<div class="admin-msg" id="adminmsg" role="status" aria-live="polite" style="display:none"></div>

<div class="admin-card center" id="gate" style="display:none"><span class="tag">Secure admin</span>
<h2 style="margin-top:14px">Sign in to review submissions</h2>
<p>Only the site owner's Google account can see pending stories, private proof videos and contact details. Everyone else is denied by the database, not just this page.</p>
<button class="btn" id="signin" type="button"><span class="g-dot">G</span>&nbsp; Sign in with Google</button></div>

<div class="admin-card center" id="claim" style="display:none"><span class="tag">One-time setup</span>
<h2 style="margin-top:14px">Claim admin access</h2>
<p>Enter the one-time claim code Muse gave you. This locks admin to this Google account permanently. The code stops working after one use.</p>
<label for="claimcode">Admin claim code</label><input id="claimcode" autocomplete="off" placeholder="H1K-…">
<button class="btn" id="claimbtn" type="button">Claim admin access</button>
<button class="btn ghost" id="signout2" type="button">Sign out</button></div>

<div class="admin-card center" id="denied" style="display:none"><span class="tag">Private</span>
<h2 style="margin-top:14px" id="deniedtitle">Access denied</h2><p id="deniedbody"></p>
<button class="btn ghost" id="signout3" type="button">Sign out</button></div>

<div id="panel" style="display:none">
<div class="admin-tabs"><button data-filter="pending" type="button">Pending</button><button data-filter="published" type="button">Published</button><button data-filter="rejected" type="button">Rejected</button><button data-filter="all" type="button">All</button></div>
<div class="admin-tools"><input id="search" type="search" placeholder="Search product, builder, category…" aria-label="Search submissions"><button class="btn ghost" id="refresh" type="button">Refresh</button></div>
<div class="sub-list" id="list"><div class="empty"><h2>Loading…</h2></div></div>
</div></div><script src="/admin.js?v=20261217a" defer></script>"""
page("admin","Admin | How I Made 1K Online","Private owner-only admin panel for reviewing case study submissions.",admin_body,noindex=True)
open(os.path.join(ROOT,"admin.js"),"w").write(ADMIN_JS)

open(os.path.join(ROOT,"style.css"),"w").write(CSS);open(os.path.join(ROOT,"app.js"),"w").write(JS)
import shutil as _sh
_fi=os.path.expanduser("~/workspace/howimade1k/featured-images")
if os.path.isdir(_fi):
    os.makedirs(os.path.join(ROOT,"featured"),exist_ok=True)
    for _f in os.listdir(_fi):
        if _f.endswith(".webp"): _sh.copy(os.path.join(_fi,_f),os.path.join(ROOT,"featured",_f))
_vendor=os.path.expanduser("~/workspace/howimade1k/supabase-js.umd.js")
if os.path.exists(_vendor):
    _data=open(_vendor,"rb").read(); _n=3; _sz=(len(_data)+_n-1)//_n
    for _i in range(_n): open(os.path.join(ROOT,f"supabase-part{_i+1}.js"),"wb").write(_data[_i*_sz:(_i+1)*_sz])
    _old=os.path.join(ROOT,"supabase.js")
    if os.path.exists(_old): os.remove(_old)
FAVICON_SVG='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#12b76a"/><stop offset="1" stop-color="#027a48"/></linearGradient></defs><rect x="2" y="2" width="60" height="60" rx="17" fill="url(#g)"/><path d="M20 13h24v31l-4-3-4 3-4-3-4 3-4-3-4 3z" fill="#fff"/><path d="M25 21h14M25 27h9" stroke="#d0d5dd" stroke-width="3" stroke-linecap="round"/><path d="M25 39l5-6 4 4 6-8" fill="none" stroke="#027a48" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M35 29h6v6" fill="none" stroke="#027a48" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="47" cy="47" r="11" fill="#101828" stroke="#fbfaf7" stroke-width="3"/><text x="47" y="51.5" text-anchor="middle" font-family="Arial,sans-serif" font-size="10.5" font-weight="900" fill="#32d583">1K</text></svg>'
open(os.path.join(ROOT,"favicon.svg"),"w").write(FAVICON_SVG)
open(os.path.join(ROOT,"logo.svg"),"w").write(FAVICON_SVG)
try:
    from PIL import Image,ImageDraw,ImageFont
    def draw_icon(size):
        S=size*4; im=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(im); u=S/64
        for y in range(S):
            t=y/S; d.line([(0,y),(S,y)],fill=(int(18+(2-18)*t),int(183+(122-183)*t),int(106+(72-106)*t),255))
        mask=Image.new("L",(S,S),0); ImageDraw.Draw(mask).rounded_rectangle([2*u,2*u,62*u,62*u],radius=17*u,fill=255)
        out=Image.new("RGBA",(S,S),(0,0,0,0)); out.paste(im,(0,0),mask); d=ImageDraw.Draw(out)
        d.polygon([(20*u,13*u),(44*u,13*u),(44*u,44*u),(40*u,41*u),(36*u,44*u),(32*u,41*u),(28*u,44*u),(24*u,41*u),(20*u,44*u)],fill=(255,255,255,255))
        d.line([(25*u,21*u),(39*u,21*u)],fill=(208,213,221,255),width=int(3*u)); d.line([(25*u,27*u),(34*u,27*u)],fill=(208,213,221,255),width=int(3*u))
        d.line([(25*u,39*u),(30*u,33*u),(34*u,37*u),(40*u,29*u)],fill=(2,122,72,255),width=int(4*u),joint="curve")
        d.line([(35*u,29*u),(41*u,29*u),(41*u,35*u)],fill=(2,122,72,255),width=int(4*u))
        d.ellipse([36*u,36*u,58*u,58*u],fill=(16,24,40,255),outline=(251,250,247,255),width=int(3*u))
        try: f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",int(10.5*u))
        except: f=ImageFont.load_default()
        d.text((47*u,47*u),"1K",fill=(50,213,131,255),font=f,anchor="mm")
        return out.resize((size,size),Image.LANCZOS)
    for name,size in [("apple-touch-icon.png",180),("icon-192.png",192),("icon-512.png",512)]:
        draw_icon(size).quantize(colors=128,method=Image.FASTOCTREE).save(os.path.join(ROOT,name),optimize=True)
    draw_icon(64).save(os.path.join(ROOT,"favicon.ico"),sizes=[(16,16),(32,32),(48,48),(64,64)])
except Exception as e: print("icon",e)
today=datetime.date.today().isoformat()
AI_BOTS=["Googlebot","Bingbot","DuckDuckBot","Applebot","OAI-SearchBot","ChatGPT-User","GPTBot","Claude-SearchBot","Claude-User","ClaudeBot","PerplexityBot","Perplexity-User","Google-Extended","Applebot-Extended","meta-externalagent","CCBot","Amazonbot","Bytespider","cohere-ai","YouBot"]
robots="User-agent: *\nAllow: /\nDisallow: /admin/\n\n"+"\n".join(f"User-agent: {b}\nAllow: /\n" for b in AI_BOTS)+f"\nSitemap: {BASE}/sitemap.xml\n"
open(os.path.join(ROOT,"robots.txt"),"w").write(robots)
indexable=[u for u in urls if "/404" not in u and "/case-studies/demo-" not in u and "/case-studies/story" not in u]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in indexable)+"</urlset>"
open(os.path.join(ROOT,"sitemap.xml"),"w").write(sm)
PAGE_INFO=[("Home","/","What the site is, how publishing works, categories and labelled demo stories."),
("Case studies","/case-studies/","Searchable database of builder-written stories over $1K, filter by category and revenue."),
("Categories","/categories/","All 10 categories: micro SaaS, AI tools, digital products, apps, content sites, e-commerce, services, no-code, solo builders, side projects.")]
PAGE_INFO+=[(n+" case studies",f"/categories/{s}/",d+". Only builders who crossed $1,000 online, short screen video checked.") for s,n,d in CATS]
PAGE_INFO+=[("Submit a case study","/submit/","6-step wizard. Only proof: a short screen-record video showing over $1K. Screenshots not accepted, no technical ownership checks."),
("Eligibility guidelines","/guidelines/","Who can publish: over $1,000 online, builder-written, short screen video checked privately."),
("Case study template","/template/","Exact structure every story follows: receipt, idea, first customer, tools, channels, numbers, advice."),
("FAQ","/faq/","Who can publish, proof rule, cost (free), and the dofollow backlink."),
("About","/about/","Why the site exists and the no-fake-revenue rule."),
("Privacy","/privacy/","Screen videos checked privately, never published; personal data never sold."),
("Terms","/terms/","Submission terms and truthfulness confirmation.")]
llms="# How I Made 1K Online\n\n> Builder-written case studies from products that made over $1,000 online. Free to read, free to submit. The only proof is a short screen-record video of the result, checked privately before publishing; screenshots are not accepted and there are no technical ownership checks. Every published builder gets visibility and a dofollow backlink.\n\n## Key facts\n- Minimum to publish: over $1,000 earned online (total, monthly or recurring).\n- Titles follow: How I made $4K / $10K with [Product].\n- 6 stories labelled DEMO are examples only, not real builders or revenue; they are noindex and excluded from the sitemap.\n- Real stories are never invented. Featured profiles (labelled FEATURED) are real products over $1K; revenue is verified on TrustMRR for TrustMRR-sourced profiles, or founder-reported on Indie Hackers / Starter Story for those profiles, with source links. Featured does not mean founder-submitted to How I Made 1K Online.\n- Featured products: "+(", ".join(c["product"]+" ("+c["revenue_display"]+", source: "+c["source_name"]+")" for c in CURATED) or "none yet")+"\n\n## Pages\n"+"\n".join(f"- [{t}]({BASE}{u}): {d}" for t,u,d in PAGE_INFO)+"\n\n## Optional\n- [llms-full.txt]("+BASE+"/llms-full.txt): Full text of key pages in one file.\n- [Sitemap]("+BASE+"/sitemap.xml): All indexable URLs.\n"
open(os.path.join(ROOT,"llms.txt"),"w").write(llms)
# llms-full: full visible text of indexable pages
import re as _re, html as _html
def _text(path):
    fp=os.path.join(ROOT,path.strip("/"),"index.html") if path!="/" else os.path.join(ROOT,"index.html")
    h=open(fp).read(); h=_re.sub(r"<script.*?</script>|<style.*?</style>|<header.*?</header>|<footer.*?</footer>"," ",h,flags=_re.S)
    h=_re.sub(r"<[^>]+>"," ",h); return _re.sub(r"\s+"," ",_html.unescape(h)).strip()
full=llms+"\n## Full page text\n"+"\n".join(f"\n### {t} ({BASE}{u})\n{_text(u)}\n" for t,u,d in PAGE_INFO)
open(os.path.join(ROOT,"llms-full.txt"),"w").write(full)
feed='<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>How I Made 1K Online</title><link>'+BASE+'/</link><description>Builder-written case studies from products that made over $1,000 online, plus featured products with revenue verified on TrustMRR or founder-reported on Indie Hackers / Starter Story.</description><language>en</language>'+"".join(f"<item><title>{esc(story_title(c))} (featured)</title><link>{BASE}/curated/{c['slug']}/</link><guid>{BASE}/curated/{c['slug']}/</guid><description>{esc(c['tagline'])} {esc(featured_label(c))}. Source: {esc(c['source_name'])}.</description></item>" for c in CURATED)+'</channel></rss>'
open(os.path.join(ROOT,"feed.xml"),"w").write(feed)
open(os.path.join(ROOT,"manifest.webmanifest"),"w").write(json.dumps({"name":"How I Made 1K Online","short_name":"howimade1k","start_url":"/","display":"standalone","background_color":"#fbfaf7","theme_color":"#027a48","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}]}))
open(os.path.join(ROOT,"humans.txt"),"w").write("How I Made 1K Online\nBuilder-written case studies over $1,000 online.\nSite: "+BASE+"\n")
# OG image 1200x630
try:
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new("RGB",(1200,630),(251,250,247)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,1200,630],fill=(11,46,31)); d.rectangle([0,560,1200,630],fill=(2,122,72))
    def F(sz,bold=True):
        try: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",sz)
        except: return ImageFont.load_default()
    d.rounded_rectangle([70,70,190,190],radius=32,fill=(18,183,106))
    d.polygon([(105,95),(155,95),(155,155),(142,146),(130,155),(118,146),(105,155)],fill=(255,255,255))
    d.line([(112,138),(124,124),(133,132),(148,112)],fill=(2,122,72),width=7)
    d.text((70,230),"How I Made $1K Online",fill=(255,255,255),font=F(72))
    d.text((70,330),"Real builder case studies over $1,000",fill=(211,248,223),font=F(40,False))
    d.text((70,395),"Short screen video checked · Free to read · Backlink per builder",fill=(152,162,179),font=F(30,False))
    d.text((70,578),"howimade1k.online",fill=(255,255,255),font=F(34))
    im.save(os.path.join(ROOT,"og.png"),optimize=True)
except Exception as e: print("og",e)
# vercel.json: trailing slash canonical, headers, llms content type
vj={"trailingSlash":True,"headers":[
 {"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"},{"key":"X-Frame-Options","value":"SAMEORIGIN"},{"key":"Permissions-Policy","value":"camera=(), microphone=(), geolocation=()"}]},
 {"source":"/llms.txt","headers":[{"key":"Content-Type","value":"text/plain; charset=utf-8"}]},
 {"source":"/llms-full.txt","headers":[{"key":"Content-Type","value":"text/plain; charset=utf-8"}]},
 {"source":"/admin/(.*)","headers":[{"key":"X-Robots-Tag","value":"noindex, nofollow"},{"key":"Cache-Control","value":"no-store"}]},
 {"source":"/(style.css|app.js|admin.js|config.js)","headers":[{"key":"Cache-Control","value":"public, max-age=3600, stale-while-revalidate=86400"}]},
 {"source":"/supabase-part(1|2|3).js","headers":[{"key":"Cache-Control","value":"public, max-age=604800"}]},
 {"source":"/(og.png|logo.svg|favicon.svg|favicon.ico|icon-192.png|icon-512.png|apple-touch-icon.png)","headers":[{"key":"Cache-Control","value":"public, max-age=604800, immutable"}]}]}
open(os.path.join(ROOT,"vercel.json"),"w").write(json.dumps(vj,indent=1))
key=hashlib.md5(b"howimade1k.online").hexdigest()
open(os.path.join(ROOT,key+".txt"),"w").write(key)
open(os.path.expanduser("~/workspace/howimade1k/README.md"),"w").write("# howimade1k.online\n\nBuilder-written case studies, only products over $1K online, short screen video of the result checked privately, free to read, backlink per story. Starter Story-inspired structure, original design/content. Submit via 6-step wizard (upload short screen video or paste a video link) generating a packet. 6 DEMO stories labelled as examples.\n")
print(len(urls),"urls",key)
