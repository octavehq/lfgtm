# account-plan: page markup

Copy the document below and fill it. `{{…}}` is a slot. An HTML comment says when to repeat, choose or leave out what follows; delete every comment. The page is about 1180px wide and becomes one column on a phone.

Rules the markup depends on:

- **Copy the whole `<style>` block as it is**, with the parts this page does not use, and add no classes of your own. Write each person's stance as its class (`backs`, `open`, `against`, `meet-slot`), never as words in the small print, and keep the key that explains them.
- **Colors, fonts and corners come only from the brand kit's tokens.** Without a host that adds them, put the kit's `tokens.css` first in the stylesheet. Write no color values.
- **`--plan-now` and `--plan-now-ink` are the one color choice.** Keep the accent when one of `--brand-primary-ink`, `--brand-ink` or `--brand-bg` reads on it at 4.5:1 or better, and set `--plan-now-ink` to that one. Otherwise use `--brand-primary` with `--brand-primary-ink`.
- **Labels are sentence case**, not uppercase: they carry dates and names.
- **No navigation, tabs, footer or buttons.** The page is short enough to read whole.
- **Longer text has a class.** A milestone over 90 characters takes `class="long"` on the `h1`; a Now step over 90 characters takes it on its `h2`. Never shorten either to fit.
- **A lane of three or more people takes `wide`** when another lane has fewer.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{Account}} account plan</title>
<style>
:root{
  --plan-now:var(--brand-accent,var(--brand-primary));
  --plan-now-ink:var(--brand-primary-ink,var(--brand-bg));
  --plan-text:var(--brand-body-ink,var(--brand-ink));
  --plan-quiet:var(--brand-muted,var(--plan-text));
  --plan-surface:var(--brand-surface,var(--brand-bg));
  --plan-line:var(--brand-border,currentColor);
  --plan-mark:var(--brand-accent,var(--brand-primary));
  --plan-paper:var(--brand-footer-light-bg,var(--plan-surface));
  --plan-paper-ink:var(--brand-footer-light-ink,var(--brand-ink));
  --plan-paper-line:var(--brand-footer-light-border,var(--plan-line));
  --plan-backs:var(--brand-tag-teal-ink,var(--brand-accent-text,var(--brand-ink)));
  --plan-open:var(--brand-tag-violet-ink,var(--plan-quiet));
  --plan-meet:var(--brand-tag-rose-ink,var(--plan-text));
  --plan-radius:var(--brand-radius-card,12px);
  --plan-strong:var(--brand-weight-emphasis,600);
  --plan-heading:var(--brand-weight-heading,600);
}
*,*::before,*::after{box-sizing:border-box}
body{margin:0;background:var(--brand-bg);color:var(--plan-text);font-family:var(--brand-font-body);font-size:16px;font-weight:var(--brand-weight-body,400);line-height:1.45;-webkit-font-smoothing:antialiased}
.wrap{width:min(1180px,100% - 48px);margin:0 auto}
h1,h2,h3{margin:0;color:var(--brand-ink);font-family:var(--brand-font-heading);font-weight:var(--plan-heading);letter-spacing:var(--brand-tracking-heading,-.02em);text-wrap:balance}
h2{font-size:30px;line-height:1.14}
p,ul{margin:0;padding:0}
ul{list-style:none}
p,li{text-wrap:pretty}
h1,h2,h3,p,li,b,small{overflow-wrap:break-word;min-width:0}
b{font-weight:var(--plan-strong)}
a:focus-visible{outline:2px solid var(--plan-mark);outline-offset:3px}
.label{font-size:14px;line-height:1.3;color:var(--plan-quiet)}

.top{background:var(--plan-paper);color:var(--plan-paper-ink);border-bottom:1px solid var(--plan-paper-line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:14px 0}
.top img{display:block;height:26px;max-width:200px}
.top p{font-size:15px;text-align:right}

.hero{display:flex;justify-content:space-between;align-items:flex-end;gap:48px;padding:38px 0 30px}
.hero h1{font-size:42px;line-height:1.1;max-width:22ch;margin-top:8px}
.hero h1.long{font-size:30px;line-height:1.18;max-width:40ch}
.meet{flex:none;max-width:320px;text-align:right}
.meet b{display:block;margin-top:4px;color:var(--brand-ink);font-family:var(--brand-font-heading);font-size:24px;font-weight:var(--plan-heading);line-height:1.2}

.route{display:flex;gap:16px}
.stop{flex:1 1 0;display:flex;flex-direction:column;min-width:0}
.stop.now{flex-grow:1.3}
.stop:only-child{max-width:760px}
.mark{position:relative;display:flex;align-items:flex-end;min-height:58px;margin-bottom:10px;padding-bottom:30px}
.mark b{color:var(--brand-ink)}
.mark::before{content:"";position:absolute;left:0;right:-16px;bottom:13px;height:2px;background:var(--plan-line)}
.stop:last-child .mark::before{right:0}
.mark::after{content:"";position:absolute;left:0;bottom:7px;width:14px;height:14px;border-radius:50%;background:var(--brand-bg);border:2px solid var(--plan-mark)}
.now .mark::before,.now .mark::after{background:var(--plan-mark)}
.flag{position:absolute;right:0;bottom:1px;z-index:1;padding:6px 11px;border-radius:var(--brand-radius-pill,999px);background:var(--plan-now);color:var(--plan-now-ink);font-size:14px;font-weight:var(--plan-strong);line-height:1}
.card{flex:1;padding:20px;border:1px solid var(--plan-line);border-radius:var(--plan-radius);background:var(--plan-surface);color:var(--plan-text)}
.card li b{color:var(--brand-ink)}
.card li+li{margin-top:12px;padding-top:12px;border-top:1px solid var(--plan-line)}
.now .card{display:flex;flex-direction:column;gap:14px;border-color:var(--plan-now);background:var(--plan-now);color:var(--plan-now-ink)}
.now h2,.now a{color:var(--plan-now-ink)}
.now h2.long{font-size:24px;line-height:1.2}
.now a{margin-top:auto;text-underline-offset:4px}

section{padding-top:52px}
.sec{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:12px 32px;margin-bottom:20px}
.sec h2{max-width:34ch}
.key{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:14px}
.key li{display:flex;align-items:center;gap:7px}
.key i{width:13px;height:13px;border:2px solid var(--c);border-radius:50%}
.backs{--c:var(--plan-backs)}
.open{--c:var(--plan-open)}
.against{--c:var(--brand-ink)}
.meet-slot{--c:var(--plan-meet)}
.key .backs i{background:var(--c)}
.key .against i{border-radius:3px}
.key .meet-slot i{border-style:dashed}
.map{display:flex;flex-wrap:wrap;gap:24px 16px}
.lane{flex:1 1 250px;min-width:0}
.lane.wide{flex:2 1 516px}
.lane h3{padding-bottom:10px;font-size:19px}
.lane ul{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:12px}
.wide ul:has(>:nth-child(4):last-child){grid-template-columns:repeat(auto-fit,minmax(min(100%,max(300px,40%)),1fr))}
.lane:only-child li{max-width:584px}
.person{display:grid;grid-template-columns:44px minmax(0,1fr);gap:0 13px;align-items:start;padding:16px;border:1px solid var(--plan-line);border-radius:var(--plan-radius);background:var(--plan-surface);color:var(--plan-text)}
.person.meet-slot{border:1px dashed var(--c)}
.av{display:grid;place-items:center;width:44px;height:44px;border:2px solid var(--c);border-radius:50%;color:var(--c);font-size:15px;font-weight:var(--plan-strong)}
.backs .av{background:var(--c);color:var(--plan-surface)}
.against .av{border-radius:10px}
.meet-slot .av{border-style:dashed}
.person b{display:block;color:var(--brand-ink);font-family:var(--brand-font-heading);font-size:18px;font-weight:var(--plan-heading);line-height:1.2}
.person small{display:block;margin-top:3px;color:var(--c);font-size:14px;line-height:1.3}
.against small{color:var(--plan-text)}
.person p{margin-top:9px;font-size:15px;line-height:1.38}

.end{display:flex;gap:32px}
.end>*{flex:1 1 0;min-width:0}
.end>*:only-child{max-width:760px}
.end h2{margin-bottom:20px}
.risks{display:grid;gap:12px}
.risk{padding:18px 20px;border:1px solid var(--plan-line);border-radius:var(--plan-radius);background:var(--plan-surface);color:var(--plan-text)}
.risk h3{font-size:20px;line-height:1.2}
.risk p{margin-top:5px;font-size:15px}
.risk .do{display:grid;grid-template-columns:20px minmax(0,1fr);gap:8px;margin-top:10px;color:var(--brand-ink);font-size:16px}
.do svg{margin-top:5px;color:var(--plan-mark)}
.letter{padding:28px 32px;border:1px solid var(--plan-paper-line);border-radius:var(--plan-radius);background:var(--plan-paper);color:var(--plan-paper-ink)}
.letter .head{margin-bottom:16px;padding-bottom:14px;border-bottom:1px solid var(--plan-paper-line);font-size:15px}
.letter p+p{margin-top:12px}
.letter .head p+p{margin-top:2px}
main{padding-bottom:64px}

@media (max-width:900px){
  .hero{display:block}
  .meet{max-width:none;margin-top:20px;text-align:left}
  .route,.end{flex-direction:column;gap:24px}
  .mark{min-height:0}
  .mark::before{right:0}
  .lane,.lane.wide{flex:1 1 100%}
}
@media (max-width:560px){
  .wrap{width:calc(100% - 32px)}
  .hero h1{font-size:34px}
  .hero h1.long,h2{font-size:26px}
  .letter{padding:22px 20px}
}
@media print{
  *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  .stop,.person,.risk,.letter{break-inside:avoid}
  h2,h3,.sec{break-after:avoid}
  section{padding-top:32px}
}
</style>
</head>
<body>
<header class="top"><div class="wrap">
  <!-- The workspace's own logo, from the brand kit. -->
  <img src="{{logo}}" alt="{{Our company}} logo">
  <p>{{Account}} account plan</p>
</div></header>

<main class="wrap">
<div class="hero">
  <div>
    <!-- "Next milestone". No milestone on the deal: "Now". Closed won: "Won. First milestone". Closed lost: "Closed. What would reopen it". -->
    <p class="label">Next milestone</p>
    <h1>{{The milestone, word for word}}</h1>
  </div>
  <!-- Only when a meeting with the buyer is booked. -->
  <div class="meet"><p class="label">{{What the meeting is}}</p><b>{{Weekday, Month day}}</b></div>
</div>

<div class="route">
  <!-- Leave out a stop with no steps. -->
  <div class="stop now">
    <div class="mark"><p class="label"><b>Now</b></p></div>
    <div class="card">
      <h2>{{The Now step}}</h2>
      <p>{{Why it is first, or what to find out}}</p>
      <!-- Only when the message is on the page. "What to say is below" for a call or meeting. -->
      <a href="#message">The message is below</a>
    </div>
  </div>
  <!-- One Next stop, or two when a meeting splits the steps in the order they are already in:
       "<b>Next</b>, before {{date}}" and "<b>Next</b>, on {{date}}". -->
  <div class="stop">
    <div class="mark"><p class="label"><b>Next</b></p>
      <!-- On the last Next stop only. With no Next stop, on Now. -->
      <span class="flag">Milestone</span></div>
    <div class="card"><ul>
      <!-- One per step, in order. No name: start with the step. -->
      <li><b>{{Name}}:</b> {{the step}}</li>
    </ul></div>
  </div>
  <div class="stop">
    <div class="mark"><p class="label"><b>Later</b></p></div>
    <div class="card"><ul>
      <li><b>{{Name}}:</b> {{the step}}</li>
    </ul></div>
  </div>
</div>

<!-- Leave out when the record names nobody. -->
<section>
  <div class="sec">
    <h2>{{Who backs us and who is missing, in a sentence}}</h2>
    <!-- Only the stances used below. -->
    <ul class="key">
      <li class="backs"><i></i>Backs us</li>
      <li class="open"><i></i>Open</li>
      <li class="against"><i></i>Against us</li>
      <li class="meet-slot"><i></i>To meet</li>
    </ul>
  </div>
  <div class="map">
    <!-- One to three lanes. -->
    <div class="lane"><h3>{{Approves}}</h3><ul>
      <!-- class: person plus backs, open, against or meet-slot. "?" for a person not yet named. -->
      <li class="person backs"><span class="av" aria-hidden="true">{{AB}}</span>
        <div><b>{{Name}}</b><small>{{Their part in this decision}}</small>
        <!-- Only when the record says. -->
        <p>{{What they care about}}</p></div></li>
      <li class="person meet-slot"><span class="av" aria-hidden="true">?</span>
        <div><b>{{Role}}</b><small>Name needed</small></div></li>
    </ul></div>
  </div>
</section>

<!-- Leave out either half with nothing to show; leave out the section when both are. -->
<section class="end">
  <div>
    <!-- Closed lost: "What lost it". -->
    <h2>What could stop this</h2>
    <div class="risks">
      <!-- One to three. -->
      <div class="risk">
        <h3>{{The risk in a few words}}</h3>
        <p>{{Who raised it, or what shows it}}</p>
        <p class="do"><svg width="18" height="14" viewBox="0 0 18 14" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M1 7h15M10.5 1.5 16 7l-5.5 5.5"/></svg><span>{{What to do or bring}}</span></p>
      </div>
    </div>
  </div>
  <div id="message">
    <!-- "Ready to say" for a call or a meeting. -->
    <h2>Ready to send</h2>
    <div class="letter">
      <!-- Leave the head out for "Ready to say". -->
      <div class="head"><p>To: {{Name}}</p><p>Subject: {{Subject}}</p></div>
      <p>{{One paragraph per p}}</p>
      <p>{{Sign-off}}<br>{{Sender}}</p>
    </div>
  </div>
</section>
</main>
</body>
</html>
```
