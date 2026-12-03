CP={}
CP["I"]=dict(title="Order and symmetry: the other pole",
lead="Distortion is measured from something. Most often that something is an order, and the sharpest kind of order is a symmetry: a change that changes nothing you check.",
body="""## Symmetry stated exactly
A **symmetry** of an object is a transformation that leaves it as it was in every respect under study. A square has eight: four rotations and four reflections. They can be combined and undone, which makes them a **group**. Hermann Weyl's Symmetry (1952) traces the idea from ornament to abstract algebra.
Order is wider than symmetry. A queue, an alphabet and a causal story are ordered without being mirror images. In this book **order** means a rule that lets you predict one part from another, and **symmetry** is the case where the rule is a transformation of the whole onto itself.
## Mirror fields of the card
| Card field | Symmetry reads it as | Distortion reads it as |
| Reference | the object itself | the thing departed from |
| Transformation | a move that changes nothing checked | a move that changes something checked |
| Invariant | everything under study | a chosen part |
| Measure | zero | greater than zero |
| Warrant | rest, memory, trust | tension, notice, feeling |
| Disclosure | the rule is visible in the object | the rule may need to be told |
## Three positions, not two
Perfect order gives no surprise. Noise gives nothing to predict. Distortion needs both: enough order to say what has moved. This is why the two poles are studied together in every section that follows.
> Symmetry is not the same as goodness, and distortion is not its failure. Each is a tool, and each can be imposed on people who did not ask for it.""",
lab="Counting the symmetries a shape keeps",
code='''import numpy as np, matplotlib.pyplot as plt
rot=lambda a:np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
ref=lambda a:np.array([[np.cos(2*a),np.sin(2*a)],[np.sin(2*a),-np.cos(2*a)]])
D4={**{f"rot {90*k}":rot(k*np.pi/2) for k in range(4)},**{f"mirror {45*k}":ref(k*np.pi/4) for k in range(4)}}
def kept(P):
    P=P-P.mean(0)
    return [n for n,M in D4.items() if all(np.linalg.norm(P-q,axis=1).min()<1e-8 for q in P@M.T)]
shapes={"square":[(1,1),(-1,1),(-1,-1),(1,-1)],"rectangle":[(1.5,1),(-1.5,1),(-1.5,-1),(1.5,-1)],
        "trapezium":[(.7,1),(-.7,1),(-1.5,-1),(1.5,-1)],"pushed":[(1.6,1.3),(-.7,1),(-1.5,-1),(1.2,-.8)]}
fig,ax=plt.subplots(1,4,figsize=(9,2.5))
for a,(n,s) in zip(ax,shapes.items()):
    P=np.array(s,float); k=kept(P); print(f"{n:10s} keeps {len(k)} of 8: {', '.join(k)}")
    Q=np.vstack([P,P[0]]); a.plot(*Q.T,color="#1F3A5F"); a.set_title(f"{n}: {len(k)}"); a.set_aspect("equal"); a.axis("off")
plt.tight_layout(); plt.savefig("fig.svg")''',
note="The count falls 8, 4, 2, 1. The last shape keeps only the move that does nothing, yet it is still recognisably a distorted square.")
CP["II"]=dict(title="Order and symmetry in literature",
lead="Before a text can bend, it has to set a pattern: a metre, a parallel, a return. Literary symmetry is built in time, so the reader completes it from memory.",
body="""## Forms of order
**Parallelism** repeats a grammatical shape with new content; Roman Jakobson treated it as central to poetic language. **Chiasmus** reverses it, ABBA. A **palindrome** reads the same backwards. **Ring composition** arranges episodes A B C B A around a turning point; Mary Douglas studied it in Thinking in Circles (2007). Metre, rhyme scheme and the stanza are orders of sound.
## Face to face
| Order | Its distortion | What the reader feels |
| Metre | substituted or dropped beat | a stumble that marks a word |
| Parallelism | a third item that breaks the shape | surprise, often comedy |
| Ring composition | a return with one changed detail | measure of what has happened |
| Chronology | analepsis and prolepsis | curiosity, reassembly |
| Plain naming | defamiliarisation | renewed attention |
| Dictionary sense | nonsense under firm grammar | play with form |
## A pair of original lines
Symmetric: we shape the rules, and the rules shape us. Distorted: we shape the rules, and the rules send an invoice. The first closes the mirror. The second sets it up in order to break it.""",
lab="Palindrome, ring and the broken return",
code='''import re, matplotlib.pyplot as plt
def pal(s): t=re.sub(r"[^a-z]","",s.lower()); return t==t[::-1]
def mirror_score(seq): n=len(seq); return sum(seq[i]==seq[n-1-i] for i in range(n//2))/(n//2)
print("letters mirrored:",pal("Never odd or even"))
words="we shape rules and rules shape we".split()
print("word mirror:",mirror_score(words))
rings={"closed ring":"A B C D C B A","changed return":"A B C D C B E","unravelled":"A B C D E F G"}
fig,ax=plt.subplots(figsize=(7,2.8))
for k,(n,r) in enumerate(rings.items()):
    s=r.split(); print(f"{n:15s} {r}   mirror score {mirror_score(s):.2f}")
    for i,c in enumerate(s):
        ok=s[len(s)-1-i]==c
        ax.scatter(i,-k,s=420,color="#0E7C7B" if ok else "#E8A317"); ax.text(i,-k,c,color="white",ha="center",va="center")
    ax.text(-1,-k,n,ha="right",va="center")
ax.set_xlim(-3.6,6.6); ax.set_ylim(-2.6,.6); ax.axis("off"); plt.tight_layout(); plt.savefig("fig.svg")''',
note="Teal marks have a partner in the mirror position. A changed return keeps most of the ring, which is what lets the change be heard.")
CP["III"]=dict(title="Order and symmetry in mathematics",
lead="Mathematics defines symmetry first and measures distortion against it. The isometry is the zero of the scale.",
body="""## Groups and what they forbid
The symmetries of a figure form a group. On a flat plane, repeating patterns fall into exactly 17 wallpaper groups and strip patterns into 7 frieze groups; Evgraf Fedorov enumerated the 17 in 1891. A repeating lattice admits rotations only of order 2, 3, 4 and 6. Order here is not taste: five-fold repetition across a lattice is impossible.
Emmy Noether's theorem (1918) ties continuous symmetries of physical laws to conserved quantities. Where a symmetry holds, something is kept.
## Face to face
| Order | Its distortion | The exact difference |
| Isometry | bi-Lipschitz map | distortion 1 against greater than 1 |
| Flat plane | curved surface | zero against non-zero curvature |
| Lattice symmetry | quasi-periodic tiling | translation lost, long-range order kept |
| Linear system | non-linear system | superposition holds or fails |
| Periodic orbit | chaotic orbit | prediction persists or decays |
## Symmetry breaking
A small asymmetric term added to a symmetric object usually destroys all its exact symmetries at once, while a measure of near-symmetry changes smoothly. The yes-or-no view and the how-much view are both needed.""",
lab="Breaking a five-fold rosette, and the lattice rule",
code='''import numpy as np, matplotlib.pyplot as plt
th=np.linspace(0,2*np.pi,2000,endpoint=False)
def r(e): return 1+.3*np.cos(5*th)+e*np.cos(th)
def err(v,n=5): return float(np.sqrt(np.mean((v-np.roll(v,len(th)//n))**2)))
fig,ax=plt.subplots(1,3,figsize=(8,2.8),subplot_kw={"projection":"polar"})
for a,e in zip(ax,(0,.1,.35)):
    print(f"break {e:4.2f}: five-fold error {err(r(e)):.4f}")
    a.plot(th,r(e),color="#0E7C7B"); a.set_title(f"break {e}"); a.set_xticks([]); a.set_yticks([])
plt.tight_layout(); plt.savefig("fig.svg")
ok=[n for n in range(1,13) if abs(2*np.cos(2*np.pi/n)-round(2*np.cos(2*np.pi/n)))<1e-9]
print("rotation orders a lattice allows:",ok)''',
note="The error is zero only for the unbroken rosette and grows in proportion to the added term. The trace test returns orders 1, 2, 3, 4 and 6.")
CP["IV"]=dict(title="Order and symmetry in art",
lead="Grids, mirrors, tilings and single-point perspective give the eye a rule. The artist who distorts is usually working on top of one.",
body="""## Forms of order
Threshold drawings called **rangoli** and **kolam** are often organised on dot grids with mirror or rotational symmetry. Geometric ornament in Islamic architecture builds wide fields from compass-and-straightedge repeats. Renaissance linear perspective orders depth around vanishing points. Proportion systems order the body.
Claims that great works secretly obey the golden ratio are often made by fitting lines after the fact. Treat such a claim as a hypothesis and ask what was measured and what could have disproved it.
## Face to face
| Order | Its distortion | What changes for the viewer |
| Single-point perspective | anamorphosis | the right place to stand moves |
| Canon of proportion | elongation, caricature | character replaces norm |
| One viewpoint | Cubist facets | time and movement enter |
| Local colour | Expressionist colour | feeling replaces description |
| Pixel grid | glitch | the medium becomes visible |
| Bilateral symmetry | one broken side | the eye goes to the break |
## The deliberate flaw
An exact repeat can become invisible. One altered cell makes the rule of all the others noticeable. The distortion serves the symmetry as much as it opposes it.""",
lab="A dot-grid knot, whole and broken",
code='''import numpy as np, matplotlib.pyplot as plt
t=np.linspace(0,2*np.pi,1600,endpoint=False)
z=(1.0*np.exp(1j*t)+.55*np.exp(-3j*t)+.2*np.exp(5j*t))        # an original four-fold curve
def broken(a): return z*(1+a*np.exp(-np.angle(z)**2*20))
def score(w):
    q=1j*w; return float(np.mean([np.abs(w-p).min() for p in q[::8]]))
fig,ax=plt.subplots(1,3,figsize=(8,2.9))
dots=[(x,y) for x in np.linspace(-1.5,1.5,5) for y in np.linspace(-1.5,1.5,5)]
for a,k in zip(ax,(0,.25,.7)):
    w=broken(k); print(f"flaw {k:4.2f}: quarter-turn mismatch {score(w):.3f}")
    a.scatter(*zip(*dots),s=6,color="#999"); a.plot(w.real,w.imag,color="#1F3A5F" if k==0 else "#0E7C7B",lw=1.4)
    a.set_title("whole" if k==0 else f"flaw {k}"); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.2,3.3); a.set_ylim(-2.2,2.2)
plt.tight_layout(); plt.savefig("fig.svg")''',
note="Z multiplied by i is a quarter turn. The whole curve maps onto itself; the mismatch rises with the flaw, which is concentrated in one direction.")
CP["V"]=dict(title="Order and symmetry in music",
lead="Music repeats, returns, mirrors and cycles. Its distortions are heard because the ear has already predicted the order.",
body="""## Symmetries of a melody
**Transposition** shifts every pitch alike. **Inversion** turns intervals upside down. **Retrograde** plays backwards. Machaut's rondeau Ma fin est mon commencement, from the fourteenth century, builds retrograde into its design. Haydn's Symphony No. 47 (probably 1772) has a minuet whose second part is the first reversed. Bach's Musical Offering (1747) includes a crab canon. Olivier Messiaen described modes of limited transposition, scales symmetric within the octave.
## A symmetry bought with distortion
Equal temperament gives every key the same interval sizes: perfect symmetry under transposition. It buys this by moving the fifths and thirds away from their simple ratios. Order in one respect is distortion in another. Always ask: symmetric with respect to what?
## Face to face
| Order | Its distortion | What the listener hears |
| Pure ratio | tempering | beating |
| Home key | chromaticism, delayed return | tension |
| Steady beat | rubato, swing, phase | pull against the pulse |
| Sine wave | clipping | new harmonics |
| Tala cycle | cross-rhythm landing on sam | risk, then arrival |
| Palindrome | altered return | memory corrected |""",
lab="Four mirrors of a motif, and the price of equal keys",
code='''import numpy as np, wave
m=[0,4,7,5,2]                                   # an original motif in semitones
I=lambda s:[2*s[0]-x for x in s]; R=lambda s:s[::-1]
print("motif",m); print("retrograde",R(m)); print("inversion",I(m)); print("retrograde of inversion",R(I(m)))
pal=m+R(m); print("motif plus retrograde is a palindrome:",pal==pal[::-1])
equal=[700]*12; pure=[701.955]*11; pure.append(8400-sum(pure))
for n,f in (("equal temperament",equal),("eleven pure fifths",pure)):
    print(f"{n:19s} fifth sizes {min(f):.2f} to {max(f):.2f}  spread {max(f)-min(f):.2f} cents  furthest from pure {max(abs(x-701.955) for x in f):.2f}")
fs=11025
def note(s,d=.28):
    t=np.arange(int(fs*d))/fs; hz=261.63*2**(s/12)
    return (np.sin(2*np.pi*hz*t)+.3*np.sin(4*np.pi*hz*t))*np.minimum(1,np.minimum(t,d-t)/.02)
ordered=np.concatenate([note(s) for s in pal])
bent=pal.copy(); bent[7]-=.5; lengths=[.28]*10; lengths[7]=.55; lengths[8]=.15
broken=np.concatenate([note(s,d) for s,d in zip(bent,lengths)])
x=np.r_[ordered,np.zeros(fs//2),broken]; x=(x/abs(x).max()*.75*32767).astype(np.int16)
with wave.open("out.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(fs); w.writeframes(x.tobytes())''',
note="You hear the palindrome first, then the same line with one note lowered by a quarter tone and held long. Equal temperament has zero spread; the pure-fifth tuning keeps eleven fifths exact and makes one badly narrow.")
CP["VII"]=dict(title="Order and symmetry in design",
lead="Grids, modules and consistent behaviour are design's order. A good exception is legible because the rule around it is firm.",
body="""## Forms of order
A layout **grid** aligns elements. A **modular scale** relates sizes by one ratio. **Consistency** makes the same action look and behave alike everywhere. A **design system** records these so that many hands keep one order.
## Face to face
| Order | Distortion | The question |
| grid | one element breaks it | does the eye go where help is needed |
| modular scale | an oversized heading | which level did it skip, and why |
| consistent control | a special warning style | is it rare enough to stay special |
| symmetry of choice | a favoured button | who benefits |
## Note on scope
Chapters 19 to 21 were written for literature, mathematics, art and music. Design can use the same card, but its audience is a user with a task, so add a usability test to any measure.""",
lab="A modular scale and one deliberate break",
code='''import numpy as np, matplotlib.pyplot as plt
base,ratio=12,1.25
sizes=[base*ratio**k for k in range(5)]
fig,ax=plt.subplots(1,2,figsize=(7,2.8))
for a,(n,s) in zip(ax,(("on the scale",sizes),("one break",sizes[:4]+[sizes[4]*1.8]))):
    r=np.array(s[1:])/np.array(s[:-1]); print(f"{n:13s}",[round(v,1) for v in s],"ratios",[round(float(v),2) for v in r])
    y=0
    for i,v in enumerate(s): a.add_patch(plt.Rectangle((0,y),v*2,v*.55,color="#E8A317" if abs(v-sizes[i])>.1 else "#1F3A5F")); y+=v*.75
    a.set_xlim(0,110); a.set_ylim(0,130); a.set_title(n,fontsize=10); a.axis("off")
plt.tight_layout(); plt.savefig("fig.svg")''',
note="Every ratio is 1.25 until the last, which becomes 2.25. One number tells you exactly where the order was broken.")
CP["VI"]=dict(title="Between order and noise",
lead="Place the two poles of this book on one line, with distortion between exact repetition and the unpredictable, and then ask what the line leaves out.",
body="""## A measure, and its limits
George Birkhoff's Aesthetic Measure (1933) proposed M = O/C: order divided by complexity. It is a bold attempt and a warning. Its result depends on how order and complexity are counted, and a high score for a square does not settle what moves anyone.
File compression offers a modest proxy. A strictly repeating sequence compresses greatly, a random one hardly at all, and a repeated pattern with a few alterations sits between. Compression measures regularity. It does not measure meaning or warrant.
## The juxtaposition in each art
| Art | Order and symmetry | Distortion | What each needs from the other |
| Literature | metre, parallel, ring | exaggeration, reorder, constraint | a pattern to break; a break to show the pattern |
| Mathematics | group, isometry, lattice | stretch, curvature, non-linearity | a zero for the measure |
| Art | grid, mirror, perspective | anamorphosis, caricature, glitch | a norm the eye holds |
| Music | ratio, return, cycle | tempering, bend, clipping | a prediction in the ear |
## The ethics of order
Symmetry can also deceive. A tidy diagram can suggest a balance of evidence that does not exist; an "average" face can be presented as the right one. Apply the disclosure field to order too.""",
lab="From repetition to noise",
code='''import numpy as np, zlib, matplotlib.pyplot as plt
rng=np.random.default_rng(0); motif=np.array(list(b"ABCDCBA ")); base=np.tile(motif,500)
def ratio(p):
    s=base.copy(); hit=rng.random(len(s))<p; s[hit]=rng.choice(motif,hit.sum())
    return len(zlib.compress(bytes(s.tolist()),9))/len(s)
P=np.linspace(0,1,21); V=[ratio(p) for p in P]
for p in (0,.05,.25,1): print(f"altered {p:4.2f}: compressed size {ratio(p):.3f} of original")
plt.figure(figsize=(7,2.8)); plt.plot(P,V,"o-",color="#0E7C7B"); plt.xlabel("fraction of symbols redrawn"); plt.ylabel("compressed / original"); plt.tight_layout(); plt.savefig("fig.svg")''',
note="The size rises from near zero for exact repetition towards a plateau for noise. The line cannot tell a meaningful alteration from a random one of the same amount.")
# chapter: (order, distortion, what breaks, what survives, try both)
CP["VIII"]=dict(title="Order and symmetry in wit",
lead="Wit leans on order: a rhythm of three, a mirrored sentence, a setup that keeps its promise until the last moment.",
body="""## Forms of order
The **rule of three** sets a pattern with two items so that the third can keep it or leave it. **Chiasmus** mirrors word order. A **setup** is an order the listener builds for you.
## Face to face
| Order | Distortion | The question |
| two alike items | a third that swerves | is it far enough to notice and near enough to belong |
| mirrored sentence | meaning turns over | does the second half earn the mirror |
| a promise kept | a literal reading | can the listener rebuild the rule |
## Symmetry and its break
Mirror the words and the sense need not mirror. That mismatch is much of the pleasure: "I once drew maps to find the town. Now the town moves to find my maps." """,
lab="A rule of three, measured",
code='''import numpy as np, matplotlib.pyplot as plt
# invented features: (edible 0-1, size in metres)
sets={"keeps the pattern":[("mango",1,.10),("banana",1,.18),("guava",1,.08)],"swerves":[("mango",1,.10),("banana",1,.18),("ladder",0,2.0)]}
fig,ax=plt.subplots(1,2,figsize=(7,2.6),sharey=True)
for a,(n,items) in zip(ax,sets.items()):
    v=np.array([i[1:] for i in items]); d=np.linalg.norm(v-v[:2].mean(0),axis=1)
    print(f"{n:18s} distance of third from the first two: {d[2]:.2f}")
    a.bar([i[0] for i in items],d,color=["#1F3A5F","#1F3A5F","#E8A317"]); a.set_title(n,fontsize=10)
ax[0].set_ylabel("distance from pattern"); plt.tight_layout(); plt.savefig("fig.svg")''',
note="The number shows that the third item left the pattern, not that the line is funny. A swerve to anything at all would score high.")
CHP=[
("A face with its proportions","The same face bulged","Equal distances","Arrangement of features","Draw a mirror-symmetric mask, then move one eye; list what a viewer still predicts"),
("A genre as a stable set of rules","A mode that bends many genres","Fixed boundaries","Recognisable family likeness","Write one rule a strict genre would keep and one a distorting mode would break"),
("Proportion and decorum","Hyperbole and grotesque","Scale and boundaries of bodies","Sentence logic","Describe a feast in balanced clauses, then swell one clause tenfold"),
("Chronology and a trusted voice","Analepsis and an unreliable narrator","Sequence and trust","Checkable events","Tell five events in order, then as a ring that returns changed"),
("Grammar, spelling and metre","Nonsense and constraint","Reference or the alphabet","Syntax and sound pattern","Write a four-beat couplet, then rewrite it without the letter e"),
("Habit and natural law","Estrangement, magic, dystopia","Expectation","Consistency of the new rule","Describe a morning routine as a perfect cycle, then change one law"),
("Isometry","Embedding with distortion above 1","Equality of distances","The metric being approximated","Draw a triangle exactly, then force it onto a line"),
("The sphere's full rotational symmetry","A flat projection","Some distances, areas or angles","The chosen property","List which symmetries of the globe survive on a Mercator sheet"),
("Euclidean motions","Shear, swirl, hyperbolic scaling","Length, then angle","Topology","Apply a rotation and a swirl to one grid and name the invariant of each"),
("Linearity and periodicity","Clipping, aliasing, chaos","Superposition and predictability","Spectral or attractor structure","Compare a sine with its clipped form over one period: which symmetries remain"),
("Single-point perspective seen head on","Anamorphosis","The expected viewpoint","Projective straightness","Draw a square grid, then its ground anamorphosis; check lines stay straight"),
("Bilateral symmetry and an average","Elongation and caricature","Proportion","Identity of the sitter","Mirror one half of an invented face, then exaggerate the asymmetry"),
("One viewpoint","Many viewpoints in one frame","A single projection","Which parts join","Draw a symmetric vase from front and above in one outline"),
("The pixel grid and registration","Row shifts and channel offsets","Alignment","Date, venue, shape","Make a tiled poster, then glitch exactly one tile"),
("Equal steps or pure ratios","The comma spread or left in a wolf","Either purity or sameness of keys","Octave and note names","Play one fifth in both systems and say symmetric with respect to what"),
("Consonance and the home pitch","Dissonance and bent notes","Rest","The tonic as reference","Write a mirror phrase around the tonic, then bend its turning note"),
("Metre and cycle","Rubato, swing, phase","Equal durations","Downbeat or process","Clap a rhythmic palindrome, then stretch its centre and still land"),
("The sine wave","Clipping and tape manipulation","Spectral purity","Fundamental and rhythm","Clip symmetrically and asymmetrically; compare odd and even harmonics"),
("A common ordinal scale","Domain-specific measures","Comparability","Each measure within its art","Rank four works by symmetry and by distortion separately; note where ranks do not mirror"),
("Faithful axes and honest provenance","Cut axes and synthetic voices","Trust","The look of evidence","Show how a neat symmetric layout could also mislead"),
("A fitted rule that predicts","The same rule drifting, or small strains inside an exact one","Exactness","Enough regularity to predict unseen material","Take one studio piece; name an order within its distortion and a distortion within its order"),
("An even grid of equal actions","One enlarged and nearer target","Equality","The set of actions","Lay six actions out evenly, then by use; name who loses"),
("True geometry of the letters","Lengthened or overshooting forms","Measured equality","Apparent shape from one viewpoint","Draw a word true and corrected; view both from the floor mark"),
("A uniform scale","A fisheye or cartogram","Distance","Order, neighbourhood or share","Show one network both ways and ask for a distance and a neighbour"),
("Equal effort to accept and refuse","Friction and salience steered","Fair choice","The appearance of choice","Draw join and leave side by side, then make them match"),
("One expected reading","A second reading from the same letters or sound","Single meaning","Letters or sound","Write the plain line and the doubled one; ask which came first to a listener"),
("A steady pattern in time","One displaced or louder event","Predictability","The pattern before and after","Perform it straight, then with the break"),
("A rule used within its condition","The rule used outside it","Validity","The look of logic","Write the valid version beside the false one"),
("Even respect for all present","A joke with a target","Safety for the target","The shared frame, if all accept it","Rewrite the line with no person as its butt and compare")]
CAPORD=["The true street grid and its constant scale","Ordinary naming and an unbent drone","The globe's equal areas and symmetry","Rhymed or parallel lyric and a full scale with a mirrored phrase","An agreed average and a balanced column","A chronological, honest account","The circle of fifths that closes exactly in equal temperament","A strict modular poster grid","The faithful chart and the unaltered quotation","A fixed rule book applied alike to every work"]
