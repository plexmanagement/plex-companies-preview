/* Silent Partner OS onboarding wizard (v11). Standalone: does not touch app.js or growth.js form logic.
   - One screen per step, progress bar, inline validation, confirmation screen.
   - Endpoint comes from <script id="spos-config" type="application/json"> (src/site_config.py: SPOS_ONBOARDING_ENDPOINT).
   - Blank endpoint = PREVIEW MODE: no network request is ever made. */
(function(){
  var root=document.getElementById('spos-wizard'); if(!root) return;
  var form=document.getElementById('spos-form'),done=document.getElementById('spw-done'),fail=document.getElementById('spw-fail'),sum=document.getElementById('spw-sum');
  var steps=[].slice.call(form.querySelectorAll('.sp-step')),bar=form.querySelector('.g-bar'),barI=bar.querySelector('i'),count=form.querySelector('.g-count');
  var names=[].slice.call(form.querySelectorAll('.sp-names li'));
  var back=form.querySelector('[data-back]'),next=form.querySelector('[data-next]'),submit=form.querySelector('[data-submit]');
  var cfg={endpoint:''};try{cfg=JSON.parse(document.getElementById('spos-config').textContent)||cfg}catch(e){}
  var live=!!cfg.endpoint,cur=0,sending=false,started=false;
  [].forEach.call(root.querySelectorAll('[data-preview]'),function(n){n.hidden=live});
  [].forEach.call(root.querySelectorAll('[data-live]'),function(n){n.hidden=!live});
  function $(s,c){return (c||form).querySelector(s)}
  function val(name){var el=form.elements[name];return el&&el.value?String(el.value).trim():''}
  function checked(name){return [].slice.call(form.querySelectorAll('input[name="'+name+'"]:checked')).map(function(i){return i.value})}
  function setErr(field,on,input){
    if(!field) return; field.classList.toggle('invalid',on);
    var ctl=input||field.querySelector('input,select,textarea'); if(ctl){ if(on){ctl.setAttribute('aria-invalid','true')}else{ctl.removeAttribute('aria-invalid')} }
  }
  function fieldOf(el){return el.closest('.field')}
  var EMAIL=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function check(el){
    var f=fieldOf(el),ok=true,v=(el.value||'').trim();
    if(el.type==='radio'||el.type==='checkbox'){ if(el.name==='consent') ok=el.checked; else return true; }
    else if(el.required&&!v) ok=false;
    else if(el.type==='email'&&v) ok=EMAIL.test(v);
    else if(el.type==='tel'&&v) ok=/^[0-9+().\-\s]{7,20}$/.test(v)&&v.replace(/\D/g,'').length>=7;
    setErr(f,!ok,el); return ok;
  }
  function groupOk(step){
    var ok=true;
    [].forEach.call(step.querySelectorAll('[data-group="locations"]'),function(g){var any=g.querySelector('input:checked');setErr(g,!any,g.querySelector('input'));if(!any)ok=false});
    [].forEach.call(step.querySelectorAll('[data-group="goals"]'),function(g){var any=g.querySelector('input:checked');setErr(g,!any,g.querySelector('input'));if(!any)ok=false});
    return ok;
  }
  function validate(i){
    var step=steps[i],bad=null;
    [].forEach.call(step.querySelectorAll('input:not([type=radio]):not([type=checkbox]):not([name=company_website]),select,textarea,input[name=consent]'),function(el){ if(!check(el)&&!bad) bad=el });
    if(!groupOk(step)&&!bad) bad=step.querySelector('[data-group] input');
    if(bad){ sum.hidden=false; sum.textContent='Please fix the highlighted answer'+(step.querySelectorAll('.invalid').length>1?'s':'')+' to continue.'; bad.focus(); return false }
    sum.hidden=true; sum.textContent=''; return true;
  }
  function show(i,focus){
    cur=i;
    steps.forEach(function(s,k){s.hidden=(k!==i)});
    var n=steps.length,pct=Math.round((i+1)/n*100);
    barI.style.width=pct+'%'; bar.setAttribute('aria-valuenow',i+1);
    count.textContent='Step '+(i+1)+' of '+n+' \u00b7 '+steps[i].getAttribute('data-label');
    names.forEach(function(li,k){li.className=(k===i?'on':(k<i?'ok':''))});
    back.hidden=(i===0); next.hidden=(i===n-1); submit.hidden=(i!==n-1);
    sum.hidden=true;
    if(focus){var h=steps[i].querySelector('.sp-sh'); if(h){h.focus({preventScroll:true}); var r=root.getBoundingClientRect(); if(r.top<0||r.top>window.innerHeight*0.5) root.scrollIntoView({block:'start',behavior:'smooth'})}}
  }
  function track(ev){ try{ if(window.dataLayer) window.dataLayer.push({event:ev,form_id:'spos-onboarding'}) }catch(e){} }
  next.addEventListener('click',function(){ if(!started){started=true;track('spos_wizard_start')} if(validate(cur)) show(cur+1,true) });
  back.addEventListener('click',function(){ if(cur>0) show(cur-1,true) });
  form.addEventListener('keydown',function(e){ if(e.key==='Enter'&&e.target.tagName!=='TEXTAREA'&&e.target.tagName!=='BUTTON'){ e.preventDefault(); if(cur<steps.length-1){ next.click() } else { form.requestSubmit?form.requestSubmit():submit.click() } } });
  form.addEventListener('input',function(e){ var f=fieldOf(e.target); if(f&&f.classList.contains('invalid')){ if(e.target.type==='radio'||e.target.type==='checkbox'&&e.target.name!=='consent'){ var g=f.querySelector('input:checked'); if(g) setErr(f,false,g) } else check(e.target) } });
  form.addEventListener('change',function(e){ var f=fieldOf(e.target); if(f&&f.classList.contains('invalid')&&(e.target.type==='radio'||e.target.type==='checkbox')){ if(e.target.name==='consent'){check(e.target)}else{ if(f.querySelector('input:checked')) setErr(f,false,e.target) } } });
  function payload(){
    return {business_name:val('business_name'),venue_type:val('venue_type'),locations:(checked('locations')[0]||''),pos:val('pos'),accounting:val('accounting'),
      goals:checked('goals'),notes:val('notes'),contact_name:val('contact_name'),email:val('email'),phone:val('phone'),role:val('role'),consent:!!form.elements.consent.checked,
      source:'silent-partner-os.html',page:location.href,submittedAt:new Date().toISOString()};
  }
  function recap(p){
    var rows=[['Business',p.business_name+' ('+p.venue_type+')'],['Locations',p.locations],['POS',p.pos],['Accounting',p.accounting],['Goals',p.goals.join('; ')],['Contact',p.contact_name+' \u00b7 '+p.email+(p.phone?' \u00b7 '+p.phone:'')]];
    var dl=document.getElementById('spw-recap'); dl.innerHTML='';
    rows.forEach(function(r){var d=document.createElement('div'),t=document.createElement('dt'),x=document.createElement('dd');t.textContent=r[0];x.textContent=r[1];d.appendChild(t);d.appendChild(x);dl.appendChild(d)});
  }
  function finish(p){
    recap(p); form.hidden=true; fail.hidden=true; done.hidden=false; root.classList.add('sent'); done.focus({preventScroll:true});
    root.scrollIntoView({block:'start',behavior:'smooth'}); track('spos_wizard_complete');
  }
  form.addEventListener('submit',function(e){
    e.preventDefault(); if(sending) return;
    if(val('company_website')) { return } /* honeypot: silently ignore bots */
    for(var i=0;i<steps.length;i++){ if(!validate(i)){ show(i,false); return } }
    var p=payload();
    if(!live){ finish(p); return }            /* PREVIEW MODE: nothing leaves the browser */
    sending=true; submit.disabled=true; submit.textContent='Sending\u2026';
    fetch(cfg.endpoint,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(p)})
      .then(function(r){ if(!r.ok) throw new Error('bad status'); finish(p) })
      .catch(function(){ form.hidden=true; fail.hidden=false; fail.focus&&fail.setAttribute('tabindex','-1'); fail.focus() })
      .then(function(){ sending=false; submit.disabled=false; submit.innerHTML='Send my answers' });
  });
  fail.querySelector('[data-retry]').addEventListener('click',function(){ fail.hidden=true; form.hidden=false; show(steps.length-1,true) });
  root.querySelector('[data-restart]').addEventListener('click',function(){ form.reset(); steps.forEach(function(s){[].forEach.call(s.querySelectorAll('.invalid'),function(f){setErr(f,false)})}); done.hidden=true; form.hidden=false; root.classList.remove('sent'); started=false; show(0,true) });
  show(0,false);
})();
