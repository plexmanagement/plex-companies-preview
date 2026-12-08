CSS = '''
/* ===== v11 operators + Silent Partner OS layer ===== */
[data-brand="silent-partner-os"]{--bronze:#1E6CFF;--bronze-lt:#8DB4FF;--bronze-dk:#1555CC;--bronze-ink:#1555CC;--acc-rgb:30,108,255;--lt-rgb:141,180,255}
/* hospitality: operators and partners */
.pr-ops{background:var(--paper)}
.pr-ops-k{margin:34px 0 14px;color:var(--bronze-ink)}
.pr-track{list-style:none;margin:0 0 28px;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.pr-track a{display:flex;flex-direction:column;gap:8px;height:100%;padding:22px 22px 24px;background:#fff;border:1px solid var(--line);border-left:3px solid var(--bronze);text-decoration:none;color:var(--ink);transition:border-color .25s,transform .25s var(--ease)}
.pr-track a:hover,.pr-track a:focus-visible{border-color:var(--bronze);transform:translateY(-2px)}
.pr-track b{font-family:var(--serif);font-weight:500;font-size:1.15rem;letter-spacing:-.01em}
.pr-track span{color:var(--mute);font-size:.92rem;line-height:1.55}
.pr-ops-foot{margin-top:34px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:28px;align-items:center;padding:26px 28px;background:#fff;border:1px solid var(--line)}
.pr-ops-foot p{margin:0;line-height:1.65;color:var(--ink);font-size:.98rem}
.pr-ops-foot .cta-row{margin:0;justify-content:flex-end;flex-wrap:wrap;gap:12px}
/* index hospitality: three buttons wrap cleanly */
.hosp-sec .cta-row{flex-wrap:wrap;gap:12px}
/* footer family strip: text entry for Silent Partner OS */
.foot-family .fam-txt a{display:flex;flex-direction:column;gap:2px;padding:6px 0 6px 28px;border-left:1px solid var(--line-dk2);color:var(--alabaster);text-decoration:none}
.foot-family .fam-txt span{font-family:var(--serif);font-weight:600;font-size:1.2rem;letter-spacing:-.01em;line-height:1.1}
.foot-family .fam-txt small{font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--bronze-lt)}
/* Silent Partner OS page */
.sp-hero{background:radial-gradient(900px 520px at 88% 0%,rgba(30,108,255,.22),transparent 62%),#07090E}
.sp-hero .display{max-width:15ch}
.sp-textlink{display:inline-flex;align-items:center;min-height:44px;margin-left:8px;padding:0 6px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--alabaster);text-decoration:underline;text-underline-offset:6px;text-decoration-color:rgba(244,242,238,.4)}
.sp-textlink:hover,.sp-textlink:focus-visible{text-decoration-color:var(--bronze-lt);color:#fff}
.sp-aside address{line-height:1.7}
.sp-notfit{margin:26px 0 0;padding:18px 22px;border-left:3px solid var(--bronze);background:#fff;color:var(--ink);font-size:.95rem;line-height:1.6}
.sp-probs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:var(--line-dk)}
.sp-probs li{background:#0A0A0B;padding:26px 28px 30px}
.sp-probs li:last-child:nth-child(odd){grid-column:1/-1}
.sp-probs h3{font-family:var(--serif);font-weight:500;font-size:1.25rem;letter-spacing:-.01em;margin:0 0 10px;color:var(--alabaster)}
.sp-probs p{margin:0;color:rgba(244,242,238,.72);line-height:1.65;font-size:.95rem}
.sp-gh{font-family:var(--serif);font-weight:500;font-size:1.3rem;letter-spacing:-.01em;margin:44px 0 16px}
.sp-gh:first-of-type{margin-top:34px}
.sp-mod-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.sp-mod-grid.soon{grid-template-columns:repeat(3,minmax(0,1fr))}
.sp-mod{display:flex;flex-direction:column;gap:10px;padding:22px 22px 20px;background:#fff;border:1px solid var(--line);border-top:3px solid var(--bronze)}
.sp-mod.soon{background:transparent;border-style:dashed;border-top-style:solid;border-top-color:var(--mute)}
.sp-mod h4{font-family:var(--serif);font-weight:500;font-size:1.1rem;letter-spacing:-.01em;margin:0}
.sp-mod p{margin:0;color:var(--mute);line-height:1.6;font-size:.9rem;flex:1}
.sp-chip{align-self:flex-start;font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;padding:5px 10px;border:1px solid}
.sp-chip.live{color:var(--bronze-ink);border-color:var(--bronze-ink);background:rgba(var(--acc-rgb),.08)}
.sp-chip.soon{color:#5B5B60;border-color:#8A8A90}
.sp-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;counter-reset:s}
.sp-steps li{padding:26px 24px 28px;border:1px solid var(--line);border-top:3px solid var(--bronze);background:#fff}
.sp-steps h3{font-family:var(--serif);font-weight:500;font-size:1.25rem;margin:10px 0 8px;letter-spacing:-.01em}
.sp-steps p{margin:0;color:var(--mute);line-height:1.6;font-size:.95rem}
.sp-pf-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.sp-pf{display:flex;flex-direction:column;gap:10px;padding:26px 24px 24px;border:1px solid var(--line-dk2);background:rgba(255,255,255,.03)}
.sp-pf .g-k{color:var(--bronze-lt);margin:0}
.sp-pf h3{font-family:var(--serif);font-weight:500;font-size:1.4rem;margin:0;color:var(--alabaster);letter-spacing:-.01em}
.sp-pf p{margin:0;color:rgba(244,242,238,.74);line-height:1.6;font-size:.95rem}
.sp-pf .go{margin-top:auto;padding-top:12px;display:inline-flex;gap:10px;align-items:center;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--alabaster);text-decoration:none}
.sp-pf .go:hover,.sp-pf .go:focus-visible{color:var(--bronze-lt)}
.sp-plans{background:#fff}
.sp-plan-card{max-width:640px;padding:32px;border:1px solid var(--line);border-top:3px solid var(--bronze);background:var(--paper)}
.sp-plan-card h3{font-family:var(--serif);font-weight:500;font-size:1.8rem;margin:6px 0 10px;letter-spacing:-.02em}
.sp-plan-card p{margin:0 0 4px;color:var(--mute);line-height:1.6}
.sp-plan-card .cta-row{margin:22px 0 18px}
/* wizard */
.sp-wiz{padding:clamp(24px,3vw,44px)}
.sp-wiz:focus-within{outline:0}
.sp-names{display:none}
.sp-preview{margin:0 0 18px;padding:12px 14px;border:1px dashed var(--bronze-ink);background:rgba(var(--acc-rgb),.06);font-size:.84rem;line-height:1.5;color:var(--ink)}
.sp-preview[hidden]{display:none}
.sp-step{border:0;margin:0;padding:0;min-width:0}
.sp-sh{font-family:var(--serif);font-weight:500;font-size:1.35rem;letter-spacing:-.01em;margin:0 0 18px;outline:0}
.sp-hint{margin:2px 0 0;color:var(--mute);font-size:.84rem;line-height:1.55}
.sp-wiz .fgrid{grid-template-columns:minmax(0,1fr)}
.sp-wiz .field.full{grid-column:1/-1}
.sp-wiz .radio-cards label{min-height:48px;justify-content:center}
.sp-wiz .radio-cards label:has(input[type=checkbox]){flex-direction:row;align-items:center}
.sp-wiz .field.invalid input,.sp-wiz .field.invalid select,.sp-wiz .field.invalid textarea{border-bottom-color:var(--fail)}
.sp-wiz .field.invalid .radio-cards label{border-color:var(--fail)}
.sp-wiz .field input:focus-visible,.sp-wiz .field select:focus-visible,.sp-wiz .field textarea:focus-visible{outline:2px solid var(--bronze-ink);outline-offset:2px}
.sp-wiz .radio-cards label:has(input:focus-visible){outline:2px solid var(--bronze-ink);outline-offset:2px}
.sp-consent{display:flex!important;gap:12px;align-items:flex-start;text-transform:none!important;letter-spacing:0!important;font-size:.9rem!important;color:var(--ink)!important;font-weight:500!important}
.sp-wiz .sp-consent input[type=checkbox]{width:22px;height:22px;flex:0 0 22px;margin:0;padding:0;border:0;-webkit-appearance:checkbox;appearance:auto;accent-color:#1555CC;cursor:pointer}
.sp-sum{margin:14px 0 0;font-size:.9rem;font-weight:600}
.sp-sum[hidden],.sp-done[hidden],.sp-fail[hidden],.sp-wiz form[hidden],.sp-nav [hidden]{display:none}
.sp-nav{display:flex;gap:12px;justify-content:space-between;align-items:center;margin-top:24px}
.sp-nav .btn{min-height:46px}
.sp-nav [data-next],.sp-nav [data-submit]{margin-left:auto}
.sp-ns{margin-top:14px;font-size:.88rem}
.sp-done{outline:0}
.sp-done h3{margin-top:6px}
.sp-done h4{font-family:var(--serif);font-weight:500;font-size:1.1rem;margin:22px 0 8px}
.sp-done-mode{margin:10px 0 0;line-height:1.6}
.sp-recap{margin:18px 0 0;display:grid;gap:0;border-top:1px solid var(--line)}
.sp-recap div{display:grid;grid-template-columns:110px minmax(0,1fr);gap:12px;padding:10px 0;border-bottom:1px solid var(--line);font-size:.9rem}
.sp-recap dt{color:var(--mute);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;padding-top:3px}
.sp-recap dd{margin:0;overflow-wrap:anywhere}
.sp-next{margin:0 0 20px;padding-left:20px;display:grid;gap:6px;color:var(--mute);font-size:.92rem}
.sp-fail{padding:6px 0}
@media(max-width:1280px){.nav-links .has-sub .sub{flex-wrap:wrap;justify-content:center}}
/* v11: the Hospitality dropdown arrow adds ~13px; tighten gaps just above the menu breakpoint so the CTA never clips */
@media (min-width:1281px) and (max-width:1420px){.nav-links{gap:16px}.nav-links a{letter-spacing:.13em}}
@media (max-width:1100px){
 .sp-mod-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .sp-mod-grid.soon,.sp-steps,.sp-pf-grid,.pr-track{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:760px){
 .sp-mod-grid,.sp-mod-grid.soon,.sp-steps,.sp-pf-grid,.pr-track,.sp-probs,.pr-ops-foot{grid-template-columns:minmax(0,1fr)}
 .pr-ops-foot .cta-row{justify-content:flex-start}
 .sp-textlink{margin-left:0}
 .sp-recap div{grid-template-columns:1fr;gap:2px}
 .sp-wiz .radio-cards.g-cols2{grid-template-columns:minmax(0,1fr)}
 .sp-nav .btn{flex:1;justify-content:center}
 .foot-family .fam-txt a{border-left:0;padding-left:0}
}
'''
