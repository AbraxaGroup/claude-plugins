# Laytime statement page

The full statement page, published as an artifact or written to a file. It renders itself from the JSON in its `<script type="application/json" id="data">` block, which holds the sample voyage from `sample-data.json`.

To use it, copy the HTML inside the fence below and replace only the contents of that data block, as SKILL.md describes. Change nothing else.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Laytime statement</title>
<style>
:root{
  --background:oklch(0.9849 0.0029 264.5421);--foreground:oklch(0.2336 0.0348 278.4763);
  --card:oklch(1 0 0);--muted:oklch(0.9580 0.0070 268.5471);--muted-foreground:oklch(0.5206 0.0462 277.0439);
  --secondary:oklch(0.9683 0.0069 247.8956);--border:oklch(0.9200 0.0124 276.0880);
  --primary:oklch(0.511 0.086 186.4);--primary-foreground:oklch(0.986 0.007 247.9);--ring:oklch(0.5 0.17 255.9);
  --success:oklch(0.5109 0.0861 186.39);--warning:oklch(0.72 0.14 75);--destructive:oklch(0.5143 0.1978 16.9350);
  --radius:10px;--radius-md:8px;--radius-lg:14px;--bw:0.5px;
  --shadow-xs:0 2px 10px 0 hsl(0 0% 0% / .05);--shadow-sm:0 2px 10px 0 hsl(0 0% 0% / .10),0 1px 2px -1px hsl(0 0% 0% / .10);
  --shadow-lg:0 24px 50px -24px hsl(200 40% 15% / .35);
  --font-sans:'Geist Variable','Geist',system-ui,-apple-system,'Segoe UI',sans-serif;--font-mono:'Geist Mono Variable','Geist Mono',ui-monospace,Menlo,monospace;
  --ease:cubic-bezier(.2,.8,.2,1);
}
@media (prefers-color-scheme:dark){:root{
  --background:oklch(0.2144 0.0109 242.2662);--foreground:oklch(0.8520 0.0146 238.0433);
  --card:oklch(0.2416 0.0153 256.8075);--muted:oklch(0.2621 0.0174 255.6766);--muted-foreground:oklch(0.6500 0.0102 242.9171);
  --secondary:oklch(0.2780 0.0155 252.3759);--border:oklch(0.3005 0.0169 244.7973);
  --primary:oklch(0.437 0.071 188.2);--primary-foreground:oklch(0.93 0.029 248.1);--ring:oklch(0.556 0.191 256.1);
  --success:oklch(0.6002 0.1038 184.7);--warning:oklch(0.78 0.13 78);--destructive:oklch(0.6543 0.1972 23.4192);
  --shadow-lg:0 24px 50px -24px hsl(0 0% 0% / .6);
}}
:root{
  --ok:var(--success);--ok-bg:color-mix(in srgb,var(--success) 12%,var(--card));
  --warn:var(--warning);--warn-bg:color-mix(in srgb,var(--warning) 14%,var(--card));
  --bad:var(--destructive);--bad-bg:color-mix(in srgb,var(--destructive) 10%,var(--card));
  --ink:var(--foreground);--ink2:var(--muted-foreground);--line:var(--border);
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--background);color:var(--ink);font:14px/1.5 var(--font-sans);-webkit-font-smoothing:antialiased}
button{font:inherit;color:inherit;cursor:pointer}
:focus-visible{outline:2px solid var(--ring);outline-offset:2px;border-radius:6px}
.mono{font-family:var(--font-mono);font-variant-numeric:tabular-nums}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

.shell{max-width:none;margin:0;padding:16px 16px 32px}
.demo{display:flex;gap:10px;align-items:flex-start;background:var(--warn-bg);border:var(--bw) solid color-mix(in srgb,var(--warn) 40%,var(--line));color:var(--ink);border-radius:var(--radius);padding:10px 14px;margin-bottom:14px;font-size:13px}
.demo b{font-weight:600}
.demo svg{flex:none;margin-top:2px;color:var(--warn)}

.steps{display:flex;align-items:center;gap:6px;margin-bottom:14px;flex-wrap:wrap}
.step{display:flex;align-items:center;gap:10px;border:var(--bw) solid var(--line);background:var(--card);border-radius:999px;padding:6px 14px 6px 6px;box-shadow:var(--shadow-xs);color:var(--ink2);font-weight:500;transition:border-color .2s,color .2s}
.step i{display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--muted);font-style:normal;font-size:12px;font-weight:600;font-family:var(--font-mono)}
.step.on{border-color:var(--primary);color:var(--ink)}
.step.on i{background:var(--primary);color:var(--primary-foreground)}
.step.done i{background:var(--ok-bg);color:var(--ok)}
.steps .sep{width:18px;height:1px;background:var(--line)}
.status{margin-left:auto;display:flex;align-items:center;gap:8px;font-size:13px;color:var(--ink2)}
.status svg{color:var(--ok)}

/* app frame */
.app{background:var(--card);border:var(--bw) solid var(--line);border-radius:18px;box-shadow:var(--shadow-lg);overflow:hidden}
.bar{display:flex;align-items:center;gap:12px;padding:12px 18px;border-bottom:var(--bw) solid var(--line);background:color-mix(in srgb,var(--muted) 45%,var(--card))}
.brand{display:flex;align-items:center;gap:8px;font-weight:600;letter-spacing:-.01em}
.brand .mk{width:22px;height:22px;border-radius:6px;background:var(--primary);display:grid;place-items:center;color:var(--primary-foreground)}
.crumb{display:flex;align-items:center;gap:8px;color:var(--ink2);flex:1;min-width:0;white-space:nowrap}
.crumb b{color:var(--ink);font-weight:500}
.crumb .s{opacity:.5}
.bar .av{margin-left:auto;width:28px;height:28px;border-radius:50%;background:var(--foreground);color:var(--background);display:grid;place-items:center;font-size:12px;font-weight:600}
.body{padding:18px}
.screen{display:none;animation:in .35s var(--ease)}
.screen.on{display:block}
@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.screen{animation:none}}

.hd{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;margin-bottom:16px;flex-wrap:wrap}
.hd h1{margin:0;font-size:22px;font-weight:600;letter-spacing:-.015em;line-height:1.25}
.hd h1 .dash{color:var(--ink2);font-weight:400;margin:0 6px}
.hd .sub{margin-top:4px;color:var(--ink2);font-size:13px}
.total{display:flex;align-items:center;gap:18px;border:var(--bw) solid var(--line);border-radius:var(--radius-lg);padding:10px 16px;background:var(--card)}
.total .l{font-weight:600;font-size:14px}
.total .l small{display:block;font-weight:400;color:var(--ink2);font-size:12px}
.total .v{font-family:var(--font-mono);font-weight:600;font-size:18px;white-space:nowrap}
.v.bad,.bad-t{color:var(--bad)}.v.ok,.ok-t{color:var(--ok)}.warn-t{color:color-mix(in srgb,var(--warn) 75%,var(--ink))}

.grid{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:14px;align-items:start}
.card{background:var(--card);border:var(--bw) solid var(--line);border-radius:var(--radius-lg);padding:14px 16px}
.card h3{margin:0;font-size:15px;font-weight:600}
.ch{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:10px}
.ch small{color:var(--ink2);font-size:12px}
.kv{display:flex;justify-content:space-between;gap:16px;padding:8px 0;border-top:var(--bw) solid var(--line)}
.kv:first-of-type{border-top:0}
.kv .k{color:var(--ink2)}
.kv .v{font-family:var(--font-mono);text-align:right;white-space:nowrap}
.kv.strong .k{color:var(--ink);font-weight:600}

.pill{display:inline-flex;align-items:center;gap:6px;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:500;background:var(--muted);color:var(--ink2);white-space:nowrap}
.pill i{width:7px;height:7px;border-radius:50%;background:currentColor}
.pill.ok{background:var(--ok-bg);color:var(--ok)}.pill.warn{background:var(--warn-bg);color:color-mix(in srgb,var(--warn) 75%,var(--ink))}.pill.bad{background:var(--bad-bg);color:var(--bad)}
.tag{display:inline-block;font-size:11.5px;font-weight:500;padding:1px 8px;border-radius:6px;background:var(--muted);color:var(--ink2);white-space:nowrap}
.tag.ok{background:var(--ok-bg);color:var(--ok)}.tag.warn{background:var(--warn-bg);color:color-mix(in srgb,var(--warn) 75%,var(--ink))}.tag.bad{background:var(--bad-bg);color:var(--bad)}
.tag.demo{background:transparent;border:1px dashed color-mix(in srgb,var(--warn) 60%,var(--line));color:color-mix(in srgb,var(--warn) 75%,var(--ink))}

.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:32px;padding:0 12px;font-size:14px;border-radius:var(--radius-md);border:var(--bw) solid var(--line);background:var(--card);font-weight:500;box-shadow:var(--shadow-xs)}
.btn.pri{background:var(--primary);border-color:var(--primary);color:var(--primary-foreground)}
.btn:hover{border-color:color-mix(in srgb,var(--primary) 40%,var(--line))}
.actions{display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end;margin-top:14px}
.hint{font-size:12px;color:var(--ink2);margin-top:8px;text-align:right}

table.t{width:100%;border-collapse:collapse}
.t th{text-align:left;font-weight:500;font-size:12px;color:var(--ink2);padding:8px 12px;border-bottom:var(--bw) solid var(--line);white-space:nowrap}
.t td{padding:10px 12px;border-bottom:var(--bw) solid var(--line);vertical-align:middle}
.t tr:last-child td{border-bottom:0}
.t .r{text-align:right}
.t tr.click{cursor:pointer}
.t tr.click:hover td{background:color-mix(in srgb,var(--primary) 5%,var(--card))}
.t tr.new td{background:color-mix(in srgb,var(--primary) 7%,var(--card))}
.tw{border:var(--bw) solid var(--line);border-radius:var(--radius-lg);overflow:auto}

.toast{display:flex;align-items:center;gap:10px;margin:14px auto 0;width:max-content;max-width:100%;background:var(--foreground);color:var(--background);border-radius:999px;padding:9px 16px;font-size:13px;box-shadow:var(--shadow-sm)}
.toast svg{color:var(--success);flex:none}

.ic{width:16px;height:16px;flex:none;vertical-align:-3px}
.src{display:inline-flex;align-items:center;gap:6px;font-size:12px;color:var(--ink2);border:var(--bw) solid var(--line);border-radius:6px;padding:1px 7px;background:var(--secondary);white-space:nowrap}
.src b{font-family:var(--font-mono);font-size:10.5px;font-weight:600;color:var(--ink)}
.note{font-size:12px;color:var(--ink2)}
.foot{margin-top:14px;font-size:12px;color:var(--ink2);display:flex;flex-wrap:wrap;gap:6px 16px;justify-content:space-between}

@media (max-width:820px){
  .grid{grid-template-columns:1fr}
  .shell{padding:10px 10px 24px}
  .body{padding:14px}
  .steps .sep{display:none}
  .status{margin-left:0;width:100%}
  .hd h1{font-size:19px}
  .total{width:100%;justify-content:space-between}
  .hide-m{display:none}
}

.brand .wm{display:block;height:18px;width:auto;color:var(--ink)}

.hd.hdg{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:14px;align-items:center}
.hd.hdg .total{width:100%;box-sizing:border-box;justify-content:space-between}
@media (max-width:820px){.hd.hdg{grid-template-columns:1fr}}

.crumb .cl{all:unset;cursor:pointer;color:var(--ink2);border-radius:6px;padding:2px 4px;margin:0 -4px;display:inline-flex;align-items:center;gap:4px}
.crumb .cl:hover{color:var(--ink);background:var(--muted)}
.crumb .cl:focus-visible{outline:2px solid var(--primary);outline-offset:1px}
.crumb .cl svg{width:14px;height:14px}
.crumb .sw{color:var(--ink);font-weight:500}
.swm{position:absolute;z-index:8;min-width:300px;max-width:min(380px,calc(100vw - 32px));background:var(--card);border:var(--bw) solid var(--line);border-radius:12px;box-shadow:0 2px 10px 0 hsl(0 0% 0% / .10),0 8px 24px -4px hsl(0 0% 0% / .16);padding:6px;animation:pi .15s var(--ease)}
.swm small.h{display:block;padding:6px 10px 4px;color:var(--ink2);font-size:12px}
.swm button{all:unset;box-sizing:border-box;cursor:pointer;width:100%;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px;align-items:center;padding:8px 10px;border-radius:8px}
.swm button:hover,.swm button:focus-visible{background:var(--muted)}
.swm button b{font-weight:500;display:block;overflow:hidden;text-overflow:ellipsis}.swm button small{color:var(--ink2);font-size:12px}
.swm button .m{font-family:var(--font-mono);font-size:12.5px;white-space:nowrap}
.swm button[aria-current=true]{background:color-mix(in srgb,var(--primary) 8%,var(--card))}
.swm hr{border:0;border-top:var(--bw) solid var(--line);margin:6px 0}
.swm .all{color:var(--primary);font-weight:500;grid-template-columns:1fr}
.app{position:relative}

/* card elevation, as in the Laytime app (shadow-xs) */
:root{--shadow-xs:0px 2px 10px 0px hsl(0 0% 0% / .05)}
@media (prefers-color-scheme:dark){:root{--shadow-xs:0 1px 3px 0px hsl(0 0% 0% / .25)}}
.app .body{background:var(--background)}
.card,.total,.tw,.pt,.kpi{box-shadow:var(--shadow-xs);background:var(--card)}
.tw{background:var(--card)}

</style>
<script type="application/json" id="data">{"vessel":"MV Aurora Bay","currency":"USD","result":{"type":"Demurrage","amount":"48,912.50"},"allowed":"80 h 00 min","used":"134 h 36 min","note":"Laytime is non-reversible.","ports":[{"name":"Constanța","type":"loading","timeline":[{"label":"NOR accepted","time":"3 Nov 2026 06:30"},{"label":"Laytime commenced","time":"3 Nov 2026 12:30"},{"label":"Laytime expired, demurrage from","time":"7 Nov 2026 08:00","kind":"dem"},{"label":"Laytime completed","time":"10 Nov 2026 22:40"}],"calc":[{"k":"Laytime allowed","v":"80 h 00 min"},{"k":"Laytime used","v":"134 h 36 min"},{"k":"Time on demurrage","v":"54 h 36 min"},{"k":"Demurrage","v":"USD 48,912.50","tone":"bad","strong":true}],"periods":[{"from":"4 Nov 2026 15:00","to":"4 Nov 2026 21:30","how":"not counted","reason":"Rain"},{"from":"8 Nov 2026 12:00","to":"10 Nov 2026 08:00","how":"not counted","reason":"Weekend"},{"from":"3 Nov 2026 14:05","to":"3 Nov 2026 16:25","how":"counted at half","reason":"Shifting to berth"}]}],"openPoints":[{"question":"Shifting to berth on 3 Nov: count in full or at half?","answer":"At half, as cl. 25 says."},{"question":"NOR tendered before free pratique: valid from tender or from pratique?","answer":"From tender, the user's reading of cl. 6."}],"sources":["CP_GENCON_1994.pdf","SOF_Constanta.pdf"],"footer":"Sample voyage. Documents read by Claude. Calculated by Laytime.com. Not saved to your account."}
</script>
</head>
<body>
<style>
#s0 tr.loading td{opacity:.5}#s0 tr.loading td:first-child::after{content:' Loading…';color:var(--ink2);font-family:var(--font-sans);font-size:12px}
#s0,#s1{position:relative}
.scrim{position:absolute;inset:-8px;z-index:5;background:color-mix(in srgb,var(--card) 35%,transparent);backdrop-filter:blur(3px);-webkit-backdrop-filter:blur(3px);border-radius:var(--radius-lg);animation:fi .15s var(--ease)}
.pop{position:absolute;right:0;z-index:6;width:min(460px,100%);background:var(--card);border:var(--bw) solid var(--line);border-radius:var(--radius-lg);box-shadow:0 2px 10px 0 hsl(0 0% 0% / .10),0 8px 24px -4px hsl(0 0% 0% / .16);animation:pi .18s var(--ease)}
.pop .ex-h{display:flex;align-items:center;gap:10px;padding:14px 16px;border-bottom:var(--bw) solid var(--line);margin:0}
.pop .ex-h b{flex:1;font-size:15px}
.pop .pb{padding:14px 16px}
.pop .pf{display:flex;justify-content:space-between;align-items:center;padding:10px 16px;border-top:var(--bw) solid var(--line)}
.pop .pf button{all:unset;cursor:pointer;font-size:13px;font-weight:500;color:var(--primary);padding:4px 2px}
.pop .pf button[disabled]{color:var(--ink2);opacity:.5;cursor:default}
.pop .x{all:unset;cursor:pointer;width:26px;height:26px;display:grid;place-items:center;border-radius:7px;color:var(--ink2)}.pop .x:hover{background:var(--muted)}
.tl li.sel{background:color-mix(in srgb,var(--primary) 7%,var(--card));border-radius:8px}
@keyframes fi{from{opacity:0}}@keyframes pi{from{opacity:0;transform:translateY(6px) scale(.98)}}
@media (prefers-reduced-motion:reduce){.scrim,.pop{animation:none}}
@media (max-width:820px){.pop{left:0;right:0;width:auto}}
.kv.strong .v{font-weight:600}
.exc{margin-top:14px}
.exc .ch button{height:30px;padding:0 12px;font-size:13px}
.xr{border-top:var(--bw) solid var(--line)}
.xr>button{all:unset;box-sizing:border-box;cursor:pointer;width:100%;display:grid;grid-template-columns:28px minmax(0,1fr) auto 64px;gap:12px;align-items:center;padding:10px 0}
.xr>button:focus-visible{outline:2px solid var(--primary);outline-offset:2px;border-radius:8px}
.xr .chev{width:26px;height:26px;border-radius:7px;background:var(--muted);display:grid;place-items:center;transition:transform .15s}
.xr .chev svg{width:14px;height:14px}
.xr[data-open] .chev{transform:rotate(90deg)}
.xr .nm b{display:block;font-weight:500}.xr .nm small{color:var(--ink2);font-size:12.5px}
.xr .du{font-family:var(--font-mono);font-weight:600;white-space:nowrap}
.xr .pc{justify-self:end;font-family:var(--font-mono);font-size:12px;border-radius:6px;padding:2px 7px;background:color-mix(in srgb,var(--success) 12%,var(--card));color:var(--success)}
.xr .pc.half{background:color-mix(in srgb,var(--warning) 16%,var(--card));color:color-mix(in srgb,var(--warning) 60%,var(--destructive))}
.xr ul{list-style:none;margin:0 0 10px 40px;padding:0;font-size:13px}
.xr li{display:flex;justify-content:space-between;gap:12px;padding:4px 76px 4px 0;color:var(--ink2)}
.xr li span:last-child{font-family:var(--font-mono);color:var(--ink)}
.xt{display:grid;grid-template-columns:minmax(0,1fr) auto 64px;gap:12px;align-items:center;padding:12px 0 2px;border-top:var(--bw) solid var(--line);font-weight:600}
.xt .du{font-family:var(--font-mono)}.xt small{justify-self:end;font-weight:400;color:var(--ink2);font-size:12.5px}
@media (max-width:820px){.hd.hdg{grid-template-columns:1fr}.xr>button{grid-template-columns:28px minmax(0,1fr) auto}.xr .pc{display:none}.xr li{padding-right:0}}
.lh{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:0 0 10px}.lh h2{margin:0;font-size:16px;font-weight:600}.lh small{color:var(--ink2);font-size:12.5px}
.srcline{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;padding:10px 14px;border:var(--bw) solid var(--line);border-radius:var(--radius-lg);margin-bottom:14px;background:color-mix(in srgb,var(--muted) 35%,var(--card))}
.srcline .who{display:flex;align-items:center;gap:8px;min-width:0}
.srcline .who svg{color:var(--primary)}
.srcline .who span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.srcline .files{display:flex;flex-wrap:wrap;gap:6px;margin-left:auto}
.tl{list-style:none;margin:0;padding:0;position:relative}
.tl li{position:relative;display:grid;grid-template-columns:22px minmax(0,1fr) auto;gap:10px;align-items:center;padding:8px 6px;border-radius:10px}
.tl li::before{content:"";position:absolute;left:16px;top:0;bottom:0;width:2px;background:var(--line)}
.tl li:first-child::before{top:50%}.tl li:last-child::before{bottom:50%}
.tl .dot{position:relative;z-index:1;width:14px;height:14px;border-radius:50%;border:2px solid var(--primary);background:var(--card);margin-left:3px}
.tl li.valid .dot{background:var(--primary)}
.tl li.ex .dot{border-color:var(--warn)}
.tl li.dem .dot{border-color:var(--bad);background:var(--bad)}
.tl .lb{min-width:0}
.tl .lb b{font-weight:500}
.tl .lb .tag{margin-left:8px}
.tl .lb small{display:block;color:var(--ink2);font-size:12px}
.tl .tm{font-family:var(--font-mono);font-size:13px;text-align:right;white-space:nowrap}
.tl .tm.ex{color:var(--ok)}
.tl li.has{cursor:pointer}
.tl li.has:hover{background:color-mix(in srgb,var(--primary) 5%,var(--card))}
.tl li.sel{background:color-mix(in srgb,var(--primary) 9%,var(--card))}
.tl li.has{cursor:pointer;border-radius:8px}.tl li.has:hover{background:color-mix(in srgb,var(--primary) 5%,var(--card))}.tl li.has:focus-visible{outline:2px solid var(--primary);outline-offset:2px}
.ports{display:flex;gap:6px;margin:-4px 0 14px;flex-wrap:wrap}
.ports button{border:var(--bw) solid var(--line);background:var(--card);border-radius:999px;padding:4px 12px;font-size:13px;color:var(--ink2)}
.ports button.on{border-color:var(--primary);color:var(--ink);background:color-mix(in srgb,var(--primary) 8%,var(--card))}
.needs .q{padding:8px 0;border-top:var(--bw) solid var(--line)}
.needs .q:first-of-type{border-top:0}
.needs .q b{display:block;font-weight:500}
.needs .q span{color:var(--ink2);font-size:13px}
.explain{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.35fr);gap:14px}
.ex-h{display:flex;align-items:center;gap:10px;margin-bottom:12px}
.ex-h .okb{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:var(--ok-bg);color:var(--ok)}
.ex-h .okb.bad{background:var(--bad-bg);color:var(--bad)}
.ex-h b{font-size:16px;font-weight:600}
.strip{display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;padding:10px 12px;background:color-mix(in srgb,var(--muted) 50%,var(--card));border-radius:var(--radius);margin-bottom:12px}
.strip b{display:block;font-family:var(--font-mono);font-weight:600}
.strip small{color:var(--ink2);font-size:12px}
.strip .ln{position:relative;height:2px;background:var(--line)}
.strip .ln i{position:absolute;inset:0;background:var(--primary)}
.strip .ln span{position:absolute;left:50%;top:-22px;transform:translateX(-50%);font-size:12px;color:var(--ink2);white-space:nowrap}
.strip .e{text-align:right}
.chk{display:grid;grid-template-columns:22px minmax(0,1fr) auto;gap:10px;align-items:start;padding:9px 0;border-top:var(--bw) solid var(--line)}
.chk:first-of-type{border-top:0}
.chk .c{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;background:var(--ok-bg);color:var(--ok)}
.chk .c.no{background:var(--bad-bg);color:var(--bad)}
.chk .c .ic{width:13px;height:13px}
.chk small{display:block;color:var(--ink2);font-size:12px}
.quote{margin-top:12px;padding:12px 14px;border-left:3px solid var(--primary);background:color-mix(in srgb,var(--primary) 5%,var(--card));border-radius:0 var(--radius) var(--radius) 0;font-size:14px}
.quote mark{background:color-mix(in srgb,var(--primary) 22%,transparent);color:inherit;border-radius:3px;padding:0 2px}
.quote small{display:block;margin-top:6px;color:var(--ink2);font-size:12px}
@media (max-width:820px){.explain{grid-template-columns:1fr}.srcline .files{margin-left:0}}
</style>
<main class="shell">
  <div class="app">
    <div id="bar"></div>
    <div class="body">
      <section class="screen on" id="s1"></section>
    </div>
  </div>
  <div class="foot" id="foot"></div>
</main>
<script>
const D=JSON.parse(document.getElementById('data').textContent);
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const WM='<svg viewBox="0 0 187 32" height="18" class="wm" role="img" aria-label="Laytime.com" xmlns="http://www.w3.org/2000/svg"><path stroke="currentColor" stroke-width="1" d="M168.6 23.5H167.2V11.2H168.6V13.7C169.1 12.2 170.9 10.9 173 10.9C175.2 10.9 176.5 11.9 177 13.9C177.5 12.3 179.1 10.9 181.5 10.9C183.1 10.9 184.2 11.5 185 12.5C185.5 13.2 185.8 14.4 185.8 16.3V23.5H184.3V16.5C184.3 14.9 184 13.8 183.5 13.3C183 12.7 182.3 12.3 181.1 12.3C179.6 12.3 178.4 13.2 177.9 14C177.5 14.8 177.2 15.7 177.2 16.9V23.5H175.7V16.4C175.7 14.8 175.4 13.7 174.9 13.2C174.4 12.7 173.8 12.3 172.5 12.3C171 12.3 169.8 13.3 169.3 14.1C168.8 14.9 168.6 15.9 168.6 17.1V23.5Z" fill="currentColor"/><path stroke="currentColor" stroke-width="1" d="M163.7 17.4C163.7 21.4 161 23.8 157.7 23.8C154 23.8 151.5 21.4 151.5 17.4C151.5 13.4 154.4 10.9 157.8 10.9C161.1 10.9 163.7 13.3 163.7 17.4ZM162.2 17.4C162.2 14 160.1 12.3 157.7 12.3C155.3 12.3 153.1 13.9 153.1 17.3C153.1 20.7 155.2 22.4 157.7 22.4C160 22.4 162.2 20.7 162.2 17.4Z" fill="currentColor"/><path stroke="currentColor" stroke-width="1" d="M149.3 19.4C148.9 22 146.8 23.8 143.7 23.8C140.1 23.8 137.6 21.4 137.6 17.3C137.6 13.3 140.3 10.9 143.8 10.9C147 10.9 148.9 12.8 149.2 15.5L147.7 15.7C147.5 14.2 146.5 12.3 143.7 12.3C141.3 12.3 139.2 13.9 139.2 17.3C139.2 21.2 141.7 22.4 143.8 22.4C146 22.4 147.6 21 147.8 19.2L149.3 19.4Z" fill="currentColor"/><path stroke="currentColor" stroke-width="1" d="M130.3 19.8C129.7 22.2 127.6 23.8 124.6 23.8C120.8 23.8 118.6 21.3 118.6 17.3C118.6 13.4 121.2 10.9 124.5 10.9C128.2 10.9 130.3 13.2 130.3 17.7H120.2C120.2 21.5 122.8 22.5 124.7 22.5C126.9 22.5 128.4 21.2 128.8 19.5L130.3 19.8ZM120.2 16.5H128.7C128.5 14.2 127.4 12.3 124.5 12.3C122.3 12.3 120.4 13.7 120.2 16.5Z" fill="currentColor"/><path stroke="currentColor" stroke-width="1" d="M98.1 23.5H96.7V11.2H98.1V13.7C98.6 12.2 100.4 10.9 102.5 10.9C104.6 10.9 106 11.9 106.5 13.9C107 12.3 108.6 10.9 111 10.9C112.6 10.9 113.7 11.5 114.4 12.5C115 13.2 115.2 14.4 115.2 16.3V23.5H113.7V16.5C113.7 14.9 113.4 13.8 113 13.3C112.5 12.7 111.8 12.3 110.5 12.3C109.1 12.3 107.9 13.2 107.4 14C106.9 14.8 106.7 15.7 106.7 16.9V23.5H105.2V16.4C105.2 14.8 104.9 13.7 104.4 13.2C103.9 12.7 103.3 12.3 102 12.3C100.5 12.3 99.3 13.3 98.8 14.1C98.3 14.9 98.1 15.9 98.1 17.1V23.5Z" fill="currentColor"/><path d="M92.7 10.7V24H90.2V10.7H92.7ZM91.2 23H91.7V11.7H91.2V23ZM91.5 6.7C92.2 6.7 92.8 7.2 92.8 8C92.8 8.7 92.2 9.3 91.5 9.3H91.4C90.7 9.3 90.1 8.7 90.1 8C90.1 7.2 90.7 6.7 91.4 6.7H91.5Z" fill="currentColor"/><path stroke="currentColor" stroke-width="1" d="M88.3 23.4C87.7 23.7 86.9 23.8 86 23.8C84.8 23.8 83.7 23.3 83.3 22.1C83.2 21.4 83.1 20.6 83.1 19.6V12.5H81.2V11.2H83.1V7.9H84.6V11.2H87.8V12.5H84.6V19.5C84.6 20.4 84.7 21.1 84.8 21.5C85 22.1 85.4 22.5 86.4 22.5C87 22.5 87.6 22.3 87.9 22.2L88.3 23.4Z" fill="currentColor"/><path stroke="currentColor" stroke-width="1" d="M68.4 27.8L68.7 26.4C69 26.6 69.7 26.7 70 26.7C70.8 26.7 71.4 26.4 71.7 25.9C72 25.5 72.5 24.6 72.8 23.8L73.1 23.1L67.9 11.2H69.6C73.1 19.3 73.5 20.3 74 21.5C74.4 20.2 74.9 18.9 78 11.2H79.6L74.8 23C74.5 23.9 74 25.2 73.3 26.3C72.4 27.7 71.3 28 70 28C69.4 28 68.7 27.9 68.4 27.8Z" fill="currentColor"/><path stroke="currentColor" stroke-width="1" d="M67.5 23.5C67.2 23.6 66.6 23.7 66.3 23.7C64.7 23.7 64.2 22.8 64.1 21.5C63.4 23.1 61.5 23.8 59.7 23.8C56.9 23.8 55.3 22.4 55.3 20.2C55.3 18.9 55.9 18 56.9 17.4C58 16.8 59.7 16.5 62.6 16.5H64.1V16C64.1 15.1 64 14.2 63.8 13.8C63.5 13.2 62.8 12.3 60.9 12.3C59.2 12.3 57.4 12.6 57.3 15.4L55.8 15.3C55.8 12.5 57.6 10.9 61 10.9C63.4 10.9 64.8 11.7 65.3 13.4C65.5 14.2 65.5 15.1 65.5 16.1V20.4C65.5 21 65.6 21.5 65.7 21.8C65.9 22.2 66.2 22.4 66.6 22.4C66.9 22.4 67.2 22.3 67.4 22.3L67.5 23.5ZM64.1 17.7H62.6C60.6 17.7 59.2 17.9 58.3 18.2C57.4 18.5 56.8 19.2 56.8 20.1C56.8 21.9 58.4 22.5 60 22.5C62 22.5 63.2 21.5 63.7 20.8C64 20.2 64.1 19.4 64.1 19V17.7Z" fill="currentColor"/><path stroke="currentColor" stroke-width="1" d="M53.2 23.5H43.2V6.5H44.7V22H53.2V23.5Z" fill="currentColor"/><path d="M21.1 20C22.7 19.1 23.7 17.4 23.7 15.6V10.9L27.6 8.5C28.1 8.3 28.5 8.2 29.1 8.2C30.4 8.2 30.5 9.6 30.5 10.1V20C30.5 21.6 29.7 23 28.2 23.9L26 25.2C24.6 26 22.9 26 21.4 25.2L16.2 22C17.1 22 18 21.7 18.9 21.3L21.1 20ZM10.2 9.2L16.5 12.8C17.3 13.3 18.2 13.3 19.1 12.8L27.4 7.9C27.9 7.6 28.5 7.5 29.1 7.5C29.3 7.5 29.4 7.5 29.7 7.6L22.6 3.4C21.8 3 20.8 3 20 3.5L10.2 9.2Z" fill="#0F766E"/><path d="M9 1.2C8.8 1.4 4.9 3.6 2.8 4.8C2 5.3 1.5 6.1 1.5 7.1V19.9C1.5 21.8 2.5 23.6 4.1 24.5L13.7 30C15.4 31 17.3 31 19 30L25.9 26C24.3 26.7 22.6 26.6 21.1 25.8L13.9 21.3L13.7 21.3L11.5 20C9.9 19.1 9 17.4 9 15.6V1.2H9Z" fill="#0F766E"/><path d="M92.2 23.5H90.7V11.2H92.2V23.5Z" fill="currentColor"/><circle cx="134" cy="22" r="2" fill="#0F766E" stroke="none"/></svg>';
let pi=0;
const ports=D.ports||[];
function bar(){const P=ports[pi]||{};return `<div class="bar"><span class="brand">${WM}</span><span class="crumb"><span class="s">›</span><span>Laytime statement</span><span class="s">›</span><b>${esc(D.vessel)}${P.name?` — ${esc(P.name)}`:''}</b></span></div>`;}
function portTabs(){return ports.length>1?`<div class="ports" role="tablist">${ports.map((p,i)=>`<button role="tab" aria-selected="${i===pi}" class="${i===pi?'on':''}" data-p="${i}">${esc(p.name)} · ${esc(p.type)}</button>`).join('')}</div>`:'';}
function head(){const R=D.result||{},neg=/desp/i.test(R.type||'');const none=!R.amount;return `<div class="hd hdg"><div><h1>${esc(D.vessel)}</h1><div class="sub">Calculated by Laytime.com from the sheet as filled in${D.note?` · ${esc(D.note)}`:''}</div></div>
  <div class="total"><div class="l">${none?'No demurrage and no despatch':`Total ${esc(R.type)}`}<small>${ports.length} port${ports.length>1?'s':''}${D.allowed?` · allowed ${esc(D.allowed)}, used ${esc(D.used)}`:''}</small></div>${none?'':`<div class="v ${neg?'ok':'bad'}">${esc(D.currency)} ${esc(R.amount)}</div>`}</div></div>`;}
function tlRows(P){return `<ul class="tl">${(P.timeline||[]).map(e=>`<li class="${e.kind||''}"><span class="dot"></span><span class="lb"><b>${esc(e.label)}</b></span><span class="tm">${esc(e.time)}</span></li>`).join('')}</ul>`;}
function periodsCard(P){const X=P.periods||[];
  if(!X.length)return `<div class="card exc"><div class="ch"><h3>Periods not counted in full</h3></div><p class="hint" style="text-align:left;margin:4px 0 8px">The sheet lists no such period at this port.</p></div>`;
  return `<div class="card exc"><div class="ch"><h3>Periods not counted in full</h3><small>as the sheet gives them</small></div>${X.map(x=>`<div class="xr"><button tabindex="-1" style="cursor:default"><span></span><span class="nm"><b>${esc(x.reason||'Period')}</b><small>${esc(x.from)} – ${esc(x.to)}</small></span><span class="du">${esc(x.how)}</span><span></span></button></div>`).join('')}</div>`;}
function render(){const P=ports[pi]||{};
  $('#bar').innerHTML=bar();
  $('#s1').innerHTML=`${head()}${portTabs()}
  <div class="grid">
    <div><div class="card"><div class="ch"><h3>Timeline</h3><small>${esc(P.type||'')}</small></div>${tlRows(P)}</div>${periodsCard(P)}</div>
    <div>
      <div class="card"><div class="ch"><h3>Calculation</h3></div>
        ${(P.calc||[]).map(r=>`<div class="kv ${r.strong?'strong':''}"><span class="k">${esc(r.k)}</span><span class="v ${r.tone||''}">${esc(r.v)}</span></div>`).join('')}
      </div>
      ${(D.openPoints||[]).length?`<div class="card needs" style="margin-top:14px"><div class="ch"><h3>Open points</h3><small>${D.openPoints.length}</small></div>${D.openPoints.map(q=>`<div class="q"><b>${esc(q.question)}</b><span>${esc(q.answer)}</span></div>`).join('')}</div>`:''}
      ${(D.sources||[]).length?`<div class="card" style="margin-top:14px"><div class="ch"><h3>Sources</h3></div>${D.sources.map(s=>`<div class="kv"><span class="k">${esc(s)}</span></div>`).join('')}</div>`:''}
    </div>
  </div>
  ${/^https:\/\//.test(D.appUrl||'')?`<div class="actions"><a class="btn pri" href="${esc(D.appUrl)}" target="_blank" rel="noopener" style="text-decoration:none">Open Laytime.com ↗</a></div>`:''}`;}
document.title=`Laytime statement — ${D.vessel}`;
$('#foot').innerHTML=`<span>${esc(D.footer||'Documents read by Claude. Calculated by Laytime.com. Not saved to your account.')}</span>`;
document.addEventListener('click',e=>{const p=e.target.closest('.ports button');if(p){pi=+p.dataset.p;render()}});
render();
</script>

</body>
</html>
```
