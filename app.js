/* Plex Companies — interactions v2 (vanilla, no dependencies, no network calls) */
(function(){
'use strict';
document.documentElement.classList.add('js');
var $=function(s,c){return (c||document).querySelector(s)};
var $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
var money=function(n,compact){
  var neg=n<0,a=Math.abs(n),s;
  if(compact&&a>=1e6)s='$'+(a/1e6).toFixed(a>=1e7?1:2)+'M';
  else if(compact&&a>=1e4)s='$'+Math.round(a/1e3)+'K';
  else s='$'+Math.round(a).toLocaleString('en-US');
  return (neg?'−':'')+s;
};
var pct=function(n,d){return (n*100).toFixed(d==null?2:d)+'%'};
function pmt(P,rate,years){var r=rate/12,n=years*12;return r?P*r/(1-Math.pow(1+r,-n)):P/n}
function balanceAfter(P,rate,years,months){var r=rate/12,p=pmt(P,rate,years);return P*Math.pow(1+r,months)-p*(Math.pow(1+r,months)-1)/r}

/* Header + menu */
var hdr=$('.site-header');
function onScroll(){if(hdr)hdr.classList.toggle('scrolled',window.scrollY>40)}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
var mb=$('.menu-btn');
if(mb)mb.addEventListener('click',function(){var o=document.body.classList.toggle('menu-open');mb.setAttribute('aria-expanded',o)});
$$('.nav-links a').forEach(function(a){a.addEventListener('click',function(){document.body.classList.remove('menu-open');if(mb)mb.setAttribute('aria-expanded','false')})});

/* Reveal */
if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
  $$('.rv').forEach(function(el){io.observe(el)});
}else $$('.rv').forEach(function(el){el.classList.add('in')});

/* Range sliders: fill + output */
function bindRange(el,fmt){
  var out=$('output[for="'+el.id+'"]');
  var upd=function(){var p=(el.value-el.min)/(el.max-el.min)*100;el.style.setProperty('--p',p+'%');if(out)out.textContent=fmt(+el.value)};
  el.addEventListener('input',upd);upd();
}
function seg(group,cb){
  var bs=$$('button',group);
  bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});cb(b.dataset.v)})});
  var cur=bs.filter(function(b){return b.getAttribute('aria-pressed')==='true'})[0]||bs[0];return cur.dataset.v;
}

/* ---------- Flywheel explorer ---------- */
var FLY={
 re:{step:'Find and acquire',name:'Plex Real Estate',role:'The owner conversation. Every seller hears three honest paths (retail, cash, or keep and manage), and every lead ends up with somewhere to go.',href:'real-estate.html',cta:'Explore the 3-Option Owner Play',
  feeds:[['con','Pre-listing repairs and buyer renovations are scoped and priced by Plex Contracting before the offer is written.'],['dev','Off-market sites, tired assets, and land surface through owner conversations before they reach the MLS.'],['pm','Investor buyers close and hand off to Plex Property Management on day one, with rent comps proven before closing.'],['hosp','Retail and restaurant-ready space found through owner conversations can be considered for Plex Hospitality venues.']]},
 con:{step:'Build out',name:'Plex Contracting',role:'Cost discipline. Every job is estimated and tracked by CSI division, building a proprietary $/SF library from completed work.',href:'contracting.html',cta:'See Plex Contracting',
  feeds:[['re','Renovated, inspection-ready listings sell faster and at stronger prices.'],['dev','As-built $/SF by CSI division takes the guesswork out of development budgets and contingency.'],['pm','Durable, standardized finishes lower turn cost and maintenance across every managed door.'],['hosp','Restaurant and bar build-outs and refreshes are scoped, priced, and sequenced by Plex Contracting.']]},
 dev:{step:'Entitle',name:'Plex Development',role:'The wealth engine. Ground-up, value-add, and build-to-hold projects that use every data stream and stay in the portfolio.',href:'development.html',cta:'Open the Pro Forma Studio',
  feeds:[['re','Completed product, lease-ups, and dispositions are marketed through Plex Real Estate.'],['con','Ground-up and repositioning scopes keep Plex Contracting crews loaded and costs benchmarked.'],['pm','Stabilized assets hand off to Plex Property Management and stay managed for the long term.'],['hosp','Food-and-beverage and retail space in a Plex project gives a venue a place to operate.']]},
 pm:{step:'Run the asset',name:'Plex Property Management',role:'The recurring-revenue engine and the platform’s source of truth: live rent rolls, vacancy, and operating costs across every managed door.',href:'property-management.html',cta:'Explore Property Management',
  feeds:[['re','Landlords ready to sell are routed to Plex Real Estate, so the listing team already knows the asset, the tenants, and the numbers.'],['con','Turns, make-ready, and CapEx flow to Plex Contracting at portfolio pricing with standardized finish specs.'],['dev','Actual rents, vacancy, and OpEx underwrite every Plex Development pro forma, so no deal rests on a broker’s projections.'],['hosp','Property management runs the building around the venue: leasing, maintenance, and owner reporting.']]},
 hosp:{step:'Operate venues',name:'Plex Hospitality',role:'The operating arm of the cycle. Plex runs restaurant and bar venues on real property, proof that we run real businesses, not just buildings.',href:'hospitality.html',cta:'Meet the venues',
  feeds:[['re','Running venues sharpens how we evaluate retail and restaurant space for owners who buy, sell, or lease it.'],['con','Restaurant and bar scopes stay a natural fit for Plex Contracting’s finish-out work.'],['dev','First-hand operating experience informs how food-and-beverage and retail space is programmed in a project.'],['pm','Operating venues keeps the team close to the tenant side of the lease: hours, traffic, deliveries, and upkeep.']]}
};
var NAMES={pm:'Property Mgmt',re:'Real Estate',con:'Contracting',dev:'Development',hosp:'Hospitality'};
var STEPS=['re','con','dev','pm','hosp'];
var fp=$('#fly-panel');
if(fp){
  var setFly=function(k){
    var d=FLY[k];fp.dataset.k=k;
    $$('.fly-svg .node').forEach(function(n){n.classList.toggle('on',n.dataset.k===k);n.setAttribute('aria-pressed',n.dataset.k===k)});
    $$('.fly-svg .edge').forEach(function(e){e.classList.toggle('on',e.dataset.a===k||e.dataset.b===k)});
    $$('.fly-tabs button').forEach(function(b){b.setAttribute('aria-selected',b.dataset.k===k)});
    fp.innerHTML='<div class="eyebrow">Step '+(STEPS.indexOf(k)+1)+' of 5 · '+d.step+'</div><h3 style="margin-top:18px">'+d.name+'</h3><p class="role">'+d.role+'</p><ul class="feeds">'+
      d.feeds.map(function(f){return '<li><span class="to">→ '+NAMES[f[0]]+'</span><p>'+f[1]+'</p></li>'}).join('')+
      '</ul><a class="link" href="'+d.href+'"'+(d.href.indexOf('http')===0?' rel="noopener"':'')+'>'+d.cta+' <svg viewBox="0 0 16 10" width="16" height="10" fill="none" stroke="currentColor"><path d="M0 5h15M11 1l4 4-4 4"/></svg></a>';
  };
  $$('.fly-svg .node').forEach(function(n){
    n.addEventListener('click',function(){setFly(n.dataset.k)});
    n.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();setFly(n.dataset.k)}});
  });
  $$('.fly-tabs button').forEach(function(b){b.addEventListener('click',function(){setFly(b.dataset.k)})});
  setFly('re');
}

/* ---------- 3-Option Owner Wealth Studio ---------- */
var os=$('#owner-studio');
if(os){
  var market='frisco';
  var TAX={frisco:0.0245,gf:0.0185};
  var ids=['o-value','o-loan','o-rent','o-rehab'];
  ids.forEach(function(id){bindRange($('#'+id),function(v){return id==='o-rent'?money(v)+'/mo':money(v)})});
  if($('#o-mgmt')) bindRange($('#o-mgmt'),function(v){return (Math.round(v*10)/10).toString().replace(/\.0$/,'')+'%'});
  var runO=function(){
    var V=+$('#o-value').value,L=+$('#o-loan').value,R=+$('#o-rent').value,H=+$('#o-rehab').value;
    var mgmtRate=$('#o-mgmt')?(+$('#o-mgmt').value||0)/100:0;
    var retail=V*(1-0.06-0.015)-L-H;
    var offer=V*0.80-H, cash=offer*0.99-L;
    var rate=0.065,term=27,mo=pmt(L,rate,term),debt=mo*12;
    var cum=0,cf1=0;
    for(var y=0;y<5;y++){
      var gross=R*12*Math.pow(1.03,y),eff=gross*0.95,mgmt=eff*mgmtRate,maint=gross*0.06,tax=V*TAX[market]*Math.pow(1.02,y);
      var cf=eff-mgmt-maint-tax-(L>0?debt:0);if(y===0)cf1=cf;cum+=cf;
    }
    var paydown=L>0?L-Math.max(0,balanceAfter(L,rate,term,60)):0;
    var equity=V-L, netCF=cum-H, hold=equity+netCF+paydown;
    $('#k-retail').textContent=money(retail);$('#k-cash').textContent=money(cash);$('#k-hold').textContent=money(hold);
    $('#k-retail-s').textContent='After 6% commission, 1.5% closing and '+money(H,true)+' rehab';
    $('#k-cash-s').textContent='Offer '+money(offer,true)+' as-is · no repairs, showings, or commission';
    $('#k-hold-s').textContent='Yr-1 cash flow '+money(cf1/12)+'/mo · paydown '+money(paydown,true);
    var vals=[retail,cash,hold],max=Math.max.apply(null,vals.concat([1]));
    [['retail',retail],['cash',cash],['hold',hold]].forEach(function(p){
      var w=Math.max(0,p[1])/max*100;$('#bar-'+p[0]).style.width=w+'%';
      var v=$('#bv-'+p[0]);v.textContent=money(p[1],true);v.classList.toggle('neg',p[1]<0);
    });
    var hs=$('#bar-hold .seg2');if(hs){var part=Math.max(0,netCF+paydown);hs.style.width=(hold>0?Math.min(100,part/hold*100):0)+'%'}
    $('#hold-break').textContent='Equity '+money(equity,true)+' + net cash flow '+money(netCF,true)+' + paydown '+money(paydown,true);
    var best=vals.indexOf(Math.max.apply(null,vals));
    ['k-retail','k-cash','k-hold'].forEach(function(id,i){var c=$('#'+id).closest('.kpi');c.classList.toggle('lead',i===best);c.classList.toggle('hold',i===2)});
  };
  market=seg($('#o-market'),function(v){market=v;runO()});
  ids.forEach(function(id){$('#'+id).addEventListener('input',runO)});
  if($('#o-mgmt')) $('#o-mgmt').addEventListener('input',runO);
  runO();
}

/* ---------- CSI Cost Estimator ---------- */
var est=$('#estimator');
if(est){
  var MODES={
   commercial:{label:'Commercial / Restaurant Finish-Out',rate:{std:175,prem:265},sf:[1000,12000,3200,100],cont:.07,wk:function(s){return 8+s/450},
     divs:[['01','General Requirements',9],['02','Existing Conditions & Demo',3],['03','Concrete',4],['05','Metals',3],['06','Wood, Millwork & Casework',9],['08','Openings & Storefront',7],['09','Finishes',16],['10','Specialties',2],['11','Food Service Equipment',11],['22','Plumbing',10],['23','HVAC',12],['26','Electrical',11],['27/28','Communications & Life Safety',3]],
     draws:[['Mobilization & demo',10],['Underground & MEP rough-in',25],['Framing, drywall & ceilings',20],['Finishes & millwork',25],['Equipment, trim-out & final',15],['Retainage at CO',5]]},
   newbuild:{label:'Residential New Build',rate:{std:195,prem:295},sf:[1800,7500,3600,50],cont:.05,wk:function(s){return 22+s/320},
     divs:[['01','General Requirements',8],['31','Earthwork & Site Prep',6],['03','Concrete & Foundation',10],['06','Framing & Carpentry',17],['07','Roofing & Thermal Envelope',8],['08','Windows & Doors',8],['09','Finishes',16],['12','Cabinetry & Fixtures',3],['22','Plumbing',7],['23','HVAC',6],['26','Electrical',7],['32','Exterior Improvements',4]],
     draws:[['Foundation',15],['Framing & dry-in',25],['MEP rough-in',15],['Insulation & drywall',15],['Finishes & cabinetry',20],['Final & certificate of occupancy',10]]},
   rehab:{label:'Rehab / Portfolio CapEx',rate:{std:62,prem:115},sf:[800,5000,2200,50],cont:.10,wk:function(s){return 4+s/550},
     divs:[['01','General Requirements',8],['02','Selective Demolition',7],['06','Carpentry & Repairs',12],['07','Roofing & Envelope',10],['08','Windows & Doors',8],['09','Flooring, Drywall & Paint',24],['12','Cabinetry & Counters',11],['22','Plumbing',8],['23','HVAC',6],['26','Electrical',6]],
     draws:[['Demo & mobilization',15],['Rough trades',25],['Finishes',35],['Punch list & final',25]]}
  };
  var mode='commercial',tier='std',sfEl=$('#e-sf');
  var fmtSF=function(v){return Math.round(v).toLocaleString('en-US')+' SF'};
  var setMode=function(m){mode=m;var c=MODES[m].sf;sfEl.min=c[0];sfEl.max=c[1];sfEl.step=c[3];sfEl.value=c[2];
    $('#e-sf-min').textContent=c[0].toLocaleString('en-US');$('#e-sf-max').textContent=c[1].toLocaleString('en-US');sfEl.dispatchEvent(new Event('input'))};
  bindRange(sfEl,fmtSF);
  var runE=function(){
    var M=MODES[mode],sf=+sfEl.value,rate=M.rate[tier],hard=sf*rate,cont=hard*M.cont,total=hard+cont,wks=Math.round(M.wk(sf));
    $('#e-total').textContent=money(total,true);$('#e-total-s').textContent=money(rate)+'/SF hard cost';
    $('#e-cont').textContent=money(cont,true);$('#e-cont-s').textContent=Math.round(M.cont*100)+'% owner contingency';
    $('#e-psf').textContent=money(total/sf)+'/SF';$('#e-psf-s').textContent='All-in incl. contingency';
    $('#e-wks').textContent=wks+' wks';$('#e-wks-s').textContent='Indicative build duration';
    var mx=Math.max.apply(null,M.divs.map(function(d){return d[2]}));
    $('#csi').innerHTML=M.divs.map(function(d){return '<div class="csi-row"><span class="code">'+d[0]+'</span><span class="nm" title="'+d[1]+'">'+d[1]+'</span><span class="tr"><i style="width:'+(d[2]/mx*100)+'%"></i></span><span class="amt">'+money(hard*d[2]/100,true)+'</span><span class="pc">'+d[2]+'%</span></div>'}).join('');
    $('#stack').innerHTML=M.divs.map(function(d,i){return '<i title="'+d[0]+' '+d[1]+'" style="width:'+d[2]+'%;background:rgba(var(--lt-rgb),'+(0.95-i*0.06).toFixed(2)+')"></i>'}).join('');
    var acc=0,wkAcc=0;
    $('#draw-line').innerHTML=M.draws.map(function(d){return '<i style="flex-grow:'+d[1]+'"></i>'}).join('');
    $('#draws').innerHTML=M.draws.map(function(d,i){acc+=d[1];var w=Math.max(1,Math.round(wks*acc/100));return '<div class="draw"><span class="no">D'+(i+1)+'</span><span>'+d[0]+'<small>Week '+w+'</small></span><span class="pc">'+d[1]+'%</span><span class="amt">'+money(total*d[1]/100,true)+'</span></div>'}).join('');
  };
  mode=seg($('#e-mode'),function(v){setMode(v);runE()});
  tier=seg($('#e-tier'),function(v){tier=v;runE()});
  sfEl.addEventListener('input',runE);setMode(mode);runE();
}

/* ---------- Institutional Pro Forma + Sensitivity ---------- */
var pf=$('#proforma');
if(pf){
  bindRange($('#p-cost'),function(v){return money(v,true)});
  bindRange($('#p-noi'),function(v){return money(v,true)});
  bindRange($('#p-cap'),function(v){return v.toFixed(2)+'%'});
  bindRange($('#p-ltc'),function(v){return Math.round(v)+'%'});
  var REFI_LTV=.65,REFI_RATE=.0625;
  var runP=function(){
    var C=+$('#p-cost').value,N=+$('#p-noi').value,cap=+$('#p-cap').value/100,ltc=+$('#p-ltc').value/100;
    var yoc=N/C,spread=(yoc-cap)*1e4,val=N/cap,created=val-C;
    var loan=C*ltc,equity=C-loan,refi=val*REFI_LTV,net=refi-loan,left=equity-net,ds=pmt(refi,REFI_RATE,30)*12,dscr=N/ds;
    $('#p-yoc').textContent=pct(yoc);
    $('#p-spread').textContent=(spread>=0?'+':'')+Math.round(spread)+' bps';
    var b=$('#p-badge');b.className='badge '+(spread>=150?'pass':spread>=100?'watch':'fail');b.textContent=spread>=150?'Pass':spread>=100?'Watch':'Fail';
    $('#p-spread-s').textContent=spread>=150?'Clears 150 bps institutional hurdle':spread>=100?'Thin: 100–150 bps, scrutinize cost & rents':'Below 100 bps: risk not compensated';
    $('#p-val').textContent=money(val,true);$('#p-val-s').textContent='NOI ÷ '+pct(cap)+' exit cap';
    $('#p-created').textContent=money(created,true);$('#p-created-s').textContent=pct(created/C,1)+' margin on cost';
    $('#p-loan').textContent=money(loan,true);$('#p-equity').textContent=money(equity,true);
    $('#p-refi').textContent=money(refi,true);$('#p-net').textContent=money(net,true);
    $('#p-left').textContent=left<=0?money(-left,true)+' out':money(left,true);
    $('#p-left-l').textContent=left<=0?'All equity returned + cash out':'Cash left in deal';
    $('#p-dscr').textContent=dscr.toFixed(2)+'x';
    $('#p-dscr').style.color=dscr>=1.25?'var(--pass)':dscr>=1.1?'var(--watch)':'var(--fail)';
    var eqb=$('#p-eqbar');var ret=Math.max(0,Math.min(1,net/equity));eqb.style.width=(ret*100)+'%';
    $('#p-eqpct').textContent=Math.round(Math.max(0,net/equity)*100)+'% of equity returned at refi';
    var caps=[cap-.005,cap,cap+.005],vars=[-.05,0,.10],rows='';
    var mx=Math.abs(created)||1;
    caps.forEach(function(c,ri){
      rows+='<tr><th class="rh" scope="row">'+pct(c)+'</th>';
      vars.forEach(function(v,ci){
        var cc=C*(1+v),vc=N/c-cc,sp=(N/cc-c)*1e4,a=Math.min(1,Math.abs(vc)/(mx*1.6));
        var bg=vc>=0?'rgba(var(--lt-rgb),'+(0.12+a*0.6).toFixed(2)+')':'rgba(196,106,91,'+(0.15+a*0.5).toFixed(2)+')';
        rows+='<td class="'+(ri===1&&ci===1?'base':'')+'" style="background:'+bg+'">'+money(vc,true)+'<small>'+Math.round(sp)+' bps</small></td>';
      });rows+='</tr>';
    });
    $('#sens-body').innerHTML=rows;
  };
  ['p-cost','p-noi','p-cap','p-ltc'].forEach(function(id){$('#'+id).addEventListener('input',runP)});runP();
}

/* ---------- Lead forms (HubSpot-ready, no network) ---------- */
$$('form[data-lead]').forEach(function(f){
  var qs=new URLSearchParams(location.search);
  ['utm_source','utm_medium','utm_campaign','utm_content','utm_term','purl','hsa_ref'].forEach(function(k){var el=f.querySelector('[name="'+k+'"]');if(el&&qs.get(k))el.value=qs.get(k)});
  var pg=f.querySelector('[name="page_url"]');if(pg)pg.value=location.href.split('#')[0];
  var ref=f.querySelector('[name="referrer"]');if(ref)ref.value=document.referrer||'';
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var ok=true;
    $$('[required]',f).forEach(function(i){
      var v=(i.type==='radio')?!!f.querySelector('[name="'+i.name+'"]:checked'):i.value.trim()!=='';
      if(v&&i.type==='email')v=/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(i.value);
      if(v&&i.type==='tel')v=i.value.replace(/\D/g,'').length>=10;
      var fl=i.closest('.field');if(fl)fl.classList.toggle('invalid',!v);if(!v)ok=false;
    });
    if(!ok){var first=f.querySelector('.invalid input,.invalid select,.invalid textarea');if(first)first.focus();return}
    var hp=f.querySelector('[name="company_website"]'); if(hp&&hp.value)return;
    if(!window.PlexLeads) return;
    if(f.dataset.sending==='1') return;
    f.dataset.sending='1';
    var card=f.closest('.form-card');
    window.PlexLeads.submit(f,{formId:f.id,brand:(f.querySelector('[name=brand]')||{}).value||''}).then(function(res){
      if(!res||res.ignored) return;
      var r=card.querySelector('.ref');
      if(r)r.textContent='Reference PLX-'+Date.now().toString(36).toUpperCase().slice(-6);
      card.classList.add('sent');
      var s=card.querySelector('.success');if(s){s.setAttribute('tabindex','-1');s.focus()}
    }).catch(function(){window.PlexLeads.showError(f)}).then(function(){f.dataset.sending='';});
  });
  $$('input,select,textarea',f).forEach(function(i){i.addEventListener('input',function(){var fl=i.closest('.field');if(fl)fl.classList.remove('invalid')})});
});
$$('[data-reset]').forEach(function(b){b.addEventListener('click',function(){var c=b.closest('.form-card');c.classList.remove('sent');c.querySelector('form').reset()})});

/* ---------- Legal dialogs ---------- */
function openDlg(id){var d=document.getElementById(id);if(d&&d.showModal&&!d.open)d.showModal()}
$$('[data-dialog]').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();openDlg(b.dataset.dialog);history.replaceState(null,'','#'+b.dataset.dialog)})});
$$('dialog.legal-modal').forEach(function(d){
  d.addEventListener('click',function(e){if(e.target===d)d.close()});
  d.addEventListener('close',function(){if(location.hash==='#'+d.id)history.replaceState(null,'',location.pathname+location.search)});
  $$('[data-close]',d).forEach(function(b){b.addEventListener('click',function(){d.close()})});
});
if(location.hash==='#trec-iabs'||location.hash==='#trec-cpn')openDlg(location.hash.slice(1));
var yr=$('#yr');if(yr)yr.textContent=new Date().getFullYear();
})();
