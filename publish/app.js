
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
