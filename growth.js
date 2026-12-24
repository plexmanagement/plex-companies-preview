/* Plex growth layer: attribution, multi-step lead forms + scoring, gated guides,
   calculator hand-off, sticky bar / exit-intent / scroll offer, dataLayer events.
   Forms post to HubSpot through leads.js. A confirmation is shown only after a real 2xx. */
(function(){
'use strict';
var W=window,D=document;
W.dataLayer=W.dataLayer||[];
function $(s,c){return (c||D).querySelector(s)}
function $$(s,c){return Array.prototype.slice.call((c||D).querySelectorAll(s))}
function track(ev,p){var o={event:ev,page_path:location.pathname};if(p)for(var k in p)o[k]=p[k];W.dataLayer.push(o)}
var LS={get:function(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}},set:function(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
var SS={get:function(k){try{return sessionStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{sessionStorage.setItem(k,v)}catch(e){}}};
var CFG={};try{CFG=JSON.parse($('#g-config').textContent)}catch(e){}
var TIERS=CFG.tiers||{hot:60,warm:30},PHONE_PTS=CFG.phonePts||5;

/* ---------- Attribution: UTM, pURL (?ref= / ?code=), referrer, landing page, first + last touch ---------- */
var KEYS=['utm_source','utm_medium','utm_campaign','utm_content','utm_term','gclid','fbclid','msclkid','ref','code','purl','purl_id','lid','hsa_ref'];
(function(){
  var qs=new URLSearchParams(location.search),t={ts:new Date().toISOString(),landing_page:location.href.split('#')[0],referrer:D.referrer||''},has=false;
  KEYS.forEach(function(k){var v=qs.get(k);if(v){t[k]=v.slice(0,200);has=true}});
  var a=LS.get('plex_attr',{});
  var ext=!!D.referrer&&D.referrer.indexOf(location.host)<0;
  if(!a.first_touch)a.first_touch=t;
  if(has||ext||!a.last_touch)a.last_touch=t;
  var pc=t.ref||t.code||t.purl;if(pc)a.purl_code=pc;
  if(!SS.get('plex_sess')){a.sessions=(a.sessions||0)+1;SS.set('plex_sess','1')}
  a.pages=(a.pages||[]).concat([location.pathname]).slice(-25);
  LS.set('plex_attr',a);
})();
function attribution(){
  var a=LS.get('plex_attr',{}),ft=a.first_touch||{},lt=a.last_touch||{},o={first_touch:ft,last_touch:lt,purl_code:a.purl_code||'',sessions:a.sessions||1,pages:a.pages||[]};
  KEYS.forEach(function(k){o[k]=lt[k]||ft[k]||''});o.landing_page=ft.landing_page||'';o.referrer=ft.referrer||'';return o;
}
function fillHidden(form){
  var a=attribution();
  KEYS.concat(['landing_page','referrer']).forEach(function(k){var el=form.querySelector('input[type=hidden][name="'+k+'"]');if(el)el.value=a[k]||''});
  var p=form.querySelector('[name="purl"]');if(p&&!p.value)p.value=a.purl_code||'';
  var pg=form.querySelector('[name="page_url"]');if(pg)pg.value=location.href.split('#')[0];
  var f=form.querySelector('[name="first_touch"]');if(f)f.value=JSON.stringify(a.first_touch);
  var l=form.querySelector('[name="last_touch"]');if(l)l.value=JSON.stringify(a.last_touch);
}

/* ---------- Helpers ---------- */
function validField(i){
  if(i.type==='checkbox') return !i.required || i.checked;
  if(i.type==='radio')return !!(i.form||D).querySelector('[name="'+i.name+'"]:checked');
  var v=(i.value||'').trim()!=='';
  if(v&&i.type==='email')v=/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(i.value.trim());
  if(v&&i.type==='tel')v=i.value.replace(/\D/g,'').length>=10;
  if(!v&&!i.required&&i.type==='tel'&&i.value.trim()==='')v=true;
  return v;
}
function validate(scope){
  var ok=true,first=null;
  $$('input:not([type=hidden]),select,textarea',scope).forEach(function(i){
    if(i.name==='company_website')return;
    var need=i.required||(i.type==='tel'&&i.value.trim()!=='')||(i.type==='email'&&i.value.trim()!=='');
    if(i.type==='radio'){need=!!(i.form||D).querySelector('[name="'+i.name+'"][required]')}
    if(!need)return;
    var v=validField(i),f=i.closest('.field');if(f)f.classList.toggle('invalid',!v);
    if(!v){ok=false;if(!first)first=i}
  });
  if(first)first.focus();
  return ok;
}
function consentOk(form){
  var c=form.querySelector('input[name="consent"]');
  if(!c||!c.required||c.checked) return true;
  var f=c.closest('.field'); if(f) f.classList.add('invalid');
  c.focus();
  return false;
}
function score(form,base){
  var pts=base||0;
  $$('input[data-pts]:checked',form).forEach(function(i){pts+=+i.getAttribute('data-pts')});
  $$('select',form).forEach(function(s){var o=s.options[s.selectedIndex];if(o&&o.getAttribute('data-pts'))pts+=+o.getAttribute('data-pts')});
  var tel=form.querySelector('input[type=tel]');if(tel&&tel.value.replace(/\D/g,'').length>=10)pts+=PHONE_PTS;
  return {score:pts,tier:pts>=TIERS.hot?'hot':pts>=TIERS.warm?'warm':'nurture'};
}
function collect(form){var f={};new FormData(form).forEach(function(v,k){if(k==='company_website'||k==='first_touch'||k==='last_touch')return;f[k]=typeof v==='string'?v.trim():v});return f}
function refId(){return 'PLX-'+Date.now().toString(36).toUpperCase().slice(-6)}
function deliver(form, info){
  var box=form.querySelector('.form-error');
  if(box) box.hidden=true;
  if(!W.PlexLeads) return Promise.reject(new Error('missing'));
  return W.PlexLeads.submit(form, info).then(function(res){
    if(res && !res.ignored) SS.set('plex_converted','1');
    return res;
  }).catch(function(err){
    W.PlexLeads.showError(form);
    throw err;
  });
}

/* ---------- Calculator usage + snapshot ---------- */
var calcUsed=false,studio=$('.studio');
function snapshot(){
  if(!studio)return null;
  var s={tool:CFG.tool||'',inputs:{},toggles:{},outputs:{},taken_at:new Date().toISOString()};
  $$('input[type=range]',studio).forEach(function(i){var l=studio.querySelector('label[for="'+i.id+'"]'),o=l&&l.querySelector('output');s.inputs[i.id]={label:l?(l.firstChild&&l.firstChild.textContent||'').trim():i.id,value:i.value,display:o?o.textContent.trim():''}});
  $$('.seg',studio).forEach(function(g){var b=g.querySelector('[aria-pressed="true"]');if(b)s.toggles[g.id||'toggle']=b.textContent.trim()});
  $$('.kpi',studio).forEach(function(k){var lab=k.querySelector('.k'),v=k.querySelector('.v');if(lab&&v)s.outputs[lab.textContent.trim()]=v.textContent.trim()});
  return s;
}
if(studio){
  var mark=function(){if(calcUsed)return;calcUsed=true;track('calculator_used',{tool:CFG.tool||''})};
  studio.addEventListener('input',mark);studio.addEventListener('click',function(e){if(e.target.closest('button'))mark()});
}

/* ---------- Persona (router) ---------- */
$$('[data-route]').forEach(function(a){a.addEventListener('click',function(){LS.set('plex_persona',a.getAttribute('data-route'));track('router_select',{persona:a.getAttribute('data-route')})})});
function applyPersona(form){
  var p=LS.get('plex_persona','');if(!p)return;
  var r=form.querySelector('input[type=radio][data-persona="'+p+'"]');if(r&&!form.querySelector('input[name="'+r.name+'"]:checked'))r.checked=true;
  $$('select',form).forEach(function(s){if(s.value)return;var o=s.querySelector('option[data-persona="'+p+'"]');if(o)s.value=o.value});
}

/* ---------- Multi-step forms ---------- */
$$('[data-gform]').forEach(function(card){
  var form=card.querySelector('form'),steps=$$('.g-step',form),cur=0,started=false,id=card.getAttribute('data-gform');
  var bar=card.querySelector('.g-bar'),fill=bar&&bar.querySelector('i'),count=card.querySelector('.g-count'),names=$$('.g-names li',card);
  var back=card.querySelector('[data-back]'),next=card.querySelector('[data-next]'),sub=card.querySelector('[data-submit]');
  var meta={form_id:id,brand:card.getAttribute('data-brand'),offer:card.getAttribute('data-offer')};
  fillHidden(form);applyPersona(form);
  function show(n){
    cur=n;steps.forEach(function(s,i){s.hidden=i!==n});
    if(fill)fill.style.width=((n+1)/steps.length*100)+'%';
    if(bar)bar.setAttribute('aria-valuenow',n+1);
    if(count)count.textContent='Step '+(n+1)+' of '+steps.length+' · '+steps[n].getAttribute('data-label');
    names.forEach(function(li,i){li.classList.toggle('on',i<=n)});
    back.hidden=n===0;next.hidden=n===steps.length-1;sub.hidden=n!==steps.length-1;
  }
  show(0);
  function start(){if(started)return;started=true;track('start_form',meta);track('step_1',{form_id:id,step:1})}
  form.addEventListener('input',function(e){var f=e.target.closest('.field');if(f)f.classList.remove('invalid');start()});
  form.addEventListener('change',function(e){var f=e.target.closest('.field');if(f)f.classList.remove('invalid');start()});
  next.addEventListener('click',function(){
    start();if(!validate(steps[cur]))return;show(cur+1);track('step_'+(cur+1),{form_id:id,step:cur+1});
    var top=card.getBoundingClientRect().top;if(top<0)card.scrollIntoView({block:'start'});
    var f=steps[cur].querySelector('input:not([type=hidden]),select,textarea');if(f)f.focus({preventScroll:true});
  });
  back.addEventListener('click',function(){show(cur-1);var f=steps[cur].querySelector('input:not([type=hidden]),select,textarea');if(f)f.focus({preventScroll:true})});
  form.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.tagName!=='TEXTAREA'&&cur<steps.length-1){e.preventDefault();next.click()}});
  form.addEventListener('submit',function(e){
    e.preventDefault();
    if(cur<steps.length-1){next.click();return}
    if(!validate(steps[cur])||!consentOk(form))return;
    if(form.querySelector('[name="company_website"]').value)return; // honeypot
    if(form.dataset.sending==='1') return;
    form.dataset.sending='1';
    fillHidden(form);
    var sc=score(form),ref=refId();
    deliver(form,{formId:id,brand:meta.brand,offer:meta.offer,score:sc.score,tier:sc.tier}).then(function(res){
      if(!res||res.ignored) return;
      track('submit_lead',{form_id:id,brand:meta.brand,offer:meta.offer,lead_tier:sc.tier,lead_score:sc.score});
      form.hidden=true;card.classList.add('g-done');
      var th=card.querySelector('.g-thanks');th.hidden=false;
      $$('.g-tier',th).forEach(function(t){t.hidden=t.getAttribute('data-tier')!==sc.tier});
      th.setAttribute('data-tier',sc.tier);
      var r=th.querySelector('.ref');if(r)r.textContent='Reference '+ref;
      th.focus({preventScroll:true});var top=card.getBoundingClientRect().top;if(top<0||top>innerHeight*.6)card.scrollIntoView({block:'start'});
    }).catch(function(){}).then(function(){form.dataset.sending='';});
  });
});

/* ---------- Calculator hand-off ---------- */
$$('[data-handoff]').forEach(function(box){
  var form=box.querySelector('form'),tool=box.getAttribute('data-handoff');fillHidden(form);
  form.addEventListener('input',function(e){var f=e.target.closest('.field');if(f)f.classList.remove('invalid')});
  form.addEventListener('submit',function(e){
    e.preventDefault();if(!validate(form)||!consentOk(form))return;if(form.dataset.sending==='1')return;
    if(form.querySelector('[name="company_website"]').value)return;
    form.dataset.sending='1';
    fillHidden(form);var snap=snapshot(),sc=score(form,+box.getAttribute('data-base')||0),ref=refId();
    deliver(form,{formId:'handoff-'+tool,brand:tool,offer:'Calculator hand-off',score:sc.score,tier:sc.tier}).then(function(res){
      if(!res||res.ignored) return;
      track('submit_lead',{form_id:'handoff-'+tool,brand:tool,offer:'Calculator hand-off',lead_tier:sc.tier,lead_score:sc.score});
      var th=box.querySelector('.g-thanks'),dl=th.querySelector('.g-snap');dl.innerHTML='';
      if(snap)Object.keys(snap.outputs).forEach(function(k){var dt=D.createElement('dt'),dd=D.createElement('dd');dt.textContent=k;dd.textContent=snap.outputs[k];dl.appendChild(dt);dl.appendChild(dd)});
      th.querySelector('.ref').textContent='Reference '+ref;form.hidden=true;th.hidden=false;box.classList.add('g-done');th.focus({preventScroll:true});
    }).catch(function(){}).then(function(){form.dataset.sending='';});
  });
});

/* ---------- Gated guides (magnet modal) ---------- */
var mdl=$('#g-magnet'),curSlug='';
function closeAll(){if(mdl&&mdl.open)mdl.close()}
function openMagnet(slug,placement){
  var m=(CFG.magnets||{})[slug];if(!m||!mdl||!mdl.showModal)return;
  curSlug=slug;var form=$('#magnet',mdl),th=$('.g-thanks',mdl),done=(LS.get('plex_magnets',[])||[]).indexOf(slug)>=0;
  $('#g-mg-k').textContent=placement==='exit_intent'?'Before you go · free guide':'Free guide';
  $('#g-mg-h').textContent=m.title;$('#g-mg-d').textContent=m.desc;
  form.querySelector('[name="magnet"]').value=slug;form.querySelector('[name="offer"]').value=m.title;fillHidden(form);applyPersona(form);
  $('#g-mg-open').href=m.url;$('#g-mg-next').href=m.next;
  form.hidden=done;$('.g-mg-form',mdl).hidden=done;th.hidden=!done;
  if(!mdl.open)mdl.showModal();
  track('view_offer',{offer:m.title,slug:slug,placement:placement||'button'});
  var f=done?th:form.querySelector('input:not([type=hidden])');if(f)f.focus();
}
if(mdl){
  var mf=$('#magnet',mdl);
  mf.addEventListener('input',function(e){var f=e.target.closest('.field');if(f)f.classList.remove('invalid')});
  mf.addEventListener('submit',function(e){
    e.preventDefault();if(!validate(mf)||!consentOk(mf))return;if(mf.dataset.sending==='1')return;
    if(mf.querySelector('[name="company_website"]').value)return;
    mf.dataset.sending='1';
    fillHidden(mf);var sc=score(mf),ref=refId(),m=CFG.magnets[curSlug]||{};
    deliver(mf,{formId:'magnet-'+curSlug,brand:'magnet',offer:m.title||'',score:sc.score,tier:sc.tier}).then(function(res){
      if(!res||res.ignored) return;
      var got=LS.get('plex_magnets',[]);if(got.indexOf(curSlug)<0)got.push(curSlug);LS.set('plex_magnets',got);
      track('download_magnet',{slug:curSlug,lead_tier:sc.tier});track('submit_lead',{form_id:'magnet-'+curSlug,brand:'magnet',offer:m.title,lead_tier:sc.tier,lead_score:sc.score});
      $('.g-mg-form',mdl).hidden=true;var th=$('.g-thanks',mdl);th.hidden=false;th.querySelector('.ref').textContent='Reference '+ref;th.focus();
    }).catch(function(){}).then(function(){mf.dataset.sending='';});
  });
  mdl.addEventListener('click',function(e){if(e.target===mdl)mdl.close()});
  $$('[data-gclose]',mdl).forEach(function(b){b.addEventListener('click',function(){mdl.close()})});
  $('#g-mg-open').addEventListener('click',function(){track('download_magnet',{slug:curSlug,action:'open'})});
  $('#g-mg-next').addEventListener('click',function(){mdl.close()});
}
D.addEventListener('click',function(e){var b=e.target.closest('[data-magnet]');if(b){e.preventDefault();openMagnet(b.getAttribute('data-magnet'),b.getAttribute('data-placement'))}});

/* ---------- Exit intent (desktop, once per session) ---------- */
if(CFG.exit&&W.matchMedia&&W.matchMedia('(min-width:981px) and (pointer:fine)').matches){
  var armed=false;setTimeout(function(){armed=true},5000);
  D.addEventListener('mouseout',function(e){
    if(!armed||e.relatedTarget||e.clientY>10)return;
    if(SS.get('plex_exit')||SS.get('plex_converted')||$('dialog[open]'))return;
    SS.set('plex_exit','1');openMagnet(CFG.exit,'exit_intent');
  });
}

/* ---------- Scroll-depth soft offer (once per session) ---------- */
var toast=$('#g-toast');
if(toast){
  var onS=function(){
    var h=D.documentElement,p=(h.scrollTop+innerHeight)/h.scrollHeight;
    if(p<0.55)return;W.removeEventListener('scroll',onS);
    if(SS.get('plex_toast')||SS.get('plex_converted'))return;SS.set('plex_toast','1');
    toast.hidden=false;requestAnimationFrame(function(){toast.classList.add('in')});
    track('view_offer',{offer:'scroll_toast',slug:CFG.toast,placement:'scroll_toast'});
  };
  if(!SS.get('plex_toast'))W.addEventListener('scroll',onS,{passive:true});
  toast.querySelector('[data-gclose]').addEventListener('click',function(){toast.classList.remove('in');toast.hidden=true});
  toast.querySelector('[data-magnet]').addEventListener('click',function(){toast.classList.remove('in');toast.hidden=true});
}

/* ---------- Sticky mobile CTA bar ---------- */
var sb=$('#g-sticky');
if(sb){
  var hero=$('.hero'),targets=$$('[data-gform],#g-magnet'),ticking=false;
  var upd=function(){
    ticking=false;
    if(SS.get('plex_sticky_x')){sb.classList.remove('on');D.body.classList.remove('g-sticky-on');return}
    var past=hero?hero.getBoundingClientRect().bottom<80:W.scrollY>400,inForm=false;
    targets.forEach(function(t){var r=t.getBoundingClientRect();if(r.top<innerHeight&&r.bottom>0&&t.id!=='g-magnet')inForm=true});
    var foot=$('.site-footer'),nearEnd=foot&&foot.getBoundingClientRect().top<innerHeight;
    var on=past&&!inForm&&!nearEnd;sb.classList.toggle('on',on);D.body.classList.toggle('g-sticky-on',on);
  };
  W.addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(upd)}},{passive:true});W.addEventListener('resize',upd);upd();
  sb.querySelector('[data-gclose]').addEventListener('click',function(){SS.set('plex_sticky_x','1');upd()});
  $$('a',sb).forEach(function(a){a.addEventListener('click',function(){track('cta_click',{placement:a.getAttribute('data-cta')})})});
}

/* ---------- view_offer for in-page offers ---------- */
if('IntersectionObserver' in W){
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;io.unobserve(en.target);var t=en.target;
    track('view_offer',{offer:t.getAttribute('data-offer')||t.id||'offer',form_id:t.getAttribute('data-gform')||t.getAttribute('data-handoff')||'',placement:'inline'})})},{threshold:.35});
  $$('[data-offer-view]').forEach(function(el){io.observe(el)});
}

/* ---------- Print buttons on guides ---------- */
$$('[data-print]').forEach(function(b){b.addEventListener('click',function(){W.print()})});
if(/\/guides\//.test(location.pathname))track('view_offer',{offer:'guide_page',slug:location.pathname.split('/').pop(),placement:'guide'});
W.PlexGrowth={openMagnet:openMagnet,attribution:attribution};
})();
