CSS = '''
/* ===== v10 company presence layer ===== */
[data-brand="plex-property-management"]{--bronze:#8BC445;--bronze-lt:#8BC445;--bronze-dk:#5E8F27;--bronze-ink:#4A7A12;--acc-rgb:139,196,69;--lt-rgb:139,196,69}
.g-proofbar.n4{grid-template-columns:repeat(4,minmax(0,1fr))}
.sec.tight.pr-proof{padding-top:0;padding-bottom:0}
.pr-proof .g-proofbar{margin:0;border-top:0}
.pr-hero .display{max-width:19ch;font-size:clamp(2.4rem,5vw,4.3rem)}
.pr-offices address{margin:0 0 16px}
.pr-offices address b{font-family:var(--serif);font-weight:500;color:var(--alabaster)}
.pr-offices .mk-tel.sm{font-size:1.25rem}
.pr-bym{background:var(--paper)}
.pr-mk-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.pr-mk{display:flex;flex-direction:column;gap:12px;padding:clamp(24px,2.6vw,36px);background:#fff;border:1px solid var(--line);border-top:3px solid var(--bronze)}
.pr-mk .g-k{color:var(--bronze-ink);margin:0}
.pr-mk h3{font-family:var(--serif);font-weight:500;font-size:clamp(1.6rem,2.4vw,2.1rem);letter-spacing:-.02em;margin:0}
.pr-who{margin:0;font-size:1.02rem;line-height:1.6;color:var(--ink)}
.pr-mk ul{list-style:none;margin:2px 0;padding:0;display:grid;gap:10px;font-size:.93rem;line-height:1.55}
.pr-mk li{position:relative;padding-left:18px}
.pr-mk li::before{content:"";position:absolute;left:0;top:.62em;width:7px;height:7px;border-radius:50%;background:var(--bronze)}
.pr-chips{display:flex;flex-wrap:wrap;gap:8px;margin:2px 0}
.pr-chips span{border:1px solid var(--line);color:var(--ink);font-size:11.5px;letter-spacing:.04em;padding:6px 12px}
.pr-office{margin:4px 0 0;padding-top:14px;border-top:1px solid var(--line);font-size:.88rem;color:var(--mute)}
.pr-office a{color:var(--ink)}
.pr-hint{margin:0;font-size:.82rem;line-height:1.5;color:var(--mute)}
.pr-hint b{color:var(--ink);font-weight:600}
.pr-mk-cta{display:flex;flex-direction:column;gap:16px;align-items:flex-start;margin-top:auto;padding-top:10px}
.pr-mk-cta .go,.pr-venue .go{display:inline-flex;align-items:center;gap:10px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;color:var(--ink)}
.pr-mk-cta .go:hover,.pr-mk-cta .go:focus-visible{color:var(--bronze-ink)}
.pr-svc{background:#fff}
.pr-svc-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.pr-svc-grid.c4{grid-template-columns:repeat(4,minmax(0,1fr))}
.g-plan .g-cta{gap:12px}
.pr-svc-card{padding:26px 24px 28px;border:1px solid var(--line);border-top:3px solid var(--bronze);background:var(--paper)}
.pr-svc-card .n{font-family:var(--sans);font-weight:600;font-size:11px;letter-spacing:.18em;color:var(--bronze-ink)}
.pr-svc-card h3{font-family:var(--serif);font-weight:500;font-size:1.2rem;letter-spacing:-.01em;margin:12px 0 8px}
.pr-svc-card p{margin:0;color:var(--mute);line-height:1.6;font-size:.94rem}
.pr-types{list-style:none;margin:34px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.pr-types li{display:flex;flex-direction:column;gap:6px;padding:22px 22px 22px 24px;border-left:1px solid var(--line)}
.pr-types li:first-child{border-left:0;padding-left:0}
.pr-types b{font-family:var(--serif);font-weight:500;font-size:1.15rem;letter-spacing:-.01em}
.pr-types span{color:var(--mute);font-size:.9rem;line-height:1.5}
.pr-legal{background:var(--paper)}
.pr-legal-in{max-width:820px;padding:28px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.pr-legal .eyebrow{color:var(--bronze-ink)}
.pr-legal h2{margin:12px 0 12px}
.pr-legal p{line-height:1.7;margin:0 0 10px}
.pr-ph{margin:18px 0 0;padding:14px 18px;border:1px dashed rgba(22,22,24,.35);color:var(--mute);font-size:.88rem;max-width:640px}
.pr-ph b{font-weight:600;font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--bronze-ink);margin-right:10px}
.pr-venues{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.pr-venue{display:flex;flex-direction:column;gap:12px;padding:26px;background:rgba(244,242,238,.04);border:1px solid var(--line-dk2);border-top:3px solid var(--bronze)}
.pr-plate{display:flex;align-items:center;justify-content:center;background:#F4F2EE;padding:18px;min-height:160px;margin-bottom:6px}
.pr-plate img{max-height:128px;width:auto;max-width:100%;height:auto}
.pr-venue .g-k{color:var(--bronze-lt);margin:0}
.pr-venue h3{font-family:var(--serif);font-weight:500;font-size:1.6rem;letter-spacing:-.02em;margin:0;color:var(--alabaster)}
.pr-vline{margin:0;color:rgba(244,242,238,.78);line-height:1.6;font-size:.95rem}
.pr-venue dl{display:grid;gap:12px;margin:4px 0 0}
.pr-venue dt{font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--bronze-lt)}
.pr-venue dd{margin:3px 0 0;color:rgba(244,242,238,.88);font-size:.92rem;line-height:1.55}
.pr-venue dd a{color:inherit}
.pr-vnote{margin:0;font-size:.85rem;color:rgba(244,242,238,.6)}
.pr-venue .go{margin-top:auto;padding-top:8px;color:var(--bronze-lt)}
.pr-vdisc{margin:26px 0 0;font-size:.85rem;color:rgba(244,242,238,.62);max-width:68ch}
.mk-hosp-cta{margin-top:28px}
@media(max-width:1100px){
 .pr-svc-grid,.pr-svc-grid.c4{grid-template-columns:repeat(2,minmax(0,1fr))}
 .pr-venues{grid-template-columns:repeat(2,minmax(0,1fr))}
 .g-proofbar.n4{grid-template-columns:repeat(2,minmax(0,1fr))}
 .g-proofbar.n4>div:nth-child(3){border-left:0;padding-left:0}
 .g-proofbar.n4>div:nth-child(n+3){border-top:1px solid var(--line)}
 .pr-types{grid-template-columns:repeat(2,minmax(0,1fr))}
 .pr-types li:nth-child(3){border-left:0;padding-left:0}
 .pr-types li:nth-child(n+3){border-top:1px solid var(--line)}
}
@media(max-width:860px){
 .pr-mk-grid,.pr-svc-grid,.pr-svc-grid.c4,.pr-venues{grid-template-columns:minmax(0,1fr)}
 .pr-hero .display{max-width:none}
 .pr-hero .cta-row .btn{width:100%;justify-content:space-between}
}
@media(max-width:760px){
 .g-proofbar.n4{grid-template-columns:minmax(0,1fr)}
 .g-proofbar.n4>div{border-left:0;border-top:1px solid var(--line);padding:20px 0}
 .g-proofbar.n4>div:first-child{border-top:0}
 .pr-types{grid-template-columns:minmax(0,1fr)}
 .pr-types li{border-left:0;border-top:1px solid var(--line);padding:18px 0}
 .pr-types li:first-child{border-top:0}
}
'''
