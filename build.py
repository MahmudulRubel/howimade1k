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
.hint{color:var(--muted);font-size:13px;margin:4px 0 0}.count{float:right;color:var(--muted);font-size:12px;font-weight:600}.proofbox{background:var(--amberbg);border:1px solid #fedf89;border-radius:16px;padding:18px;margin-top:18px}.checkgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}.checkgrid label{margin:0;font-weight:600;background:#fff;border:1px solid var(--line);border-radius:10px;padding:9px 11px}.checkgrid input{width:auto;margin-right:7px}.gridform{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}@media(max-width:620px){.checkgrid,.gridform{grid-template-columns:1fr}}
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
 // wizard — proof-first, autosaved
 let cur=0;const steps=[...document.querySelectorAll('.wstep')],bars=[...document.querySelectorAll('.wizbar span')];
 function val(id){return (document.getElementById(id)?.value||'').trim()}
 function channels(){return [...document.querySelectorAll('input[name=channel]:checked')].map(x=>x.value)}
 function amt(){return parseFloat((val('revenue')||'').replace(/[^0-9.]/g,''))||0}
 function fmt(a){return a>=1000?'$'+(Math.round(a/100)/10).toString().replace(/\.0$/,'')+'K':'$'+a}
 function title(){return `How I made ${fmt(amt())} with ${val('product')||'your product'}`}
 function show(i){cur=Math.max(0,Math.min(i,steps.length-1));steps.forEach((s,j)=>s.classList.toggle('active',j===cur));bars.forEach((b,j)=>b.classList.toggle('on',j<=cur));const t=document.getElementById('wtitle');if(t)t.textContent='Step '+(cur+1)+' of '+steps.length+' — '+steps[cur].dataset.title;build();window.scrollTo({top:0,behavior:'smooth'})}
 function fail(el,msg){el.setCustomValidity(msg);el.reportValidity();el.focus();el.addEventListener('input',()=>el.setCustomValidity(''),{once:true});return false}
 function validStep(){for(const r of steps[cur].querySelectorAll('[required]')){if(r.type==='checkbox'){if(!r.checked)return fail(r,'Please confirm this to continue.')}else if(!r.value.trim()||(r.minLength>0&&r.value.trim().length<r.minLength)){return fail(r,r.minLength>0?`Please write at least ${r.minLength} characters — specific beats generic.`:'Please fill this in.')}else if(!r.checkValidity()){r.reportValidity();r.focus();return false}}
  if(cur===0&&amt()<=1000)return fail(document.getElementById('revenue'),'Revenue must be over $1,000 online to publish here. Come back when you cross it.');
  if(cur===2&&channels().length===0){alert('Pick at least one channel that actually brought customers.');return false}
  return true}
 document.querySelectorAll('[data-next]').forEach(b=>b.onclick=()=>{if(validStep())show(cur+1)});
 document.querySelectorAll('[data-back]').forEach(b=>b.onclick=()=>show(cur-1));
 const ownHelp={'Domain email':'We email a code to an address @yourproductdomain. Fastest proof.','DNS TXT record':'Add the TXT record we send you (howimade1k-verify=CODE). Proves domain control.','Meta tag':'Paste our verification meta tag in your homepage <head>. Proves site control.','Payment dashboard':'Screenshot/share link showing product name + payouts (Stripe, Gumroad, Paddle, Lemon Squeezy). Hide customer/bank details.','Analytics / store admin':'Screenshot of analytics or store admin showing the product domain/name. Supports, not replaces, revenue proof.'};
 function own(){const h=document.getElementById('ownhelp');if(h)h.textContent=ownHelp[val('ownmethod')]||''}
 function build(){own();const o=document.getElementById('packet');if(!o)return;const tt=document.getElementById('storytitle');if(tt)tt.textContent=title();
  document.querySelectorAll('[data-count]').forEach(c=>{const el=document.getElementById(c.dataset.count);if(el)c.textContent=el.value.trim().length+' / '+el.minLength+' min'});
  o.value=`# ${title()}\n\n## Receipt\nBuilder: ${val('builder')} (${val('role')})\nProduct: ${val('product')} — ${val('url')}\nOne-liner: ${val('tagline')}\nCategory: ${val('category')} | Business model: ${val('model')}\nRevenue: ${val('revenue')} (${val('revtype')}, ${val('revperiod')}) via ${val('provider')}\nRevenue proof (private): ${val('proof')}\nOwnership proof: ${val('ownmethod')} — ${val('ownproof')}\nLaunched: ${val('launch')} | Time to first sale: ${val('firstsale')} | Time to first $1K: ${val('timeline')}\nCost to start: ${val('cost')} | Monthly costs now: ${val('monthlycost')}\nPricing: ${val('pricing')} | Paying customers: ${val('customers')} | Team: ${val('team')}\nTools/stack: ${val('tools')}\nChannels (ranked by customers): ${channels().join(', ')}\nFirst 10 customers: ${val('first10')}\n\n## The idea\n${val('idea')}\n\n## Building it\n${val('buildstory')}\n\n## Launch + first customer\n${val('first')}\n\n## What worked (exact tactics + numbers)\n${val('worked')}\n\n## What failed / mistakes\n${val('failed')}\n\n## Numbers breakdown\n${val('numbers')}\n\n## Lessons + advice\n${val('advice')}\n\n## Links\nProduct/backlink: ${val('url')}\nBuilder social: ${val('social')}\nContact (private): ${val('email')}\n`}
 // autosave draft locally
 const form=document.getElementById('wizard');
 if(form){try{const saved=JSON.parse(localStorage.getItem('howimade1k-draft')||'{}');Object.entries(saved).forEach(([k,v])=>{const el=document.getElementById(k);if(el&&el.type!=='checkbox')el.value=v});(saved._channels||[]).forEach(c=>{const el=document.querySelector(`input[name=channel][value="${c}"]`);if(el)el.checked=true})}catch(e){}
 form.addEventListener('input',()=>{const d={_channels:channels()};form.querySelectorAll('input[id],textarea[id],select[id]').forEach(el=>{if(el.type!=='checkbox')d[el.id]=el.value});try{localStorage.setItem('howimade1k-draft',JSON.stringify(d))}catch(e){}build()})}
 const dl=document.getElementById('download');if(dl)dl.onclick=()=>{build();const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([document.getElementById('packet').value],{type:'text/markdown'}));a.download='howimade1k-submission.md';a.click()};
 const cp=document.getElementById('copy');if(cp)cp.onclick=async()=>{build();await navigator.clipboard.writeText(document.getElementById('packet').value);cp.textContent='Copied ✓'};
 if(steps.length)show(0);
 const sb=document.getElementById('submitdb');if(sb)sb.onclick=async()=>{for(let i=0;i<steps.length;i++){cur=i;if(!validStep()){show(i);return}}build();const c=window.HOWIMADE1K||{};if(!c.supabaseUrl){alert('Database connecting soon. Download/copy your packet to submit today — attach revenue + ownership proof screenshots.');return}sb.textContent='Submitting…';try{const {createClient}=await import('https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm');const db=createClient(c.supabaseUrl,c.supabaseAnonKey);const {data:{user}}=await db.auth.getUser();if(!user){await db.auth.signInWithOAuth({provider:'google',options:{redirectTo:location.href}});return}
  const extra={builder:val('builder'),role:val('role'),tagline:val('tagline'),model:val('model'),revperiod:val('revperiod'),provider:val('provider'),ownmethod:val('ownmethod'),ownproof:val('ownproof'),launch:val('launch'),firstsale:val('firstsale'),monthlycost:val('monthlycost'),pricing:val('pricing'),customers:val('customers'),team:val('team'),first10:val('first10'),buildstory:val('buildstory'),social:val('social'),email:val('email')};
  let row={author_id:user.id,title:title(),slug:title().toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,''),product:val('product'),product_url:val('url'),category:val('category'),revenue_usd:amt(),revenue_type:val('revtype'),proof_url:val('proof'),cost_to_start:val('cost'),time_to_1k:val('timeline'),tools:val('tools').split(',').map(x=>x.trim()).filter(Boolean),channels:channels(),idea:val('idea'),first_customer:val('first'),what_worked:val('worked'),what_failed:val('failed'),numbers:val('numbers'),advice:val('advice'),status:'pending',submission_data:extra};
  let {error}=await db.from('case_studies').insert(row);
  if(error&&/submission_data|column/i.test(error.message)){delete row.submission_data;row.numbers+='\n\n'+JSON.stringify(extra);({error}=await db.from('case_studies').insert(row))}
  sb.textContent=error?'Error: '+error.message:'Submitted for proof check ✓';if(!error)try{localStorage.removeItem('howimade1k-draft')}catch(e){}}catch(e){sb.textContent='Error — download packet instead'}};

});
"""

LOGO_MARK = """<svg class="logo-mark" viewBox="0 0 64 64" role="img" aria-label="How I Made 1K logo"><defs><linearGradient id="lgm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#12b76a"/><stop offset="1" stop-color="#027a48"/></linearGradient></defs><rect x="2" y="2" width="60" height="60" rx="17" fill="url(#lgm)"/><rect x="2" y="2" width="60" height="60" rx="17" fill="none" stroke="rgba(255,255,255,.35)"/><path d="M20 13h24v31l-4-3-4 3-4-3-4 3-4-3-4 3z" fill="#fff"/><path d="M25 21h14M25 27h9" stroke="#d0d5dd" stroke-width="3" stroke-linecap="round"/><path d="M25 39l5-6 4 4 6-8" fill="none" stroke="#027a48" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M35 29h6v6" fill="none" stroke="#027a48" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="47" cy="47" r="11" fill="#101828" stroke="#fbfaf7" stroke-width="3"/><text x="47" y="51.5" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-size="10.5" font-weight="900" fill="#32d583">1K</text></svg>"""
LOGO = f'<a class="logo" href="/" aria-label="How I Made 1K Online home"><img class="logo-mark" src="/logo.svg" alt="" width="44" height="44"><span class="logo-word"><span class="logo-name">howimade<span class="k">1k</span><span class="tld">.online</span></span><span class="logo-sub">Proof-checked case studies</span></span></a>'
SEARCH_SVG = '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg>'

def page(path,title,desc,body,schema=None):
    url=BASE+("/"+path if path else "/")
    sch=schema or {"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":url}
    html=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,900&family=Inter:wght@400;600;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css"><script type="application/ld+json">{json.dumps(sch)}</script></head><body>
<div class="topbar"><div class="wrap"><span><span class="dot">●</span> Only products over $1,000 online</span><span aria-hidden="true">·</span><span>Proof checked before publishing</span></div></div>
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
<footer><div class="wrap cols"><div>{LOGO}<p>Real products. Real first $1K. Written by the builder, proof checked before publishing.</p></div>
<div><strong>Read</strong><a href="/case-studies/">Case studies</a><a href="/categories/">Categories</a><a href="/template/">Case study template</a></div>
<div><strong>Builders</strong><a href="/submit/">Submit a case study</a><a href="/guidelines/">Eligibility &amp; proof</a><a href="/faq/">FAQ</a></div>
<div><strong>Site</strong><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/llms.txt">llms.txt</a></div></div></footer>
<script src="/config.js"></script><script src="/app.js" defer></script></body></html>"""
    p=os.path.join(ROOT,path,"index.html") if path else os.path.join(ROOT,"index.html")
    os.makedirs(os.path.dirname(p),exist_ok=True);open(p,"w").write(html);return url

urls=[]
# HOME
catcards="".join(f'<a class="card" data-card data-cat="{s}" href="/categories/{s}/"><span class="tag">{n}</span><h3 style="margin-top:12px">{n} case studies</h3><p>{d}. Every story crossed $1K online first.</p></a>' for s,n,d in CATS)
body=f"""
<div class="wrap hero"><span class="kicker">Only products that made over $1,000 online</span>
<h1>How real builders made their first $1K online.</h1>
<p class="lead">No guru theory. No rented Lamborghinis. Builders write their own case study, show proof they crossed $1K, and get visibility plus a backlink. You read exactly what worked.</p>
<p style="margin-top:26px"><a class="btn" href="/submit/">Publish your case study</a> <a class="btn ghost" href="/case-studies/">Browse case studies</a></p>
<div class="stats"><div class="stat"><strong>$1,000+</strong><span>minimum revenue to publish</span></div><div class="stat"><strong>100%</strong><span>builder-written stories</span></div><div class="stat"><strong>Free</strong><span>to read, free to submit</span></div><div class="stat"><strong>1</strong><span>dofollow backlink per story</span></div></div></div>
<section><div class="wrap grid2"><div><h2>The receipt is the entry ticket.</h2><p class="lead">Most case study sites interview winners and hide the playbook behind a paywall. We flip it: the builder writes, proof is checked, the full story stays free, and the builder earns the backlink.</p>
<p><a href="/guidelines/">See the proof rules</a> · <a href="/template/">See the template</a></p></div>
<div class="receipt"><div><span>PRODUCT</span><strong>Your product here</strong></div><div><span>REVENUE</span><strong>Over $1,000 online</strong></div><div><span>PROOF</span><strong>Checked before publish</strong></div><div><span>YOU GET</span><strong>Visibility + backlink</strong></div><div><span>READERS GET</span><strong>The full playbook, free</strong></div><p><span class="stamp">OVER $1K ✓</span></p></div></div></section>
<section><div class="wrap"><h2>Pick a category. Steal the playbook.</h2><p class="lead">Filter by what you want to build. Each category collects only products that already crossed $1K.</p>
<div class="filters"><input id="q" type="search" placeholder="Search categories, tools, channels…" aria-label="Search"><select id="fcat"><option value="">All categories</option>{''.join(f'<option value="{s}">{n}</option>' for s,n,d in CATS)}</select><select id="frev"><option value="">Any revenue</option><option value="1k-5k">$1K–$5K</option><option value="5k-10k">$5K–$10K</option><option value="10k-plus">$10K+</option></select></div>
<div class="grid">{catcards}</div><div class="empty" id="nores" style="display:none"><h3>No match yet</h3><p>Try another search, or be the first in this category.</p></div></div></section>
<section><div class="wrap"><h2>How publishing works</h2><div class="steps">
<div class="step"><b>1</b><h3>Cross $1K</h3><p>Your product made over $1,000 online. Total or monthly, both count.</p></div>
<div class="step"><b>2</b><h3>Write it</h3><p>Use the 6-step wizard. Proof, timeline, exact channels, numbers, mistakes, lessons.</p></div>
<div class="step"><b>3</b><h3>Show proof</h3><p>Payment dashboard, store report or verified revenue page. Private details stay private.</p></div>
<div class="step"><b>4</b><h3>Get published</h3><p>Your story goes live free to read, with a backlink to your product.</p></div></div></div></section>
<section><div class="wrap"><div class="empty"><span class="tag">Founding stories</span><h2 style="margin-top:14px">The first case studies are being collected now.</h2><p class="lead" style="margin:0 auto 22px">We will not invent stories or revenue. When a builder crosses $1K and shows proof, their story appears here. Yours could be first.</p><a class="btn" href="/submit/">Be the first case study</a></div></div></section>
"""
urls.append(page("","How I Made $1K Online — Real Builder Case Studies Over $1,000","Builder-written case studies from products that made over $1,000 online. Proof checked, free to read, backlink for every builder.",body,{"@context":"https://schema.org","@type":"WebSite","name":"How I Made 1K Online","url":BASE+"/","description":"Builder-written case studies from products that made over $1,000 online.","potentialAction":{"@type":"SearchAction","target":BASE+"/case-studies/?q={query}","query-input":"required name=query"}}))
# CASE STUDIES
body=f"""<div class="wrap hero"><span class="kicker">Case study database</span><h1>Every story here crossed $1K.</h1><p class="lead">Search and filter by category and revenue. No story is published without proof, so this list starts empty and grows only with real builders.</p>
<div class="filters"><input id="q" type="search" placeholder="Search product, tool, channel…"><select id="fcat"><option value="">All categories</option>{''.join(f'<option value="{s}">{n}</option>' for s,n,d in CATS)}</select><select id="frev"><option value="">Any revenue</option><option value="1k-5k">$1K–$5K</option><option value="5k-10k">$5K–$10K</option><option value="10k-plus">$10K+</option></select></div>
<div class="empty"><h2>No published case studies yet.</h2><p class="lead" style="margin:0 auto 22px">That is on purpose. We would rather launch empty than fake revenue. If your product made over $1K online, publish the first story and take the founding spot.</p><a class="btn" href="/submit/">Submit the first case study</a></div></div>"""
urls.append(page("case-studies","Case Studies Over $1K | How I Made 1K Online","Browse builder-written case studies from products that made over $1,000 online, filtered by category and revenue.",body))
# CATEGORIES index + each
urls.append(page("categories","Categories | How I Made 1K Online","Browse $1K+ case studies by category: micro SaaS, AI tools, digital products, apps, content sites and more.",f'<div class="wrap hero"><h1>Categories</h1><p class="lead">Pick what you want to build. Read only from builders who already got paid.</p><div class="grid" style="margin-top:30px">{catcards}</div></div>'))
for s,n,d in CATS:
    body=f"""<div class="wrap hero"><span class="kicker">{n}</span><h1>{n} that made over $1K online</h1><p class="lead">{d}. Case studies in this category are written by the builder and proof-checked before publishing: revenue, cost to start, time to first $1K, tools and channels.</p>
    <div class="empty" style="margin-top:30px"><h2>First {n} story wanted.</h2><p>Built a {n.lower()} product that crossed $1,000 online? Publish your case study, get visibility and a backlink.</p><a class="btn" href="/submit/">Submit your case study</a></div>
    <section><h2>What every {n} case study must show</h2><div class="grid"><div class="card"><h3>Revenue proof</h3><p>Over $1,000 earned online, with a payment or store record checked privately.</p></div><div class="card"><h3>Cost and timeline</h3><p>What it cost to start and how long the first $1K actually took.</p></div><div class="card"><h3>Tools and channels</h3><p>The exact stack and where the first customers came from.</p></div></div></section></div>"""
    urls.append(page(f"categories/{s}",f"{n} Case Studies Over $1K | How I Made 1K Online",f"Builder-written {n} case studies from products that made over $1,000 online. Proof checked, free to read.",body))
# SUBMIT WIZARD — 6 steps, proof-first (Starter Story revenue mandate + Indie Hackers verified revenue, adapted)
opts="".join(f'<option value="{n}">{n}</option>' for s,n,d in CATS)
chans=["SEO / Google","X / Twitter","Reddit","Product Hunt","Indie Hackers","YouTube","TikTok / Reels","Newsletter / email","Communities / Discord","App store search","Paid ads","Affiliates / partners","Directories / launch sites","Word of mouth","Cold outreach"]
checkgrid="".join(f'<label><input type="checkbox" name="channel" value="{c}">{c}</label>' for c in chans)
body=f"""<div class="wrap hero"><span class="kicker">Builder submission wizard</span><h1>Publish your $1K case study.</h1><p class="lead">Six short steps, about 10 minutes. Specific numbers beat long essays. Your draft autosaves on this device. Nothing publishes until ownership + revenue proof are checked privately.</p>
<p><strong id="wtitle">Step 1 of 6</strong></p><div class="wizbar"><span></span><span></span><span></span><span></span><span></span><span></span></div>
<form id="wizard" onsubmit="return false" novalidate>
<div class="wstep" data-title="Eligibility + proof"><h2>1. Prove it is yours, prove it crossed $1K</h2>
<div class="gridform"><div><label>Product name *</label><input id="product" required maxlength="80" placeholder="e.g. BooklierAI"></div>
<div><label>Product URL (gets the backlink) *</label><input id="url" required type="url" placeholder="https://yourproduct.com"></div></div>
<label>One-liner: what it does, for whom *</label><input id="tagline" required maxlength="120" placeholder="e.g. Turns a book idea into a KDP-ready paperback for first-time authors">
<div class="gridform"><div><label>Category *</label><select id="category" required>{opts}</select></div>
<div><label>Business model *</label><select id="model" required><option>Subscription (SaaS)</option><option>One-time sales</option><option>Freemium</option><option>Ads / sponsorship</option><option>Affiliate</option><option>Marketplace / commission</option><option>Productized service</option><option>Other</option></select></div></div>
<div class="gridform"><div><label>Revenue made online (USD) *</label><input id="revenue" required inputmode="decimal" placeholder="e.g. 4240"><p class="hint">Must be over $1,000. This becomes your title: How I made $4K with [Product].</p></div>
<div><label>Revenue type + period *</label><select id="revtype" required><option>Total revenue</option><option>Monthly revenue</option><option>Monthly recurring revenue</option></select><input id="revperiod" required placeholder="Period, e.g. Jan–Jun 2026 / last 30 days" style="margin-top:8px"></div></div>
<div class="proofbox"><h3>Ownership proof — pick one *</h3>
<label>How will you prove this product is yours?</label><select id="ownmethod" required><option>Domain email</option><option>DNS TXT record</option><option>Meta tag</option><option>Payment dashboard</option><option>Analytics / store admin</option></select>
<p class="hint" id="ownhelp"></p>
<label>Your proof detail *</label><input id="ownproof" required placeholder="e.g. hello@yourproduct.com / dashboard share link / screenshot filename to attach">
<h3 style="margin-top:20px">Revenue proof (private, never published) *</h3>
<div class="gridform"><div><label>Payment provider</label><select id="provider"><option>Stripe</option><option>Gumroad</option><option>Paddle</option><option>Lemon Squeezy</option><option>PayPal</option><option>App Store / Google Play</option><option>Shopify / WooCommerce</option><option>Other</option></select></div>
<div><label>Proof link or screenshot filename *</label><input id="proof" required placeholder="Stripe/Gumroad/Paddle share link, or revenue.png to attach"></div></div>
<p class="hint">Screenshot must show product/account name, amount over $1K and date range. Hide customer names, emails and bank details. Analytics alone does not prove revenue.</p></div>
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
<label>Numbers breakdown *</label><textarea id="numbers" rows="4" required minlength="80" placeholder="Price x customers, conversion rate, churn/refunds, profit after costs."></textarea>
<label>Lessons + advice if starting today *</label><textarea id="advice" rows="4" required minlength="120" placeholder="The 3 things you would do first, in order."></textarea>
<div class="wnav"><button class="btn ghost" data-back type="button">Back</button><button class="btn" data-next type="button">Review</button></div></div>

<div class="wstep" data-title="Review + send"><h2 id="storytitle">How I made $1K with your product</h2><p><span class="tag">Auto title: How I made $4K / $10K with [Product]</span></p>
<label>Builder social link (X, Indie Hackers, LinkedIn)</label><input id="social" type="url" placeholder="https://x.com/you">
<label style="font-weight:600"><input type="checkbox" id="confirm" required style="width:auto;margin-right:8px"> I confirm this product is mine, revenue is over $1,000 online, and my proof is real. *</label>
<p class="lead">Submit for proof check, or download/copy the packet and attach your revenue + ownership screenshots. Proof stays private; the story publishes free with a backlink to your product.</p>
<textarea id="packet" rows="18" readonly></textarea>
<div class="wnav"><button class="btn ghost" data-back type="button">Back</button><span><button class="btn ghost" id="copy" type="button">Copy packet</button> <button class="btn ghost" id="download" type="button">Download packet</button> <button class="btn" id="submitdb" type="button">Submit case study</button></span></div></div>
</form></div>"""
urls.append(page("submit","Submit Your $1K Case Study | How I Made 1K Online","6-step proof-first wizard for builders over $1,000 online: ownership proof, revenue proof, exact channels, numbers, mistakes and lessons. Get visibility and a backlink.",body))
# GUIDELINES
body="""<div class="wrap hero prose"><span class="kicker">Guidelines</span><h1>Eligibility and proof rules.</h1>
<p class="lead">One rule keeps this site honest: only products that made over $1,000 online get published.</p>
<h2>Who can publish</h2><ul><li>Your product earned <strong>over $1,000 online</strong> — total, monthly, or recurring.</li><li>You are the builder or a co-founder who can tell the real story.</li><li>The money came from customers online, not salary, grants, or selling the business.</li></ul>
<h2>Proof we accept</h2><p><strong>Ownership (pick one):</strong> domain email code, DNS TXT record, homepage meta tag, payment dashboard showing the product, or analytics/store admin.</p><ul><li>Revenue: payment dashboard screenshot or share link (Stripe, Gumroad, Paddle, Lemon Squeezy, PayPal, app store) showing product name, amount over $1K and date range.</li><li>Store or marketplace sales report.</li><li>A public verified-revenue page.</li></ul><p>Analytics alone proves traffic, not revenue. Screenshots must hide customer names, emails and bank details.</p><p>Proof is checked privately and never published. Hide customer names, emails and bank details before sending.</p>
<h2>What gets rejected</h2><ul><li>Revenue claims with no proof.</li><li>Copied or AI-invented stories.</li><li>Products that have not crossed $1K yet. Come back when you do — we will celebrate with you.</li></ul>
<h2>What you get</h2><p>A published case study, free for anyone to read, with a dofollow backlink to your product and visibility to builders looking for their next idea.</p>
<p><a class="btn" href="/submit/">Start the wizard</a></p></div>"""
urls.append(page("guidelines","Eligibility & Proof Over $1K | How I Made 1K Online","Only products that made over $1,000 online can publish. Proof rules, what counts, and what gets rejected.",body))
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
faqs=[("Who can publish a case study?","Any builder whose product made over $1,000 online and can show proof. Total, monthly or recurring revenue all count."),("Is it free?","Yes. Reading is free and submitting is free. Builders get visibility and a backlink."),("How is revenue verified?","Proof such as a payment dashboard, store report or verified revenue page is checked privately before publishing. Proof itself is never published."),("What if I made under $1K?","Keep building. The $1K bar is what makes every story here trustworthy. Submit once you cross it."),("Do I write it myself?","Yes. Builder-written is the point. The wizard guides you section by section."),("What backlink do I get?","A dofollow link from your published case study to your product URL.")]
body='<div class="wrap hero prose faq"><h1>Frequently asked questions</h1>'+"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faqs)+'</div>'
urls.append(page("faq","FAQ | How I Made 1K Online","Who can publish, proof rules, cost, backlinks and how the $1K case study site works.",body,{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}))
for slug,title,text in [("about","About","How I Made 1K Online collects builder-written case studies from products that made over $1,000 online. Proof is checked, stories are free to read, and every builder gets visibility plus a backlink. We launch empty rather than invent stories."),("privacy","Privacy","We collect only what you send in a submission packet. Revenue proof is checked privately and never published. We do not sell personal data."),("terms","Terms","By submitting you confirm your revenue claim is true and you own the story. We may edit for clarity and reject unverified claims. Published stories remain free to read.")]:
    urls.append(page(slug,f"{title} | How I Made 1K Online",text,f'<div class="wrap hero prose"><h1>{title}</h1><p class="lead">{text}</p></div>'))
urls.append(page("404","Not found | How I Made 1K Online","Page not found.",'<div class="wrap hero"><h1>That page has not made $1K yet.</h1><p class="lead">It does not exist. Browse case studies or publish yours.</p><p><a class="btn" href="/case-studies/">Browse</a></p></div>'))
open(os.path.join(ROOT,"style.css"),"w").write(CSS);open(os.path.join(ROOT,"app.js"),"w").write(JS)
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
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls if "/404" not in u)+"</urlset>"
open(os.path.join(ROOT,"sitemap.xml"),"w").write(sm)
llms="# How I Made 1K Online\n\n> Builder-written case studies from products that made over $1,000 online. Proof checked before publishing, free to read, every builder gets visibility and a backlink.\n\n## Pages\n"+"\n".join(f"- {u}" for u in urls if "/404" not in u)+"\n\n## Rules\n- Only products over $1,000 online revenue publish.\n- No invented stories or revenue.\n"
open(os.path.join(ROOT,"llms.txt"),"w").write(llms);open(os.path.join(ROOT,"llms-full.txt"),"w").write(llms+"\n"+CSS[:0])
key=hashlib.md5(b"howimade1k.online").hexdigest()
open(os.path.join(ROOT,key+".txt"),"w").write(key)
open(os.path.expanduser("~/workspace/howimade1k/README.md"),"w").write("# howimade1k.online\n\nBuilder-written case studies, only products over $1K online, proof checked, free to read, backlink per story. Starter Story-inspired structure, original design/content. Submit via 6-step proof-first wizard generating a packet.\n")
print(len(urls),"urls",key)
