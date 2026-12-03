import re, json, base64, os
from html import escape as E
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WS={};exec(open(R+"/data/ws.py").read(),WS); KD={};exec(open(R+"/data/kard.py").read(),KD)
MODS=WS["M"]; Q=KD["Q"]; F=KD["F"]
BOOK="https://claude.ai/artifact/E3vu4XJQK97C1NYW9FeXNc"
def md(s): return re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",E(s,quote=False))
def ta(k,label,rows=2,ph=""): return f'<label class="f"><span>{label}</span><textarea data-k="{k}" rows="{rows}" placeholder="{E(ph)}"></textarea></label>'
def inp(k,label,t="text"): return f'<label class="f"><span>{label}</span><input data-k="{k}" type="{t}"></label>'
def sel(k,label,opts): return f'<label class="f"><span>{label}</span><select data-k="{k}"><option value="">Choose</option>'+"".join(f"<option>{E(o)}</option>" for o in opts)+'</select></label>'
def card(p,hints=()):
    return '<div class="card">'+"".join(f'<label class="f cf"><span><b>{E(q)}</b><small>{n}</small></span><textarea data-k="{p}-{j}" rows="2" placeholder="{E("Suggestion: "+hints[j]) if j<len(hints) else "Your answer"}"></textarea></label>' for j,(q,n) in enumerate(zip(Q,F)))+'</div>'
def sec(i,eyebrow,title,body,done=True):
    return f'<section id="{i}"><p class="eyebrow">{eyebrow}</p><h2>{E(title)}</h2>{body}'+(f'<label class="done"><input type="checkbox" data-k="done-{i}" data-done="{i}"> I have finished this part</label>' if done else "")+'</section>'
S=[];N=[]
def add(i,label,html): N.append(f'<li><a href="#{i}">{E(label)}</a></li>');S.append(html)

add("welcome","Welcome",sec("welcome","Participant's Companion and Diary","Welcome",
 f'<p>This companion goes with Part 2, the Creativity Workshop, of <a href="{BOOK}">Creativity: Distortion as a Genre</a>. Read the module in the book, work here, and keep what you notice.</p>'
 '<div class="note"><b>Where your writing is kept.</b> What you type is saved only in this browser, on this device, when the browser allows it. It is not sent anywhere. Browsers can clear it, so use <a href="#keep">Keep a copy</a> after each session.</div>'
 '<h3>Working agreements</h3><ul><li>Anyone may pass on any exercise.</li><li>Distort objects, systems and your own work. Do not caricature people in the room or protected characteristics.</li><li>Credit the person whose idea you built on.</li><li>Use public or invented material, not confidential data.</li></ul>'
 '<h3>You need</h3><p>Plain paper, a thick pen, index cards, a phone timer and this companion.</p>'
 +inp("me-name","Your name")+inp("me-group","Group or programme")+sel("me-prog","Programme",["Ninety minutes","Two days","Six weeks","On my own"]),done=False))
add("start","Before you start",sec("start","Day zero","Before you start",
 ta("pre-want","What do you want to be able to do after this workshop?",3)+ta("pre-work","One real piece of work, problem or habit you will bring",3)+ta("pre-stuck","Where do you usually get stuck?")+
 "".join(sel(f"pre-r{j}",x,["1 · not yet","2","3","4","5 · with ease"]) for j,x in enumerate(["I can name what I am departing from","I can produce many different ideas","I can say what must not change","I can test an idea with other people"],1))))
add("card","The Distortion Card",sec("card","The instrument","The Distortion Card",
 '<p>Every bend carries a card. The sixth question can undo the other five: if the audience cannot know that something was changed, you may be deceiving them.</p>'
 '<h3>An example: Harry Beck\'s Underground diagram, our reading</h3><div class="table-wrap"><table>'+"".join(f"<tr><th>{E(q)}<small>{n}</small></th><td>{E(v)}</td></tr>" for q,n,v in zip(Q,F,KD["REAL"][1]))+'</table></div><h3>Try one on anything near you</h3>'+card("first")))
N.append('<li class="grp">Twelve modules</li>')
for i,m in enumerate(MODS,1):
    rt=m["real"][0]
    ex="".join(f'<div class="ex"><h3>Exercise {i}.{j} · {E(n)}</h3><p class="kind">{E(k)}</p><p>{E(b.rstrip("."))}.</p><p><b>Done when.</b> {E(d)}.</p>'
        +ta(f"w{i}e{j}-work","Working space",5)+f'<details><summary>Distortion Card</summary>{card(f"w{i}e{j}c",KD["EX"][(i-1)*3+j-1])}</details></div>' for j,(k,n,b,d) in enumerate(m["ex"],1))
    body=(f'<p class="lead">{md(m["lead"])}</p><p><a href="{BOOK}">Read Module {i} in the book</a>. Real example there: {E(rt)}.</p>{ex}'
          '<h3>Debrief</h3>'+"".join(ta(f"w{i}d{j}",E(q)) for j,q in enumerate(m["debrief"]))+
          '<h3>Diary entry</h3><div class="row">'+inp(f"w{i}-date","Date","date")+inp(f"w{i}-min","Minutes spent","number")+'</div>'
          +ta(f"w{i}-surp","What surprised you?")+ta(f"w{i}-saw","Who saw it, and what did they say?")+ta(f"w{i}-fail","What did not work?")
          +'<div class="row">'+inp(f"w{i}-next","One next action")+inp(f"w{i}-by","By when","date")+'</div>')
    N.append(f'<li><a href="#w{i}">W{i}. {E(m["t"])}</a></li>'); S.append(sec(f"w{i}",f"Module {i} of 12",m["t"],body))
wit=[("Move the break","Find a second way to divide an ordinary word."),("Understate","Describe a large nuisance as a very small one, keeping the facts."),("Three, then swerve","Two items set a pattern; the third leaves it."),("Plant an error","Hide one illegal move in a short argument and announce that it is there."),("Who pays?","Take a joke with a target and check target, power, consent and clarity.")]
N.append('<li class="grp">Extra practice</li>')
add("wit","Wit and humour",sec("wit","Part 1, Section VIII","Wit and humour practice",f'<p><a href="{BOOK}">The chapters are in the book</a>. Say the line once, without explaining it.</p>'+"".join(f'<div class="ex"><h3>{E(n)}</h3><p>{E(b)}</p>{ta(f"wit{j}-work","Your attempt",3)}{ta(f"wit{j}-heard","What did the listener hear? Did anyone object?")}<details><summary>Distortion Card</summary>{card(f"wit{j}c")}</details></div>' for j,(n,b) in enumerate(wit,1))))
N.append('<li class="grp">Diary</li>')
weeks=["Notice an order you rely on and one bend of it","Collect ten ways one ordinary thing could change","Push one feature further than is comfortable","Work under one rule and one strange comparison","Find a use for an error; break a pattern once","Choose, test with five people, and disclose"]
body="<p>A few lines a day is enough. Week themes follow the six-week programme; ignore them if you are on another route.</p>"
for w,t in enumerate(weeks,1):
    body+=f'<details class="week"><summary>Week {w} · {E(t)}</summary>'+"".join(f'<div class="day"><h4>Day {d}</h4><div class="row">{inp(f"j{w}-{d}-date","Date","date")}</div>{ta(f"j{w}-{d}-saw","What did you see bent, and from what?")}{ta(f"j{w}-{d}-try","What did you try, and what refused to break?")}</div>' for d in range(1,8))+ta(f"j{w}-rev","End of week: what will you keep, and what will you drop?",3)+'</details>'
add("daily","Six-week noticing diary",sec("daily","Diary","Six-week noticing diary",body))
add("free","Free entries",sec("free","Diary","Free entries",'<div id="entries"></div><button type="button" class="btn" id="addentry">Add an entry</button>',done=False))
N.append('<li class="grp">Finishing</li>')
rub=[("Card complete","all six questions answered; another person can check the answers"),("Range","several operators tried; near and far candidates compared"),("Test","five responses collected; design changed because of them"),("Care","risk noticed and disclosed; affected people consulted")]
add("showcase","Showcase",sec("showcase","Showcase","Prepare to show one piece",
 inp("sc-title","Title of the piece")+ta("sc-one","In two sentences: what is it, and what did you bend?",3)+'<h3>Its card</h3>'+card("sc")+'<h3>Five people</h3>'+"".join(ta(f"sc-p{j}",f"Person {j}: what they did or said, in their words") for j in range(1,6))
 +'<h3>Rubric self-check</h3>'+"".join(f'<p><b>{a}.</b> Strong means: {b}.</p>'+sel(f"sc-r{j}",a,["Not yet","Met","Strong"]) for j,(a,b) in enumerate(rub))))
add("after","Thirty days later",sec("after","Follow-up","Thirty days later",
 inp("af-date","Date","date")+ta("af-live","Is the piece in use? What happened after release?",3)+ta("af-broke","What broke that you thought would not?")+ta("af-know","Does your audience still know what was changed?")+ta("af-keep","One practice you kept, one you dropped",3)+
 "".join(sel(f"af-r{j}",x,["1 · not yet","2","3","4","5 · with ease"]) for j,x in enumerate(["I can name what I am departing from","I can produce many different ideas","I can say what must not change","I can test an idea with other people"],1))))
add("keep","Keep a copy",sec("keep","Your record","Keep a copy",
 '<p id="store"></p><div class="btns"><button type="button" class="btn" id="copy">Copy as readable text</button><button type="button" class="btn" id="backup">Show backup</button><button type="button" class="btn" id="restore">Restore from box</button><button type="button" class="btn" id="print">Print or save as PDF</button><button type="button" class="btn warn" id="clear">Clear everything</button></div><label class="f"><span>Backup and restore box</span><textarea id="box" rows="8"></textarea></label><p id="msg" aria-live="polite"></p>',done=False))

style=open(R+"/src/style.css").read()
root=style[:style.index("*{box-sizing")]
css=root+'''*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:60px}body{margin:0;background:var(--surface);color:var(--ink);font:17px/1.6 var(--font-body)}a{color:var(--teal-text)}
h1,h2,h3,h4{font-family:var(--font-heading);line-height:1.25;color:var(--navy-text)}
header{position:sticky;top:0;z-index:5;background:var(--navy);color:#fff;font-family:var(--font-ui);display:flex;gap:12px;align-items:center;padding:8px 16px;min-height:52px}header b{flex:1;min-width:0}header button{font:inherit;background:transparent;color:#fff;border:1px solid rgba(255,255,255,.5);border-radius:4px;padding:3px 10px;cursor:pointer}
.wrap{display:grid;grid-template-columns:17rem minmax(0,1fr);max-width:72rem;margin:auto}nav{font:15px var(--font-ui);padding:16px;position:sticky;top:52px;height:calc(100vh - 52px);overflow:auto}nav ol{list-style:none;margin:0;padding:0}nav a{display:block;padding:4px 6px;text-decoration:none;border-radius:4px}nav a.isdone::after{content:" ✓"}nav .grp{font-weight:700;border-top:2px solid var(--teal);margin-top:10px;padding-top:6px}#mb{display:none}
main{padding:0 20px 80px;min-width:0}section{background:var(--surface-raised);border:1px solid var(--line);border-radius:10px;padding:8px 22px 22px;margin:20px 0}.eyebrow{font:600 13px var(--font-ui);color:var(--teal-text);margin:12px 0 0}h2{margin:2px 0 12px;font-size:28px}.lead{font-size:19px}
.f{display:block;margin:12px 0;font-family:var(--font-ui)}.f span{display:block;font-size:15px;margin-bottom:3px}.f small,th small{display:block;color:var(--ink-muted);font-weight:400;font-size:12px}input,textarea,select{font:16px var(--font-body);color:var(--ink);background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:7px 9px;max-width:100%}textarea,.f input[type=text]{width:100%}textarea{resize:vertical}:focus-visible{outline:3px solid var(--teal);outline-offset:1px}
.card{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:0 14px}.cf{border-top:3px solid var(--navy-text);padding-top:6px}.cf:last-child{border-top-color:var(--amber)}
.ex,.day{border-top:1px solid var(--line);margin-top:18px}.kind{font:600 13px var(--font-ui);color:var(--ink-muted);margin:-8px 0 0}details{margin:10px 0}summary{cursor:pointer;font:600 15px var(--font-ui);color:var(--teal-text)}.row{display:flex;flex-wrap:wrap;gap:0 16px}.row .f{flex:1 1 12rem}
.note{background:var(--amber-soft);border-left:4px solid var(--amber);padding:10px 14px;border-radius:4px}.done{display:block;font:600 15px var(--font-ui);margin-top:18px}.btn{font:15px var(--font-ui);background:var(--teal);color:#fff;border:0;border-radius:5px;padding:8px 14px;cursor:pointer}.btn.warn{background:transparent;color:var(--ink);border:1px solid var(--line)}.btns{display:flex;flex-wrap:wrap;gap:8px}
.table-wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;font-family:var(--font-ui);font-size:15px}th,td{border:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}
@media (max-width:800px){.wrap{display:block}#mb{display:inline-block}nav{display:none;position:fixed;top:52px;left:0;right:0;background:var(--surface-raised);z-index:4;height:calc(100vh - 52px)}nav.open{display:block}main{padding:0 10px 60px}section{padding:6px 14px 16px}}
@media print{header,nav,.btns,#addentry,#keep{display:none}.wrap{display:block}body{background:#fff}section{border:0;break-before:page}}'''
js=r'''(function(){var d=document,$=function(i){return d.getElementById(i)},KEY='dist-companion-v1',data={},ok=true;
try{data=JSON.parse(localStorage.getItem(KEY)||'{}')||{};localStorage.setItem(KEY+'-t','1')}catch(e){ok=false;data={}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(data))}catch(e){ok=false}status()}
function status(){$('store').textContent=ok?'Saving in this browser is working. Keep a copy elsewhere as well.':'This browser is not allowing saves. Copy your work out before you close the page.';$('saved').textContent=ok?'':'Not saving'}
function fields(){return [].slice.call(d.querySelectorAll('[data-k]'))}
function put(el){var v=data[el.dataset.k];if(el.type==='checkbox')el.checked=v===true;else el.value=v||''}
function count(){var n=0,t=0;d.querySelectorAll('[data-done]').forEach(function(c){t++;var a=d.querySelector('nav a[href="#'+c.dataset.done+'"]');if(a)a.classList.toggle('isdone',c.checked);if(c.checked)n++});$('count').textContent=n+' of '+t}
function entry(i){var w=d.createElement('div');w.className='day';w.innerHTML='<h4>Entry '+i+'</h4><label class="f"><span>Date</span><input type="date" data-k="e'+i+'-date"></label><label class="f"><span>Title</span><input type="text" data-k="e'+i+'-title"></label><label class="f"><span>Entry</span><textarea rows="5" data-k="e'+i+'-text"></textarea></label>';$('entries').appendChild(w);w.querySelectorAll('[data-k]').forEach(put)}
function render(){$('entries').innerHTML='';var n=data.entries||1;for(var i=1;i<=n;i++)entry(i);fields().forEach(put);count()}
d.addEventListener('input',function(e){var el=e.target;if(!el.dataset||!el.dataset.k)return;var v=el.type==='checkbox'?el.checked:el.value;if(v===''||v===false)delete data[el.dataset.k];else data[el.dataset.k]=v;save();count()});
d.addEventListener('change',function(e){if(e.target.tagName==='SELECT'||e.target.type==='checkbox'){e.target.dispatchEvent(new Event('input',{bubbles:true}))}});
$('addentry').onclick=function(){data.entries=(data.entries||1)+1;entry(data.entries);save()};
function readable(){var out=['Creativity Workshop: my companion and diary'];d.querySelectorAll('main section').forEach(function(s){var l=[];s.querySelectorAll('[data-k]').forEach(function(el){if(el.type==='checkbox'||!el.value)return;var lab=el.closest('label').querySelector('span'),h=el.closest('.ex,.day'),w=el.closest('.week');var p=(w?w.querySelector('summary').textContent+' / ':'')+(h?h.querySelector('h3,h4').textContent+' / ':'');l.push(p+(lab.querySelector('b')?lab.querySelector('b').textContent:lab.textContent)+'\n  '+el.value)});if(l.length)out.push('\n== '+s.querySelector('h2').textContent+' ==\n'+l.join('\n'))});return out.join('\n')}
function show(t,m){var b=$('box');b.value=t;b.select();var fail=function(){$('msg').textContent=m+' Select the box and copy it.'};try{navigator.clipboard.writeText(t).then(function(){$('msg').textContent=m+' Copied.'},fail)}catch(e){fail()}}
$('copy').onclick=function(){show(readable(),'Readable text is in the box.')};
$('backup').onclick=function(){show(JSON.stringify(data),'Backup is in the box.')};
var armR=false,armC=false;
$('restore').onclick=function(){var o;try{o=JSON.parse($('box').value);if(!o||typeof o!=='object'||Array.isArray(o))throw 0}catch(e){$('msg').textContent='The box does not hold a backup from this page.';return}if(!armR&&Object.keys(data).length){armR=true;$('msg').textContent='This replaces what is on the page. Press Restore again to confirm.';return}armR=false;data=o;save();render();$('msg').textContent='Restored.'};
$('clear').onclick=function(){if(!armC){armC=true;$('msg').textContent='This erases all your writing here. Press Clear again to confirm.';return}armC=false;data={};save();render();$('box').value='';$('msg').textContent='Cleared.'};
$('print').onclick=function(){d.querySelectorAll('details').forEach(function(x){x.open=true});try{window.print()}catch(e){$('msg').textContent='Use your browser menu to print.'}};
$('themebtn').onclick=function(){var r=d.documentElement,dark=r.dataset.theme?r.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches;r.dataset.theme=dark?'light':'dark'};
var nav=d.querySelector('nav');$('mb').onclick=function(){nav.classList.toggle('open')};nav.addEventListener('click',function(e){if(e.target.tagName==='A')nav.classList.remove('open')});
render();status()})();'''
T="Creativity Workshop: Companion and Diary"
page=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{T}</title><style>{css}</style></head><body><header><button id="mb" type="button">Contents</button><b>{T}</b><small id="saved"></small><span id="count"></span><button id="themebtn" type="button">Theme</button></header><div class="wrap"><nav aria-label="Contents"><ol>{"".join(N)}</ol></nav><main>{"".join(S)}<p><small>Solinexta AI Press · Vikram Singh Sankhala · The workshop has not yet been trialled with a group. © 2026 Vikram Singh Sankhala. Text, figures and audio: <a href="https://creativecommons.org/licenses/by-nc/4.0/">CC BY-NC 4.0</a>. Code: MIT. Sources and code: <a href="https://github.com/vikramsankhala/creativity-distortion-as-a-genre">GitHub</a>.</small></p></main></div><script>{js}</script></body></html>'
os.makedirs(R+"/docs",exist_ok=True)
open(R+"/docs/companion.html","w").write(page)
print("modules",len(MODS),"fields",page.count("data-k="),len(page)//1024,"KB")
