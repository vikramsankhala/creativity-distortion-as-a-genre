import os,re,json,glob,html,base64,sys,textwrap
import numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); E=html.escape
RES=json.load(open(R+"/run/results.json"))
ROMAN=["I","II","III","IV","V","VI","VII","VIII"]
PARTS={"I":("Foundations","The instrument of the book and the claim it tests."),"II":("Literature","Size, time, words and strangeness."),
"III":("Mathematics","Distortion with a number, and what survives it."),"IV":("Art","Viewpoints, faces, frames and files."),
"V":("Music","Tuning, tension, time and signal."),"VII":("Design","Distortion in the service of use, and the point where it turns against the user."),"VIII":("Wit and humour","Two readings, comic timing, false logic, and the question of who pays for the laugh."),"VI":("Synthesis","What can be compared, and where the bend becomes a deception.")}
def lst(s): return [x.strip() for x in s.split(";;") if x.strip()]
def inline(s): return re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",E(s,quote=False))
KW=r"\b(import|from|as|def|class|return|if|elif|else|for|in|while|with|try|except|assert|not|and|or|None|True|False|lambda)\b"
def hl(code):
    pat=re.compile(r'(?P<s>"[^"\n]*"|\'[^\'\n]*\')|(?P<c>#[^\n]*)|(?P<k>'+KW+r')|(?P<mi>\b\d+(?:\.\d+)?\b)')
    out=[];p=0
    for m in pat.finditer(code):
        out.append(E(code[p:m.start()],quote=False)); out.append(f'<span class="{m.lastgroup}">{E(m.group(),quote=False)}</span>'); p=m.end()
    out.append(E(code[p:],quote=False)); return "".join(out)
def block(code,label): return f'<div class="code"><div class="code-h"><span>Python</span><span class="file">{label}</span><button class="copy-btn" type="button">Copy</button></div><pre><code>{hl(code)}</code></pre></div>'
def body(md,num):
    o=[];L=md.strip("\n").split("\n");i=0;sec=0
    while i<len(L):
        l=L[i]
        if l.startswith("## "): sec+=1; o.append(f'<h3 class="sec"><span class="sec-num">{num}.{sec}</span>{inline(l[3:])}</h3>'); i+=1
        elif l.startswith("|"):
            rows=[]
            while i<len(L) and L[i].startswith("|"): rows.append([c.strip() for c in L[i].strip("|").split("|")]); i+=1
            o.append('<div class="table-wrap"><table class="wide"><tr>'+"".join(f"<th>{inline(c)}</th>" for c in rows[0])+"</tr>"+"".join("<tr>"+"".join(f"<td>{inline(c)}</td>" for c in r)+"</tr>" for r in rows[1:])+"</table></div>")
        elif re.match(r"(- |\d\. )",l):
            tag="ul" if l[0]=="-" else "ol"; it=[]
            while i<len(L) and re.match(r"(- |\d\. )",L[i]): it.append(re.sub(r"^(- |\d\. )","",L[i])); i+=1
            o.append(f"<{tag}>"+"".join(f"<li>{inline(x)}</li>" for x in it)+f"</{tag}>")
        elif l.startswith("> "): o.append(f'<div class="callout key"><p>{inline(l[2:])}</p></div>'); i+=1
        elif l.startswith("$$"):
            assert "operatorname" in l
            o.append('<p class="formula"><i>dist</i>(<i>f</i>) = max <span class="frac"><span><i>e</i>(<i>fx</i>, <i>fy</i>)</span><span><i>d</i>(<i>x</i>, <i>y</i>)</span></span> × max <span class="frac"><span><i>d</i>(<i>x</i>, <i>y</i>)</span><span><i>e</i>(<i>fx</i>, <i>fy</i>)</span></span><small>each maximum taken over all pairs x ≠ y</small></p>')
            i+=1
        elif l.strip(): o.append(f"<p>{inline(l)}</p>"); i+=1
        else: i+=1
    return "\n".join(o)
def parse():
    out=[]
    for f in sorted(glob.glob(R+"/data/p*.txt")):
        for ch in open(f).read().split("=CH|")[1:]:
            part,title=ch.split("\n",1)[0].split("|")
            g=lambda a,b: re.search(rf"\n{a}(.*?)\n{b}",ch,re.S).group(1)
            C=dict(part=part,title=title,lead=g("LEAD: ","CASE: "),case=g("CASE: ","OBJ: "),obj=g("OBJ: ","BODY:\n"),
              body=g("BODY:\n","LAB: "),lab=g("LAB: ","```\n"),code=re.search(r"\n```\n(.*?)\n```\n",ch,re.S).group(1),note=g("NOTE: ","STUDIO:"),
              studio=[[x.strip() for x in l[2:].split("::")] for l in g("STUDIO:\n","PITFALLS: ").split("\n") if l.startswith("@ ")],
              pit=g("PITFALLS: ","QA: "),qa=[x.split("::") for x in lst(re.search(r"\nQA: (.*)",ch).group(1))])
            assert all(len(s)==4 for s in C["studio"]),title
            C["num"]=len(out)+1; out.append(C)
    return out
CH=parse(); CAPS=[]
for f in sorted(glob.glob(R+"/data/c*.py")): ns={};exec(open(f).read(),ns);CAPS.append(ns["CAP"])
def media(key,cap,figno):
    d=f"{R}/run/{key}";o=[]
    if os.path.exists(d+"/fig.svg"):
        b=base64.b64encode(open(d+"/fig.svg","rb").read()).decode()
        o.append(f'<figure class="fig plot"><div class="fig-scroll"><img src="data:image/svg+xml;base64,{b}" alt="{E(cap)}"></div><figcaption><b>Figure {figno}</b> {E(cap)}. Drawn by the code above.</figcaption></figure>')
    if os.path.exists(d+"/out.wav"):
        b=base64.b64encode(open(d+"/out.wav","rb").read()).decode()
        o.append(f'<figure class="fig"><audio controls preload="none" src="data:audio/wav;base64,{b}"></audio><figcaption><b>Listen</b> Audio written by the code above. Start at a low volume.</figcaption></figure>')
    return "".join(o)
def outbox(key):
    r=RES[key]; assert r["rc"]==0
    return f'<div class="out"><span class="out-h">Output from the test run</span><pre>{E(r["out"].rstrip(),quote=False)}</pre></div>' if r["out"].strip() else ""
def diagram(steps,aria):
    n=len(steps);w=120;gap=(680-n*w)/(n-1)
    o=[f'<div class="fig-scroll"><svg class="ch" viewBox="0 0 680 100" role="img" aria-label="{E(aria)}">']
    for i,s in enumerate(steps):
        x=i*(w+gap);cls="dg-core" if i==2 else ("dg-safe" if i==n-1 else "dg-box")
        o.append(f'<rect class="{cls}" x="{x:.1f}" y="14" width="{w}" height="72" rx="8"/>')
        ls=textwrap.wrap(s,15);y=54-(len(ls)-1)*8
        for j,t in enumerate(ls): o.append(f'<text class="{"dg-w" if i==2 else "dg-t"}" x="{x+w/2:.1f}" y="{y+j*16}" text-anchor="middle">{E(t)}</text>')
        if i<n-1:o.append(f'<path class="dg-a" d="M{x+w+1:.1f} 50H{x+w+gap-3:.1f}"/>')
    return "".join(o)+"</svg></div>"
WIDGET={
5:'''<div class="widget"><p class="box-kicker">Try it here</p><h4 class="box-h">Lipogram checker</h4><label>Forbidden letters <input id="lg-ban" value="e" size="6"></label><label class="blk" for="lg-text">Your text</label><textarea id="lg-text" rows="3">A cat sat on a mat and was happy.</textarea><p id="lg-out" aria-live="polite"></p></div>''',
11:'''<div class="widget"><p class="box-kicker">Try it here</p><h4 class="box-h">Find the viewpoint</h4><p>The word below is stretched on the ground. Lower your viewing angle until it reads.</p><label>Viewing angle <input type="range" id="an-r" min="12" max="90" value="90"> <span id="an-v"></span></label><svg class="an" viewBox="0 0 400 230" role="img" aria-label="Stretched word that becomes readable at a low viewing angle"><g id="an-g"><text x="0" y="0" text-anchor="middle" textLength="300" lengthAdjust="spacingAndGlyphs">LOOK AGAIN</text></g></svg><p class="small">This models only the vertical foreshortening, without perspective convergence.</p></div>''',
18:'''<div class="widget"><p class="box-kicker">Try it here</p><h4 class="box-h">Drive a sine wave</h4><label>Drive <input type="range" id="ws-d" min="1" max="200" value="10"> <span id="ws-v"></span></label><canvas id="ws-c" width="600" height="180" role="img" aria-label="Waveform after soft clipping"></canvas><p id="ws-t" aria-live="polite"></p><button type="button" class="copy-btn big" id="ws-play">Play one second (quiet)</button></div>'''}
ON={};exec(open(R+"/data/order.py").read(),ON); CP=ON["CP"];CHP=ON["CHP"];CAPORD=ON["CAPORD"]
assert len(CHP)==len(CH) and len(CAPORD)==len(CAPS)
def juxta(n):
    o,d,b,s,t=CHP[n-1]
    return (f'<div class="juxta"><p class="box-kicker">Held against order and symmetry</p><div class="pair"><div class="ord"><span>Order</span><b>{E(o)}</b></div><div class="dis"><span>Distortion</span><b>{E(d)}</b></div></div>'
            f'<p><b>What breaks:</b> {E(b)}. <b>What survives:</b> {E(s)}.</p><p><b>Try both.</b> {E(t)}.</p><p class="small"><a href="#cp{CH[n-1]["part"]}">Counterpoint for this section</a></p></div>')
ROSETTE='''<div class="widget"><p class="box-kicker">Try it here</p><h4 class="box-h">Break a symmetry</h4><label>Amount of break <input type="range" id="ro-e" min="0" max="50" value="0"> <span id="ro-v"></span></label><canvas id="ro-c" width="320" height="320" role="img" aria-label="Five-fold rosette with an adjustable asymmetry"></canvas><p id="ro-t" aria-live="polite"></p></div>'''
def counterpoint(k):
    c=CP[k];key="cp"+k;n=ROMAN.index(k)+1
    return "".join([f'<section class="chapter cpoint" id="{key}"><div class="ch-band"><div class="ch-band-in"><p class="eyebrow">Part 1 · Section {k} · {PARTS[k][0]} · Counterpoint</p><span class="ch-num" aria-hidden="true">{k}</span><h2 class="ch-title">{E(c["title"])}</h2></div></div>',
      f'<p class="ch-lead">{inline(c["lead"])}</p>',body(c["body"],k),
      f'<div class="lab"><div class="lab-band"><p class="lab-kicker">Counterpoint lab {k}</p><h4>{E(c["lab"])}</h4></div><div class="lab-body">{block(c["code"],f"counterpoint{n}.py")}{outbox(key)}{media(key,c["lab"],k+".1")}{card("Distortion Card for this lab",KD["CPL"][{"I":0,"II":1,"III":2,"IV":3,"V":4,"VI":5,"VII":6,"VIII":7}[k]])}<div class="verify"><p><b>Verify.</b> {inline(c["note"])}</p></div></div></div>',
      ROSETTE if k=="III" else "",
      f'<div class="check"><label class="done"><input type="checkbox" data-done="{key}"> I have finished this counterpoint</label></div></section>'])
COMP="https://claude.ai/artifact/HZfVaV9tpaNawVnVHGmSbF"
KD={};exec(open(R+"/data/kard.py").read(),KD)
def card(title,vals,note="",openit=False):
    cells="".join(f'<div class="dc-f"><span class="dc-q">{E(q)}</span><span class="dc-n">{n}</span>'+(f'<p>{E(v)}</p>' if v else '<p class="dc-blank">Yours to answer</p>')+'</div>' for q,n,v in zip(KD["Q"],KD["F"],list(vals)+[""]*(6-len(vals))))
    return f'<details class="dc"{" open" if openit else ""}><summary>{E(title)}</summary>'+(f'<p class="small">{E(note)}</p>' if note else "")+f'<div class="dc-g">{cells}</div></details>'
def chapter(C):
    n=C["num"];cid=f"ch{n}"
    o=[f'<section class="chapter" id="{cid}"><div class="ch-band"><div class="ch-band-in"><p class="eyebrow">Part 1 · Section {C["part"]} · {PARTS[C["part"]][0]}</p><span class="ch-num" aria-hidden="true">{n:02d}</span><h2 class="ch-title">{E(C["title"])}</h2></div></div>',
      f'<p class="ch-lead">{inline(C["lead"])}</p><div class="caselink"><span class="callout-label">Case</span><p>{inline(C["case"])}</p></div>',
      '<div class="prelude"><div class="box"><p class="box-kicker">By the end you can</p><ul class="obj-list">'+"".join(f"<li>{E(x)}</li>" for x in lst(C["obj"]))+f'</ul></div><div class="box"><p class="box-kicker">In this chapter</p><p>One worked lab<br>{len(C["studio"])} technique studios<br>Pitfalls and checkpoint</p></div></div>',
      juxta(n),body(C["body"],n),
      card("Distortion Card for this lab",KD["LAB"][n-1]),
      f'<div class="lab"><div class="lab-band"><p class="lab-kicker">Worked lab {n}</p><h4>{E(C["lab"])}</h4></div><div class="lab-body">{block(C["code"],f"lab{n:02d}.py")}{outbox(f"ch{n:02d}")}{media(f"ch{n:02d}",C["lab"],f"{n}.1")}<div class="verify"><p><b>Verify.</b> {inline(C["note"])}</p></div></div></div>',
      WIDGET.get(n,""),
      '<h3 class="group-h">Technique studios</h3><div class="tools">'+"".join(f'<article class="tool"><header><h5>{E(a)}</h5></header><p><b>Material.</b> {E(b)}</p><p><b>Exercise.</b> {E(c)}.</p><p class="tnote"><b>Check.</b> {E(d)}.</p>{card("Card for this studio",["Start from: "+b,"The move: "+c,"","To check: "+d])}</article>' for a,b,c,d in C["studio"])+"</div>",
      '<div class="callout caution"><p><b>Pitfalls</b></p><ul>'+"".join(f"<li>{E(x)}</li>" for x in lst(C["pit"]))+"</ul></div>",
      '<div class="check"><span class="check-tag">Checkpoint</span>'+"".join(f"<details><summary>{E(q.strip())}</summary><p>{E(a.strip())}</p></details>" for q,a in C["qa"])+f'<label class="done"><input type="checkbox" data-done="{cid}"> I have finished this chapter</label></div></section>']
    return "".join(o)
CARD=["Reference","Transformation","Invariant","Measure","Warrant","Disclosure"]
def capstone(C):
    n=C["n"];cid=f"cap{n}"
    ul=lambda s:"<ul>"+"".join(f"<li>{E(x)}</li>" for x in lst(s))+"</ul>"
    return "".join([f'<section class="chapter" id="{cid}"><div class="ch-band"><div class="ch-band-in"><p class="eyebrow">Capstone · {E(" · ".join(lst(C["arts"])))}</p><span class="ch-num" aria-hidden="true">C{n}</span><h2 class="ch-title">{E(C["title"])}</h2></div></div>',
     f'<div class="case-doc"><p class="case-meta">{E(C["client"])} · {E(C["effort"])}</p><p>{E(C["case"])}</p></div>',
     f'<h3 class="sec"><span class="sec-num">1</span>Frame</h3>{ul(C["req"])}',
     f'<h3 class="sec"><span class="sec-num">2</span>Design</h3><div class="callout key"><p><b>The order it plays against:</b> {E(CAPORD[n-1])}.</p></div><div class="table-wrap"><table>'+"".join(f"<tr><th>{a}</th><td>{E(b)}</td></tr>" for a,b in zip(CARD,C["card"]))+"</table></div>",
     f'<figure class="fig">{diagram(C["flow"],C["title"])}<figcaption><b>Figure C{n}.1</b> From design to life after release.</figcaption></figure><p><b>Design decisions</b></p>{ul(C["decisions"])}',
     f'<h3 class="sec"><span class="sec-num">3</span>Build the testable core</h3>{block(C["code"],f"capstone{n:02d}.py")}{outbox(f"cap{n:02d}")}',
     f'<h3 class="sec"><span class="sec-num">4</span>Test and accept</h3>{ul(C["test"])}',
     f'<h3 class="sec"><span class="sec-num">5</span>Release</h3><p>{E(C["release"])}.</p>',
     f'<h3 class="sec"><span class="sec-num">6</span>After release: operate, correct, retire</h3>{ul(C["operate"])}',
     f'<div class="callout caution"><p><b>Risks</b></p>{ul(C["risks"])}</div><p><b>Hand-over:</b> {E(", ".join(lst(C["deliverables"])))}.</p>',
     f'<div class="check"><label class="done"><input type="checkbox" data-done="{cid}"> I have delivered this capstone</label></div></section>'])
def warped(w,h):
    o=[f'<svg class="cover-art" viewBox="-1.25 -1.25 2.5 2.5" aria-hidden="true">']
    u=np.linspace(-1,1,15);s=np.linspace(-1,1,90)
    for k,x in enumerate(list(u)+list(u)):
        z=x+1j*s if k<15 else s+1j*x
        r=np.abs(z); w_=z*np.exp(1.9j*np.maximum(0,1.15-r)**2)*(1+.22*np.exp(-3*r**2))
        col="#E8A317" if k in(7,22) else "#9DBDE6"
        o.append(f'<polyline fill="none" stroke="{col}" stroke-width="{.014 if col=="#E8A317" else .007}" points="'+" ".join(f"{p.real:.3f},{p.imag:.3f}" for p in w_)+'"/>')
    return "".join(o)+"</svg>"
nstud=sum(len(c["studio"]) for c in CH)
nav=['<li class="nl1"><a href="#preface">Preface</a></li><li class="nl2"><a href="#how">How to use this book</a></li>']
main=[]
def bigpart(i,k,t,s,items):
    return f'<section class="part big" id="{i}"><div class="part-in"><p class="part-k">{k}</p><h2 class="part-title">{t}</h2><p>{s}</p><ul class="part-chs">'+"".join(f'<li><a href="#{h}"><span>{a}</span>{E(b)}</a></li>' for h,a,b in items)+"</ul></div></section>"
nav.append('<li class="nl0"><a href="#book1">Part 1 · The textbook</a></li>')
main.append(bigpart("book1","Part 1","The textbook: distortion held against order","Nine sections: ideas, cases, labs, studios and capstones.",[("partI","I","Foundations"),("partII","II","Literature"),("partIII","III","Mathematics"),("partIV","IV","Art"),("partV","V","Music"),("partVI","VI","Synthesis"),("partVII","VII","Design"),("partVIII","VIII","Wit and humour"),("capstones","IX","Ten capstones")]))
cur=None
for C in CH:
    if C["part"]!=cur:
        cur=C["part"];pid="part"+cur;mine=[c for c in CH if c["part"]==cur]
        nav.append(f'<li class="nl1"><a href="#{pid}">Section {cur} · {PARTS[cur][0]}</a></li>')
        main.append(f'<section class="part" id="{pid}"><div class="part-in"><p class="part-k">Part 1 · Section {cur}</p><h2 class="part-title">{PARTS[cur][0]}</h2><p>{PARTS[cur][1]}</p><ul class="part-chs">'+f'<li><a href="#cp{cur}"><span>{cur}</span>Counterpoint: order and symmetry</a></li>'+"".join(f'<li><a href="#ch{c["num"]}"><span>{c["num"]:02d}</span>{E(c["title"])}</a></li>' for c in mine)+"</ul></div></section>")
        nav.append(f'<li class="nl2"><a href="#cp{cur}">Counterpoint: order and symmetry</a></li>');main.append(counterpoint(cur))
    nav.append(f'<li class="nl2"><a href="#ch{C["num"]}">{C["num"]}. {E(C["title"])}</a></li>');main.append(chapter(C))
nav.append('<li class="nl1"><a href="#capstones">Capstones</a></li>')
main.append('<section class="part" id="capstones"><div class="part-in"><p class="part-k">Part 1 · Section IX</p><h2 class="part-title">Ten capstones across the four arts</h2><p>Each runs from the brief through design, build, test and release to life afterwards: correction, maintenance and retirement. Clients are fictional.</p><ul class="part-chs">'+"".join(f'<li><a href="#cap{c["n"]}"><span>C{c["n"]}</span>{E(c["title"])}</a></li>' for c in CAPS)+"</ul></div></section>")
for c in CAPS: nav.append(f'<li class="nl2"><a href="#cap{c["n"]}">C{c["n"]}. {E(c["title"])}</a></li>');main.append(capstone(c))
exec(open(R+"/data/ws.py").read(),WS:={}); MODS=WS["M"]
def table(head,rows): return '<div class="table-wrap"><table><tr>'+"".join(f"<th>{E(h)}</th>" for h in head)+"</tr>"+"".join("<tr>"+"".join(f"<td>{E(x)}</td>" for x in r)+"</tr>" for r in rows)+"</table></div>"
TIMES=[("0 to 10 min","Read the real example and ask what was kept and given up"),("10 to 20 min","Walk through the worked case"),("20 to 35 min","Solo exercise"),("35 to 50 min","Pair exercise"),("50 to 75 min","Group exercise"),("75 to 90 min","Debrief and journal page")]
TIMER='''<div class="widget"><p class="box-kicker">Facilitator tool</p><h4 class="box-h">Exercise timer</h4><label>Minutes <input type="number" id="tm-m" min="1" max="90" value="8"></label> <button class="copy-btn big" id="tm-go" type="button">Start</button> <button class="copy-btn big" id="tm-stop" type="button">Stop</button><p id="tm-out" class="bigread" aria-live="polite">08:00</p></div>'''
DECK='''<div class="widget"><p class="box-kicker">Try it here</p><h4 class="box-h">The Solinexta distortion deck</h4><button class="copy-btn big" id="dk-go" type="button">Draw a card</button><p id="dk-out" class="bigread" aria-live="polite">Draw when you are stuck.</p></div>'''
BOX='''<div class="widget"><p class="box-kicker">Try it here</p><h4 class="box-h">Random walk through a morphological box</h4><p class="small">One dimension per line: name, a colon, then options separated by commas.</p><textarea id="mb-in" rows="4">power: pedal, hand, battery, none\nopening: side, top, rear, fold-out\nshade: umbrella, awning, roof, wall\nwash: tank, bottle, public tap, wipe</textarea><button class="copy-btn big" id="mb-go" type="button">Pick a path</button><p id="mb-out" aria-live="polite"></p></div>'''
def module(i,m):
    key=f"w{i}"; assert RES[f"ws{i:02d}"]["rc"]==0
    svg=base64.b64encode(open(f"{R}/run/ws{i:02d}/fig.svg","rb").read()).decode()
    rt,rx,rs=m["real"]; ct,steps=m["case"]
    links=" · ".join(f'<a href="#ch{c}">Chapter {c}</a>' for c in m["ch"])
    src=('<p class="small">Sources: '+"; ".join(f'<a href="{u}">{E(a)}</a>' for a,u in rs)+"</p>") if rs else '<p class="small">From general knowledge and common practice; not separately checked.</p>'
    ex="".join(f'<div class="studio"><h5>Exercise {i}.{j} · {E(k)} · {E(n)}</h5><p>{E(b.rstrip("."))}.</p><p class="check-line"><b>Done when.</b> {E(d)}.</p>{card("Distortion Card for this exercise",KD["EX"][(i-1)*3+j-1],"The first four are starting suggestions. Change them if your work differs.")}</div>' for j,(k,n,b,d) in enumerate(m["ex"],1))
    return "".join([f'<section class="chapter ws" id="{key}"><div class="ch-band"><div class="ch-band-in"><p class="eyebrow">Part 2 · Creativity Workshop · Module {i}</p><span class="ch-num" aria-hidden="true">W{i}</span><h2 class="ch-title">{E(m["t"])}</h2></div></div>',
      f'<p class="ch-lead">{inline(m["lead"])}</p><p><b>Builds on Part 1:</b> {links}</p>',body(m["tech"],f"W{i}"),
      f'<div class="callout case"><p class="box-kicker">Real-life example</p><h4 class="box-h">{E(rt)}</h4><p>{E(rx)}</p>{card("Our reading of this example on a card",KD["REAL"][i]) if i in KD["REAL"] else ""}{src}</div>',
      f'<figure class="fig plot"><div class="fig-scroll"><img src="data:image/svg+xml;base64,{svg}" alt="Illustration for {E(m["t"])}"></div><figcaption><b>Illustration W{i}</b> An original schematic with invented content.</figcaption></figure>',
      f'<h3>Worked example</h3><p>{E(ct)}</p>',table(("Step","What happened"),steps),card("The worked example on a card",KD["WE"][i-1],openit=True),
      f'<h3>Exercises</h3>{ex}<details class="sample"><summary>See a sample answer, after you have tried</summary><p>{E(m["sample"])}</p>{card("The sample answer on a card",KD["SA"][i-1],openit=True)}</details>',
      DECK if i==11 else BOX if i==8 else "",
      "<h3>Run it as a 90-minute session</h3>",table(("Time","Activity"),TIMES),
      '<h3>Debrief</h3><ul>'+"".join(f"<li>{E(q)}</li>" for q in m["debrief"])+"</ul>",
      f'<div class="check"><label class="done"><input type="checkbox" data-done="{key}"> I have finished this module</label></div></section>'])
nav.append('<li class="nl0"><a href="#book2">Part 2 · Creativity Workshop</a></li>')
main.append(bigpart("book2","Part 2","The Creativity Workshop","Twelve modules that turn Part 1 and other creativity methods into practice, with real examples, original illustrations and exercises.",[("wsintro","0","How to run the workshop")]+[(f"w{i}",f"W{i}",m["t"]) for i,m in enumerate(MODS,1)]+[("wsrun","+","Programmes, facilitation, journal and rubric")]))
nav.append('<li class="nl2"><a href="#wsintro">How to run the workshop</a></li>')
main.append('<section class="page" id="wsintro"><div class="fm"><h2 class="fm-h">How to run the workshop</h2>'+body(WS["INTRO"],"W0")+f'<div class="callout case"><p class="box-kicker">For participants</p><h4 class="box-h">Companion and Diary</h4><p>Every exercise with a working space, its Distortion Card, debrief questions and a diary. <a href="{COMP}">Open the companion</a>. If it will not open, ask the person who shared this book to share the companion too.</p></div>'+f'<figure class="fig">{diagram(["See","Multiply","Bend","Compose","Decide"],"The workshop route")}<figcaption><b>Figure W0.1</b> The route through the twelve modules.</figcaption></figure>'+TIMER+"</div></section>")
for i,m in enumerate(MODS,1): nav.append(f'<li class="nl2"><a href="#w{i}">W{i}. {E(m["t"])}</a></li>');main.append(module(i,m))
nav.append('<li class="nl2"><a href="#wsrun">Programmes, journal and rubric</a></li>')
main.append('<section class="page" id="wsrun"><div class="fm"><h2 class="fm-h">Programmes, facilitation, journal and rubric</h2>'+body(WS["OUTRO"],"W13")+"<h3>Six more places to practise</h3>"+table(("Setting","Exercise"),WS["EXTRA"])+"<p>The programmes and timings are a design that has not yet been trialled with a group. Adjust them after your first session.</p></div></section>")
nav.append('<li class="nl1"><a href="#app">Appendices</a></li>')
SRC=[("McGraw and Warren, Benign Violations, Psychological Science (2010)","https://www.psychologicalscience.org/journals/psychological-science/0956797610376073/"),
("Suls (1972) and incongruity resolution, Encyclopedia of Humor Studies","https://sk.sagepub.com/ency/edvol/embed/encyclopedia-of-humor-studies/chpt/comprehension-humor"),
("Internet Encyclopedia of Philosophy: Humor","https://iep.utm.edu/humor/"),
("Natyashastra, chapter VI: the sentiments","https://www.wisdomlib.org/hinduism/book/the-natyashastra/d/doc209700.html"),
("Haydn, Symphony No. 94 'Surprise'","https://classical.music.apple.com/gb/work/joseph-haydn-1732-pp132"),
("India: Guidelines for Prevention and Regulation of Dark Patterns, 2023","https://en.vikaspedia.in/viewcontent/social-welfare/social-awareness/consumer-education/the-guidelines-for-prevention-and-regulation-of-dark-patterns-2023"),
("EU Digital Services Act, Article 25","https://www.springlex.eu/en/packages/dsa/dsa-regulation/article-25/"),
("G. W. Furnas, Generalized Fisheye Views (1986)","https://pages.cpsc.ucalgary.ca/%7Esaul/581/exer.eps/4furnas86.pdf"),
("M. Sarkar and M. H. Brown, Graphical Fisheye Views of Graphs (1992)","https://ftp.mirrorservice.org/sites/www.bitsavers.org/pdf/dec/tech_reports/SRC-RR-84A.pdf"),
("APS: 2011 Nobel Prize for Chemistry, quasicrystals","https://www.aps.org/newsroom/pressreleases/100511.cfm"),
("University of Manchester: intermittency of the logistic map","https://personalpages.manchester.ac.uk/staff/yanghong.huang/teaching/MATH4041/DS/intermittency.html"),
("Hermann Weyl, Symmetry (Princeton University Press, 1952)","https://www.nku.edu/~longa/classes/mat115/days/resources/docs/Symmetry.pdf"),
("AMS Feature Column, Mathematics and Art: Fedorov and the 17 patterns","https://www.ams.org/publicoutreach/feature-column/art3.html"),
("Science News, A Measure of Beauty: Birkhoff","https://www.sciencenews.org/article/measure-beauty"),
("Haydn, Symphony No. 47","https://wikipedia.com/wiki/Symphony_No._47_(Haydn)"),
("Bach, The Musical Offering","https://en.wikipedia.com/wiki/BWV_1079"),("Textual Distortion, ed. Treharne and Walker (Boydell and Brewer, 2017)","https://www.cambridge.org/core/books/textual-distortion/C582E434E7D1CD7381780BE853419FFA"),
("T. Fabijančić, Anamorphic Distortion in Literature, Visual Art and Film (Routledge, 2026)","https://www.routledge.com/Anamorphic-Distortion-in-Literature-Visual-Art-and-Film/Fabijani/p/book/9781041123002"),
("Alastair Fowler, Kinds of Literature (1982)","https://genreacrossborders.uwaterloo.ca/biblio/kinds-literature-introduction-theory-genres-and-modes"),
("David Fishelov, Genre theory and family resemblance, revisited (1991)","https://cris.huji.ac.il/en/publications/genre-theory-and-family-resemblance-revisited/"),
("Kuntaka and vakrokti","https://en.wikipedia.org/wiki/Kuntaka"),
("Oulipo","https://en.wikipedia.org/wiki/Oulipo"),("Gadsby (1939)","https://www.wikipedia.org/wiki/Gadsby_(novel)"),
("J. Bourgain, On Lipschitz embedding of finite metric spaces in Hilbert space (1985)","https://link.springer.com/doi/10.1007/BF02776078"),
("Embeddings of finite metric spaces (S. Bubeck), with Johnson and Lindenstrauss","https://blogs.princeton.edu/imabandit/2013/06/08/embeddings-of-finite-metric-spaces-in-hilbert-space/"),
("Holbein, The Ambassadors","https://en.wikipedia.org/wiki/The_Ambassadors_(Holbein)"),("Anamorphosis","https://en.wikipedia.org/wiki/Anamorphosis"),
("Distortion in music","https://en.wikipedia.org/wiki/Distortion_(music)"),("Maestro FZ-1 Fuzz-Tone","https://en.wikipedia.org/wiki/Maestro_FZ-1_Fuzz-Tone"),
("NIOS Hindustani Music: shuddha and vikrit swaras","https://www.nios.ac.in/media/documents/Hindustani_Music_242/hindustanimusictheorybook1/HMB1Ch1.pdf"),
("European Commission: transparency rules for AI systems","https://digital-strategy.ec.europa.eu/en/factpages/quick-facts-transparency-rules-ai-systems"),
("India IT Rules amendment on synthetically generated information (third-party summary)","https://verda.ai/compliance/india-it-rules-ai-content/")]
GLOSS=[("Chiasmus","Reversal of a pattern, ABBA."),("Symmetry","A transformation that leaves an object unchanged in the respects under study."),("Symmetry group","All the symmetries of an object, which can be combined and undone."),("Retrograde","A melody played backwards."),("Entasis","A slight deliberate swelling in the profile of a column."),("Intermittency","Long nearly regular stretches broken by irregular bursts."),("Quasicrystal","A solid with long-range order but no translational periodicity."),("Alias","A false low frequency produced by sampling too slowly."),("Analepsis / prolepsis","Telling an earlier or a later event out of turn."),("Anamorphosis","An image that reads correctly only from a set viewpoint or in a set mirror."),("Conformal","Keeping local angles."),("Defamiliarisation","Making the habitual strange so that it is perceived again."),("Distortion (metric)","Largest expansion times largest contraction; 1 for an isometry up to scale."),("Invariant","What a transformation leaves unchanged."),("Lie factor","Effect shown in a graphic divided by effect in the data."),("Lipogram","Writing that forbids one or more letters."),("Mubalagha","Exaggeration, studied in Arabic, Persian and Urdu rhetoric."),("Pythagorean comma","The gap between twelve pure fifths and seven octaves, about 23.46 cents."),("Total harmonic distortion","Size of the added harmonics relative to the fundamental."),("Vakrokti","Oblique or crooked expression, central to Kuntaka's poetics."),("Vikrit swara","An altered note position in Hindustani music: komal or tivra.")]
SRC+=[x for m in MODS for x in m["real"][2]]
appx=['<section class="page" id="app"><div class="fm"><h2 class="fm-h">Appendices</h2>']
appx.append('<h3 id="a1">A. Glossary</h3><div class="table-wrap"><table>'+"".join(f"<tr><th>{E(a)}</th><td>{E(b)}</td></tr>" for a,b in sorted(GLOSS))+"</table></div>")
appx.append('<h3 id="a2">B. A blank Distortion Card</h3><div class="table-wrap"><table>'+"".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a,b in zip(CARD,KD["Q"]))+"</table></div>")
appx.append('<h3 id="a3">C. Sources consulted on the web, 3 December 2026</h3><ul>'+"".join(f'<li><a href="{u}">{E(a)}</a></li>' for a,u in SRC)+'</ul><p>Other dates, works and theorists named in the chapters come from general knowledge and were not separately checked. Verify them against a scholarly edition before citing. Several sources above are reference or summary pages rather than primary texts.</p>')
appx.append(f'<h3 id="a4">D. Test record</h3><p>All {len(CH)} chapter labs, {len(CP)} counterpoint labs and {len(CAPS)} capstone code cores ran without error on Linux with Python {sys.version_info.major}.{sys.version_info.minor}, NumPy, SciPy and Matplotlib. Printed outputs, figures and audio are from that run. All {len(MODS)} workshop illustrations were drawn by the build run. The workshop has not been trialled with participants. The studio and workshop exercises, physical works, audience studies and release steps have not been carried out.</p><p>Install: <code>pip install numpy scipy matplotlib</code>. Run each lab in an empty folder; figures are saved as <code>fig.svg</code> and audio as <code>out.wav</code>.</p></div></section>')
appx[-1]=appx[-1].replace('</p></div></section>','</p>')
appx.append('<h3 id="a5">E. Order against distortion, chapter by chapter</h3><div class="table-wrap"><table class="wide"><tr><th>Chapter</th><th>Order and symmetry</th><th>Distortion</th><th>Breaks</th><th>Survives</th></tr>'+"".join(f'<tr><td><a href="#ch{i+1}">{i+1}</a></td>'+"".join(f"<td>{E(x)}</td>" for x in r[:4])+"</tr>" for i,r in enumerate(CHP))+'</table></div></div></section>')
main.append("".join(appx))
nav+=[f'<li class="nl2"><a href="#app">Glossary, card, sources, test record, juxtaposition</a></li>']
front=f'''<section class="page" id="preface"><div class="fm"><h2 class="fm-h">Preface</h2>
<p>A satirist enlarges a policy until it becomes monstrous. A cartographer chooses which truth about the globe to spoil. A painter stretches a skull across a floor. A guitarist damages a speaker and keeps the sound. This book asks whether these are four unrelated habits or one kind of making.</p>
<p>Its proposal is that distortion, when it is the subject of a work and audiences know how to read it, behaves like a genre across literature, mathematics, art and music. Later sections carry it into design and into wit and humour. The proposal is not an established classification. Chapter 2 gives its tests and the objections, and the last capstone asks you to try to defeat it.</p>
<p>Distortion is only visible against something. Throughout, it is set beside order and symmetry: each section of Part 1 opens with a counterpoint, each chapter carries a paired panel, and each capstone names the order it plays against. Neither pole is the villain, and neither is pure: <a href="#ch21">Chapter 21</a> looks for the bent order inside distortion and the distortion inside order. Equal temperament, for one, buys perfect symmetry between keys by distorting their intervals.</p>
<p>The book has two parts. <a href="#book1">Part 1</a> is the textbook. <a href="#book2">Part 2</a> is a creativity workshop that puts it to work alongside other established methods. It has a fillable <a href="{COMP}">Participant's Companion and Diary</a>.</p>
<p>Mathematics sits in this company on purpose. It supplies exact meanings for stretch, invariant and unavoidable loss, and it has its own deliberate departures: geometries where rulers shrink, maps that keep angle and give up area.</p></div>
<div class="fm" id="how"><h2 class="fm-h">How to use this book</h2>
<div class="feature-grid"><div class="feat"><h4>Case</h4><p>Every chapter opens with a fictional person who has a decision to make.</p></div><div class="feat"><h4>Worked lab</h4><p>Short Python that prints its result, and often draws a figure or writes audio.</p></div><div class="feat"><h4>Technique studios</h4><p>{nstud} exercises with a check each. Most need only paper, voice or a phone.</p></div><div class="feat"><h4>Capstones</h4><p>Ten projects from design to post-release across the arts.</p></div></div>
<h3>The Distortion Card</h3><p>Every worked lab, technique studio, counterpoint lab and workshop example carries a card with six questions: where did you start, what did you twist, what refused to break, how far did you push it, why should anyone care, and does your audience know? Open any card to read it; blanks are yours to answer.</p><figure class="fig">{diagram(["Reference","Transform","Invariant","Measure","Warrant and disclosure"],"The Distortion Card")}<figcaption><b>Figure 0.1</b> The instrument used throughout the book.</figcaption></figure>
<p>All tools used are free and open source. Install Python, then NumPy, SciPy and Matplotlib. Figures and sounds in this book are original and generated by the code shown; the works of other artists are described, not reproduced.</p><p>© 2026 Vikram Singh Sankhala. Text, figures and audio: <a href="https://creativecommons.org/licenses/by-nc/4.0/">CC BY-NC 4.0</a>. Code: MIT. Sources and code: <a href="https://github.com/vikramsankhala/creativity-distortion-as-a-genre">GitHub</a>.</p></div></section>'''
logo='<svg class="logo" viewBox="0 0 36 36" aria-hidden="true"><rect width="36" height="36" rx="6" fill="#162B47"/><path d="M24 11c-3-3-12-3-12 2 0 6 12 3 12 10 0 5-9 6-13 2" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/><circle cx="27" cy="8" r="3" fill="#E8A317"/></svg>'
cover=f'''<section class="cover" id="top"><div class="cover-in"><div class="cover-top"><span class="press">{logo}Solinexta <span class="press-ai">AI</span> Press</span><span class="edition">Edition 4 · December 2026</span></div>
<div class="cover-grid"><div><p class="cover-kicker">{len(CH)} chapters · {len(CP)} counterpoints · {nstud} technique studios · {len(CAPS)} capstones · {len(MODS)} workshop modules</p><h1 class="cover-title">Creativity: Distortion as a Genre</h1><p class="cover-sub">Held against order and symmetry in literature, mathematics, art, music, design and humour. Cases, labs and projects from the first sketch to life after release. With a creativity workshop in Part 2.</p><div class="cover-rule"></div><p class="cover-author">Vikram Singh Sankhala</p><p class="cover-meta">B.Tech IIT · MBA IIM · IRS · FRM · Author (8+ books)</p></div>{warped(1,1)}</div></div></section>'''
css=open(R+"/src/style.css").read()+'''
.ws .studio{border:1px solid var(--line);border-radius:8px;background:var(--surface-raised);padding:10px 16px}.ws .studio h5{font:600 15px var(--font-ui);color:var(--teal);margin:0}.ws .studio p{margin:6px 0 0}
.dc{margin-top:10px;border:1px solid var(--teal);border-radius:6px;padding:6px 12px;font-family:var(--font-ui);background:var(--surface)}.dc summary{cursor:pointer;color:var(--teal);font-size:14px;font-weight:600}.dc-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(12rem,1fr));gap:8px;margin:8px 0}.dc-f{border-top:3px solid var(--navy-text);padding-top:4px;min-width:0}.dc-f:last-child{border-top-color:#E8A317}.dc-q{display:block;font-weight:600;font-size:14px}.dc-n{font-size:12px;color:var(--ink-muted)}.dc-f p{margin:4px 0 0;font-size:14px}.dc-blank{color:var(--ink-muted);font-style:italic;border-bottom:1px dashed var(--line)}
.nl0 a{display:block;font-weight:700;text-transform:none;border-top:2px solid var(--teal);margin-top:12px;padding-top:8px}.part.big{border-top:6px solid #E8A317}.bigread{font:600 22px var(--font-heading);margin:10px 0 0}#mb-in{display:block;margin-bottom:8px}#tm-m{width:5rem}.sample{margin-top:16px;border:1px solid var(--line);border-radius:6px;padding:10px 14px}.sample summary{cursor:pointer;font-family:var(--font-ui)}.studio{margin-top:12px}
.juxta{border:1px solid var(--line);border-radius:8px;background:var(--surface-raised);padding:12px 16px;margin-top:20px;font-size:16px}.juxta p{margin:8px 0 0}.pair{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px;font-family:var(--font-ui)}.pair div{border-radius:6px;padding:8px 12px;min-width:0}.pair span{display:block;font-size:13px}.ord{background:var(--navy-soft);border:1px solid var(--navy-text)}.dis{background:var(--teal-soft);border:1px solid var(--teal);transform:skewY(-1.2deg)}
@media (max-width:600px){.pair{grid-template-columns:1fr}}#ro-c{display:block;width:100%;max-width:20rem;margin:8px auto;background:var(--code-bg);border-radius:6px}
.cover-title{font-size:clamp(36px,5.4vw,62px)}.plot img{width:100%;min-width:520px;height:auto;display:block;background:#fff;border-radius:6px;padding:8px}audio{width:100%}
.formula{font:19px var(--font-heading);text-align:center}.frac{display:inline-flex;flex-direction:column;vertical-align:middle;font-size:.85em;margin:0 4px}.frac span:first-child{border-bottom:1px solid currentColor;padding:0 6px}.formula small{display:block;font:14px var(--font-ui);color:var(--ink-muted)}
.widget{border:1px dashed var(--teal);border-radius:8px;background:var(--surface-raised);padding:12px 16px;margin-top:20px;font-family:var(--font-ui)}.widget input[type=range]{vertical-align:middle;width:min(18rem,60vw)}.widget textarea{width:100%;font:16px var(--font-body);background:var(--surface);color:var(--ink);border:1px solid var(--line);border-radius:4px;padding:8px}.widget input:not([type=range]){background:var(--surface);color:var(--ink);border:1px solid var(--line);border-radius:4px;padding:2px 6px}.blk{display:block;margin-top:8px}
.an{width:100%;max-width:30rem;display:block;margin:auto;background:var(--navy-soft);border-radius:6px}.an text{font:700 44px var(--font-ui);fill:var(--ink)}#ws-c{width:100%;height:auto;background:var(--code-bg);border-radius:6px}.copy-btn.big{margin:0;padding:4px 14px}.small{font-size:14px;color:var(--ink-muted)}'''
js=r'''(function(){var d=document,root=d.documentElement,nav=d.getElementById('sidenav'),nb=d.getElementById('navbtn'),$=function(i){return d.getElementById(i)};
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}function set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
nb.addEventListener('click',function(){nb.setAttribute('aria-expanded',nav.classList.toggle('open'))});nav.addEventListener('click',function(e){if(e.target.tagName==='A')nav.classList.remove('open')});
$('themebtn').addEventListener('click',function(){var dark=root.dataset.theme?root.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches;root.dataset.theme=dark?'light':'dark'});
d.addEventListener('click',function(e){var b=e.target.closest('.code .copy-btn');if(!b)return;var pre=b.closest('.code').querySelector('pre');var fail=function(){var r=d.createRange();r.selectNodeContents(pre);var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected, press Ctrl+C'};try{navigator.clipboard.writeText(pre.textContent).then(function(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy'},1500)},fail)}catch(x){fail()}});
var boxes=d.querySelectorAll('[data-done]');function count(){var n=0;boxes.forEach(function(c){var l=nav.querySelector('a[href="#'+c.dataset.done+'"]');if(l)l.classList.toggle('isdone',c.checked);if(c.checked)n++});$('donecount').textContent=n?'· '+n+' of '+boxes.length+' done':''}
boxes.forEach(function(c){c.checked=get('dist-'+c.dataset.done)==='1';c.addEventListener('change',function(){set('dist-'+c.dataset.done,c.checked?'1':'0');count()})});count();
var secs=[].slice.call(d.querySelectorAll('main > section[id]')),bar=$('progress'),where=$('where'),cur,tick=false;
function spy(){tick=false;var h=root.scrollHeight-innerHeight;bar.style.width=(h>0?scrollY/h*100:0)+'%';var s=null;for(var i=0;i<secs.length;i++){if(secs[i].getBoundingClientRect().top<140)s=secs[i];else break}if(s&&s!==cur){cur=s;nav.querySelectorAll('a.on').forEach(function(a){a.classList.remove('on')});var l=nav.querySelector('a[href="#'+s.id+'"]');if(l){l.classList.add('on');where.textContent=l.textContent;nav.scrollTop=l.offsetTop-nav.clientHeight/2}}}
addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(spy)}},{passive:true});spy();
function lg(){var ban=$('lg-ban').value.toLowerCase().replace(/[^a-z]/g,''),w=$('lg-text').value.match(/[A-Za-z']+/g)||[];var bad=w.filter(function(x){return x.toLowerCase().split('').some(function(c){return ban.indexOf(c)>=0})});$('lg-out').textContent=!ban?'Enter at least one letter.':bad.length?bad.length+' of '+w.length+' words break the rule: '+bad.join(', '):'Clean: '+w.length+' words, no forbidden letter.'}
$('lg-ban').addEventListener('input',lg);$('lg-text').addEventListener('input',lg);lg();
function an(){var a=+$('an-r').value,sy=5*Math.sin(a*Math.PI/180)/Math.sin(Math.PI/2);$('an-g').setAttribute('transform','translate(200 115) scale(1 '+sy.toFixed(3)+') translate(0 15)');$('an-v').textContent=a+' degrees'}
$('an-r').addEventListener('input',an);an();
function shape(x,k){return Math.tanh(k*x)/Math.tanh(k)}
function ws(){var k=+$('ws-d').value/10,c=$('ws-c'),g=c.getContext('2d');g.clearRect(0,0,600,180);[[0.0001,'#8a96a8'],[k,'#0E7C7B']].forEach(function(p){g.beginPath();for(var i=0;i<=600;i++){var y=shape(Math.cos(i/600*6*Math.PI),p[0]);g[i?'lineTo':'moveTo'](i,90-y*75)}g.strokeStyle=p[1];g.lineWidth=2;g.stroke()});
var N=512,h=function(m){var s=0;for(var i=0;i<N;i++){var t=2*Math.PI*i/N;s+=shape(Math.cos(t),k)*Math.cos(m*t)}return 2*s/N},f=h(1),q=0;for(var m=2;m<=15;m++)q+=h(m)*h(m);$('ws-v').textContent=k.toFixed(1);$('ws-t').textContent='Total harmonic distortion (harmonics 2 to 15): '+(100*Math.sqrt(q)/f).toFixed(1)+' %'}
$('ws-d').addEventListener('input',ws);ws();
function ro(){var e=+$('ro-e').value/100,g=$('ro-c').getContext('2d'),N=720,R=function(t){return 1+.3*Math.cos(5*t)+e*Math.cos(t)},s=0;g.clearRect(0,0,320,320);g.beginPath();for(var i=0;i<=N;i++){var t=2*Math.PI*i/N,r=R(t)*85;g[i?'lineTo':'moveTo'](160+r*Math.cos(t),160-r*Math.sin(t))}g.strokeStyle='#0E7C7B';g.lineWidth=2.5;g.stroke();for(i=0;i<N;i++){t=2*Math.PI*i/N;var d=R(t)-R(t+2*Math.PI/5);s+=d*d}$('ro-v').textContent=e.toFixed(2);$('ro-t').textContent='Five-fold symmetry error: '+Math.sqrt(s/N).toFixed(3)+(e===0?' (exact symmetry)':' (symmetry broken)')}
$('ro-e').addEventListener('input',ro);ro();
function pick(a){return a[Math.floor(Math.random()*a.length)]}
var OPS=['Reverse the order of one thing','Make the smallest part the largest','Remove what you are proudest of','Swap who speaks first','Repeat it, then break the third repeat','Keep the shape, change the material','Do it with half the words','Show it from the floor','Let one error stay and name it','Join it to something from a kitchen','Slow the middle, keep the ending on time','Mirror it, then repair one side'],INV=['Protect: the order of steps','Protect: that a child can follow it','Protect: the name stays readable','Protect: nothing new is bought','Protect: it still takes under a minute','Protect: nobody is mocked'];
$('dk-go').addEventListener('click',function(){$('dk-out').textContent=pick(OPS)+'. '+pick(INV)+'.'});
$('mb-go').addEventListener('click',function(){var n=1,o=$('mb-in').value.split('\n').map(function(l){var i=l.indexOf(':');if(i<0)return null;var v=l.slice(i+1).split(',').map(function(x){return x.trim()}).filter(Boolean);if(!v.length)return null;n*=v.length;return l.slice(0,i).trim()+' = '+pick(v)}).filter(Boolean);$('mb-out').textContent=o.length?o.join('; ')+' (one of '+n+' paths)':'Add at least one line such as colour: red, blue'});
var tm;function show(s){$('tm-out').textContent=('0'+Math.floor(s/60)).slice(-2)+':'+('0'+s%60).slice(-2)}
$('tm-go').addEventListener('click',function(){clearInterval(tm);var end=Date.now()+Math.max(1,Math.min(90,+$('tm-m').value||1))*60000;(function t(){var s=Math.max(0,Math.round((end-Date.now())/1000));show(s);if(!s){clearInterval(tm);$('tm-out').textContent='Time. Stop and share.'}})();tm=setInterval(function(){var s=Math.max(0,Math.round((end-Date.now())/1000));show(s);if(!s){clearInterval(tm);$('tm-out').textContent='Time. Stop and share.'}},500)});
$('tm-stop').addEventListener('click',function(){clearInterval(tm)});
var ac;$('ws-play').addEventListener('click',function(){try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();ac.resume();var k=+$('ws-d').value/10,n=ac.sampleRate,b=ac.createBuffer(1,n,n),x=b.getChannelData(0);for(var i=0;i<n;i++){var e=Math.min(1,i/800,(n-i)/800);x[i]=.12*e*shape(Math.cos(2*Math.PI*220*i/n),k)}var s=ac.createBufferSource();s.buffer=b;s.connect(ac.destination);s.start()}catch(err){$('ws-t').textContent='Audio is not available in this browser.'}});
})();'''
page=f'''<title>Creativity: Distortion as a Genre</title><style>{css}</style>
<header class="topbar"><button class="nav-btn" id="navbtn" type="button" aria-controls="sidenav" aria-expanded="false">Contents</button><span class="topbar-title" id="where">Creativity: Distortion as a Genre</span><button class="theme-btn" id="themebtn" type="button">Theme</button><div class="progress" id="progress"></div></header>
<div class="layout"><nav class="sidenav" id="sidenav" aria-label="Contents"><p class="sn-title">Contents <span id="donecount"></span></p><ol>{"".join(nav)}</ol></nav><main class="book">{cover}{front}{"".join(main)}</main></div><script>{js}</script>'''
doc='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Creativity: Distortion as a Genre</title></head><body>'+page.split('</title>',1)[1]+'</body></html>'
os.makedirs(R+"/docs",exist_ok=True); open(R+"/docs/index.html","w").write(doc)
print(len(CH),"chapters",nstud,"studios",len(CAPS),"capstones",len(doc)//1024,"KB")
