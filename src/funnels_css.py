CSS = '''
/* ===== v12 quiz and calculator funnels ===== */
.fn-tools{background:var(--paper)}
.fn-tool-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.fn-tool{display:flex;flex-direction:column;gap:10px;padding:26px 24px 24px;background:#fff;border:1px solid var(--line);border-top:3px solid var(--bronze);text-decoration:none;color:var(--ink);min-height:100%}
.fn-tool:hover,.fn-tool:focus-visible{border-color:var(--bronze);transform:translateY(-2px)}
.fn-tool .g-k{color:var(--bronze-ink);margin:0}
.fn-tool h3{font-family:var(--serif);font-weight:500;font-size:1.28rem;letter-spacing:-.01em;margin:0}
.fn-tool p{margin:0;color:var(--mute);line-height:1.6;font-size:.94rem;flex:1}
.fn-tool .go{display:inline-flex;align-items:center;gap:10px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;margin-top:8px}
.fn-audit,.fn-calc,.fn-slh{scroll-margin-top:96px}
.fn-card{background:var(--paper);border:1px solid var(--line);padding:clamp(24px,3vw,44px)}
.fn-card h3{font-family:var(--serif);font-weight:600;font-size:1.55rem;line-height:1.15;margin:0 0 6px}
.fn-card .sub{color:var(--mute);font-size:.92rem;margin:0 0 22px}
.fn-step{border:0;margin:0;padding:0;min-width:0}
.fn-step[hidden]{display:none}
.fn-sh{font-family:var(--serif);font-weight:500;font-size:1.28rem;letter-spacing:-.01em;margin:0 0 16px;outline:0}
.fn-card .radio-cards{grid-template-columns:repeat(2,minmax(0,1fr))}
.fn-card .radio-cards.fn-3{grid-template-columns:repeat(3,minmax(0,1fr))}
.fn-nav{display:flex;gap:12px;justify-content:space-between;align-items:center;margin-top:22px;flex-wrap:wrap}
.fn-nav [hidden],.fn-card [hidden],.fn-step[hidden],.fn-done[hidden],.fn-sum[hidden],.fn-mode[hidden],.fn-slh-out[hidden],.fn-fail[hidden]{display:none!important}
.fn-nav .btn{min-height:46px}
.fn-nav [data-next],.fn-nav [data-submit]{margin-left:auto}
.fn-sum{margin:14px 0 0;font-size:.9rem;font-weight:600}
.fn-sum[hidden],.fn-done[hidden],.fn-fail[hidden],.fn-card form[hidden]{display:none}
.fn-done{outline:0}
.fn-done h3{margin-top:6px}
.fn-kpis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:18px 0}
.fn-kpi{padding:16px 16px 14px;border:1px solid var(--line);background:#fff}
.fn-kpi span{display:block;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--mute)}
.fn-kpi b{display:block;font-family:var(--serif);font-weight:500;font-size:1.35rem;margin-top:6px;letter-spacing:-.02em}
.fn-recap{margin:16px 0 0;display:grid;gap:0;border-top:1px solid var(--line)}
.fn-recap div{display:grid;grid-template-columns:140px minmax(0,1fr);gap:12px;padding:10px 0;border-bottom:1px solid var(--line);font-size:.9rem}
.fn-recap dt{color:var(--mute);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;padding-top:3px}
.fn-recap dd{margin:0}
.fn-note{margin:14px 0 0;font-size:.84rem;color:var(--mute);line-height:1.55}
.fn-mode{margin:0 0 16px;padding:12px 14px;border:1px dashed var(--bronze-ink);background:rgba(var(--acc-rgb),.06);font-size:.84rem;line-height:1.5}
.fn-split{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(280px,.85fr);gap:clamp(28px,4vw,56px);align-items:start}
.fn-aside{padding:26px 24px;border:1px solid var(--line);background:#fff;border-top:3px solid var(--bronze)}
.fn-aside h3{font-family:var(--serif);font-weight:500;font-size:1.25rem;margin:8px 0 10px}
.fn-aside p,.fn-aside li{color:var(--mute);font-size:.92rem;line-height:1.6}
.fn-aside ul{margin:10px 0 0;padding:0 0 0 18px}
.fn-slh-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:8px}
.fn-slh-card{display:flex;flex-direction:column;gap:8px;padding:22px;border:1px solid var(--line);background:#fff;text-align:left;cursor:pointer;color:inherit;font:inherit}
.fn-slh-card[aria-pressed="true"]{border-color:var(--bronze-ink);background:rgba(var(--acc-rgb),.08)}
.fn-slh-card b{font-family:var(--serif);font-weight:500;font-size:1.2rem}
.fn-slh-card span{color:var(--mute);font-size:.9rem;line-height:1.5}
.fn-slh-out{margin-top:22px;padding:22px 24px;border:1px solid var(--line);background:var(--paper)}
.fn-slh-out[hidden]{display:none}
.fn-slh-form{margin-top:22px;padding-top:18px;border-top:1px solid var(--line)}
.fn-slh-form .g-k{margin:0 0 14px}
.fn-slh-form .btn{margin-top:16px}
.fn-slh-status{margin:12px 0 0;font-size:.9rem;line-height:1.5}
.fn-pre{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;padding:22px 24px;border:1px solid var(--line);background:#fff;border-left:3px solid var(--bronze)}
.fn-pre p{margin:0;max-width:62ch}
.fn-live{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(240px,.8fr);gap:22px;align-items:center;padding:24px 26px;background:var(--obsidian);color:var(--alabaster);border-top:3px solid var(--bronze)}
.fn-live p{margin:8px 0 0;color:rgba(244,242,238,.74)}
.fn-live .g-k{color:var(--bronze-lt)}
.fn-range{width:100%}
@media(max-width:860px){
 .fn-slh,.fn-audit,.fn-calc{padding-bottom:120px}
 .fn-slh-form{padding-bottom:28px}
 .fn-card input,.fn-slh-form input,.fn-slh-form select{font-size:16px}
}
@media(max-width:980px){
 .fn-tool-grid,.fn-slh-grid,.fn-kpis,.fn-split,.fn-live{grid-template-columns:minmax(0,1fr)}
 .fn-card .radio-cards,.fn-card .radio-cards.fn-3{grid-template-columns:minmax(0,1fr)}
 .fn-recap div{grid-template-columns:1fr;gap:2px}
}
'''
