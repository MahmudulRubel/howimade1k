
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
 boot().catch(e=>msg('Admin failed to load: '+(e.message||e),'err'));
 // Real published stories from Supabase public view (safe columns only)
 const realBox=document.getElementById('realstories');
 if(realBox){
  const catFilter=realBox.dataset.category||'';
  const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const bucket=v=>v>=10000?'10k-plus':v>=5000?'5k-10k':'1k-5k';
  const catSlug={'Micro SaaS':'micro-saas','AI Tools':'ai-tools','Digital Products':'digital-products','Apps & Extensions':'apps','Content Sites':'content-sites','E-commerce':'ecommerce','Productized Services':'services','No-Code':'no-code','Solo Builders':'solo-builders','Side Projects':'side-projects'};
  fetch((window.HOWIMADE1K||{}).supabaseUrl+'/rest/v1/published_case_studies?select=title,slug,product,category,revenue_usd,revenue_type,time_to_1k,cost_to_start&order=published_at.desc',
   {headers:{apikey:(window.HOWIMADE1K||{}).supabaseAnonKey,Authorization:'Bearer '+(window.HOWIMADE1K||{}).supabaseAnonKey}})
  .then(r=>r.ok?r.json():[]).then(rows=>{
   rows=(rows||[]).filter(r=>!catFilter||r.category===catFilter);
   const empty=document.getElementById('realempty');
   if(!rows.length){realBox.innerHTML='';return}
   if(empty)empty.style.display='none';
   realBox.innerHTML=rows.map(r=>`<a class="card story-card" data-card data-cat="${esc(catSlug[r.category]||'')}" data-rev="${bucket(r.revenue_usd)}" href="/case-studies/story/?slug=${encodeURIComponent(r.slug)}"><span class="tag">✓ Screen video checked</span> <span class="tag">${esc(r.category)}</span><p class="story-rev">$${Number(r.revenue_usd).toLocaleString()}</p><h3>${esc(r.title)}</h3><p class="story-meta">${esc(r.revenue_type||'')} · ${esc(r.time_to_1k||'')} to first $1K · Cost to start ${esc(r.cost_to_start||'')}</p><p><strong>Read case study →</strong></p></a>`).join('');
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
   <h1>${esc(r.title)}</h1>
   <div class="story-receipt"><div class="stat"><strong>$${Number(r.revenue_usd).toLocaleString()}</strong><span>${esc(r.revenue_type||'revenue')}</span></div><div class="stat"><strong>${esc(r.time_to_1k||'—')}</strong><span>time to first $1K</span></div><div class="stat"><strong>${esc(r.cost_to_start||'—')}</strong><span>cost to start</span></div><div class="stat"><strong>${esc(r.product)}</strong><span>product</span></div></div>
   ${sec('The idea',r.idea)}${sec('First customer',r.first_customer)}
   <h2 style="margin-top:36px">Channels that worked</h2><p>${esc((r.channels||[]).join(', '))}</p>
   <h2 style="margin-top:36px">Tools / stack</h2><p>${esc((r.tools||[]).join(', '))}</p>
   ${sec('What worked',r.what_worked)}${sec('What failed',r.what_failed)}${sec('Numbers breakdown',r.numbers)}${sec('Lessons + advice',r.advice)}
   <p style="margin-top:36px"><a class="btn" href="${esc(r.product_url)}" rel="noopener">Visit ${esc(r.product)} →</a> <a class="btn ghost" href="/submit/">Publish your case study</a></p>`;
  }).catch(()=>{storyBox.innerHTML='<h1>Could not load this story.</h1><p><a class="btn" href="/case-studies/">Browse case studies</a></p>'});
 }
 // Claim prefill from curated profile
 const claim=new URLSearchParams(location.search).get('claim');
 if(claim){const pr=document.getElementById('product');if(pr&&!pr.value)pr.value=claim;
  const u=new URLSearchParams(location.search).get('url');const ue=document.getElementById('url');if(u&&ue&&!ue.value)ue.value=u;
  const st=document.getElementById('authstatus');if(st)st.textContent='Claiming '+claim+': sign in with Google, complete the wizard, and upload your short screen video. We will replace the featured profile with your builder-written case study.';}

});
