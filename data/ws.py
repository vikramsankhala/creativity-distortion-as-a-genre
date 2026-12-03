HEAD='''import numpy as np, matplotlib.pyplot as plt
N,T,A,G="#1F3A5F","#0E7C7B","#E8A317","#9aa5b1"
'''
M=[]
def mod(**k): M.append(k)
# x = (kind, name, brief, done when)
mod(t="See the order before you bend it",ch=[1,2],lead="Every useful distortion starts from an accurate account of what is there. This module trains the audit.",
tech="""## The technique: the order audit
List what is ordered in your starting object: sequence, spacing, symmetry, naming, rhythm, roles. Mark each as **must keep**, **may bend** or **nobody needs it**. Then fill the Reference and Invariant fields of the Distortion Card.
## Moves
1. Describe the object as a stranger would, with no purpose words.
2. Find five regularities.
3. Ask a real user which one they rely on.
4. Choose one regularity to sacrifice and one to protect.""",
real=("Harry Beck and the Underground diagram","Harry Beck, a draughtsman for the London Underground, drew a diagram that gave up true geography and distance to make lines and interchanges clear, drawing on the manner of circuit diagrams. The first design of 1931 was turned down, and a pocket edition appeared in January 1933. In card terms: reference, the geographic network; invariant, order of stations and connections; sacrificed, distance and direction.",[("Transport for London: Harry Beck's Tube map","https://tfl.gov.uk/corporate/about-tfl/culture-and-heritage/art-and-design/harry-becks-tube-map"),("London Museum: How Harry Beck revolutionised the Tube map","https://www.londonmuseum.org.uk/collections/london-stories/harry-beck-revolutionised-tube-map/")]),
case=("A fictional hospital in Vashi wants clearer wayfinding. Facilitator Nisha Rao runs the audit.",[("Audit","Corridors, floor numbers, colour of doors, order of departments on a visit"),("Rely on","Patients rely on the order of visits: register, wait, consult, test, pay"),("Sacrifice","True floor plan"),("Protect","Visit order and turn directions"),("Result","A line diagram of a visit, tested with ten visitors before printing")]),
ex=[("Solo","Commute audit","Draw your daily route to scale from memory. Then redraw it keeping only decisions you make.","A friend can follow the second drawing"),("Pair","Receipt autopsy","List every ordering rule on a shop receipt. Decide which a customer uses.","Each rule marked keep, bend or drop"),("Group","Meeting as a map","Draw your weekly meeting as a transit line with interchanges.","The team agrees on one station to remove")],
sample="For the commute: kept turn order and one landmark per turn; dropped distance. A friend failed at one roundabout, so exit number went back in as an invariant.",
debrief=["Which order did you not notice until you drew it?","Who relies on something you were ready to remove?"],
fig='''fig,ax=plt.subplots(1,2,figsize=(8,3))
geo=np.array([(0,0),(.7,.5),(.9,1.6),(1.8,1.9),(3.4,1.7),(3.6,.6),(4.9,.2)]); sch=np.array([(i,min(i,2)*.5) for i in range(7)],float)
for a,P,t in zip(ax,(geo,sch),("where the invented stops are","what a rider needs")):
    a.plot(*P.T,"-o",color=T,lw=4,ms=8,mfc="white")
    for i,p in enumerate(P): a.annotate("ABCDEFG"[i],p,(0,9),textcoords="offset points",ha="center")
    a.set_title(t,fontsize=10); a.axis("off"); a.margins(.12)''')
mod(t="Diverge: make many before you judge",ch=[2],lead="Quantity gives distortion something to select from. How you collect ideas changes how many you get.",
tech="""## The technique: write first, talk second
**Alternative uses:** pick an object and list uses against a clock. **Brainwriting:** each person writes three ideas, passes the sheet, and builds on the ones received. Judgement waits for Module 12.
## Moves
1. State the question as one sentence beginning How might we.
2. Five silent minutes, alone.
3. Three rounds of passing sheets.
4. Cluster, without deleting.""",
real=("What the experiments found about brainstorming aloud","Diehl and Stroebe reported in 1987 that people working alone and then pooled produced more ideas than interacting groups, and traced much of the loss to waiting for a turn to speak. Later work by Rietzschel, Nijstad and Stroebe cautioned that producing more does not by itself lead to better selection. The design response: write in parallel, then discuss.",[("Diehl and Stroebe (1987), Productivity loss in brainstorming groups","https://homepages.se.edu/cvonbergen/files/2013/01/Productivity-Loss-In-Brainstorming_Toward-the-Solution-of-a-Riddle.pdf"),("Rietzschel, Nijstad and Stroebe (2006), Productivity is not enough","https://research.rug.nl/en/publications/productivity-is-not-enough-a-comparison-of-interactive-and-nomina/")]),
case=("A fictional library in Belapur asks how it might draw in working adults.",[("Silent round","Six people, 31 distinct ideas"),("Pass 1","Evening desk becomes evening desk with phone pickup"),("Pass 2","Pickup moves to the railway station"),("Cluster","Hours, places, formats, social"),("Next","All four clusters go to distortion operators")]),
ex=[("Solo","Thirty uses","List thirty uses for a bus ticket in eight minutes. Mark which uses bend size, material or context.","Thirty written, bends marked"),("Pair","Alone versus aloud","Spend five minutes separately, then five talking, on two similar questions. Count distinct ideas.","Both counts reported, with one limit of your test"),("Group","6-3-5 sheet","Six people, three ideas, five-minute rounds.","Every sheet shows at least one chain of building")],
sample="Bus ticket: bookmark (context), origami boat (shape), a 2 metre poster of one ticket (scale), ticket read as a poem (genre).",
debrief=["Which idea only appeared after someone else's?","What did you censor, and why?"],
fig='''fig,ax=plt.subplots(figsize=(6,3.4)); k=6; ang=np.linspace(np.pi/2,np.pi/2-2*np.pi,k,endpoint=False); P=np.c_[np.cos(ang),np.sin(ang)]
for i,p in enumerate(P):
    ax.annotate("",P[(i+1)%k]*.97,p*.97,arrowprops=dict(arrowstyle="->",color=A,shrinkA=22,shrinkB=22,connectionstyle="arc3,rad=-.25",lw=2))
    ax.scatter(*p,s=1100,color=N); ax.text(*p,f"P{i+1}",color="white",ha="center",va="center")
ax.text(0,0,"3 ideas\\nthen pass",ha="center",va="center"); ax.set_aspect("equal"); ax.axis("off"); ax.margins(.18)''')
mod(t="Operators: seven ways to bend one thing",ch=[1,9],lead="An operator is a named transformation. Naming it makes distortion repeatable.",
tech="""## The technique: SCAMPER written on the card
| Operator | Question | Card reading |
| Substitute | What can be swapped? | transform one part |
| Combine | What can be merged? | two references |
| Adapt | What else is like this? | borrowed order |
| Modify | What can be stretched or shrunk? | change a measure |
| Put to other use | Where else could it act? | change of reference frame |
| Eliminate | What can go? | drop a non-invariant |
| Reverse | What can run backwards? | invert an order |
## Rule
Apply one operator at a time and write the invariant before judging.""",
real=("From a long checklist to a short word","Alex Osborn's Applied Imagination (1953) offered a checklist of idea-provoking questions. Bob Eberle arranged such prompts into the mnemonic SCAMPER in his 1971 book of games for developing imagination.",[("SCAMPER, origin summary","https://www.wikiwand.com/en/articles/SCAMPER"),("Cambridge IfM: Osborn's checklist","https://www.ifm.eng.cam.ac.uk/research/dmg/tools-and-techniques/osborns-checklist")]),
case=("A fictional tiffin service wants to refresh its lunch box.",[("Substitute","Printed menu becomes a smell strip"),("Modify","One compartment made three times larger on Fridays"),("Eliminate","No lid label; colour of band instead"),("Reverse","Dessert packed on top, opened first"),("Invariant","Food stays separate and leak-free")]),
ex=[("Solo","Seven bends","Run all seven operators on an umbrella.","Seven results, each with an invariant"),("Pair","Guess the operator","One shows a bent sketch; the other names operator and reference.","Four of five guessed"),("Group","Double operator","Apply two operators in both orders.","The team states whether order mattered")],
sample="Umbrella, Reverse: it opens upward to collect rain for a plant. Invariant: folds to carry. Reference stays recognisable.",
debrief=["Which operator did you avoid?","Where did the object stop being itself?"],
fig='''names="Substitute Combine Adapt Modify Other-use Eliminate Reverse".split(); fig,ax=plt.subplots(figsize=(6,4),subplot_kw={"projection":"polar"})
th=np.linspace(0,2*np.pi,7,endpoint=False); ax.bar(th,1,width=.8,color=[T,N]*3+[A]); ax.set_xticks(th,names); ax.set_yticks([]); ax.grid(False); ax.spines["polar"].set_visible(False); ax.set_theta_zero_location("N"); ax.set_theta_direction(-1)''')
mod(t="Exaggerate: push one feature past reason",ch=[3,12],lead="Hyperbole and caricature find the idea inside a feature by making it far too large.",
tech="""## The technique: the exaggeration ladder
Choose one measurable feature. Multiply it by 2, 10 and 100, and divide it by the same. At each rung write what breaks, what becomes possible and what a person would feel. Then walk back down to a buildable version that keeps the insight.
## Moves
1. Name the feature and its unit.
2. Write all six rungs, including the absurd ones.
3. Circle the rung where something new appears.
4. Translate it back.""",
real=("Ordinary requests, enlarged","Service designers often study extreme users, such as a person carrying a child and luggage at once, because their difficulty magnifies a fault others tolerate. Treat this as a practice to try and test, and recruit such users with care and consent.",[]),
case=("A fictional bank branch studies its queue. Feature: waiting time, now 20 minutes.",[("x10","200 minutes: people would need food, work space and a way to leave"),("x100","Days: the queue must become an appointment that travels with you"),("/10","2 minutes: forms must be done before arrival"),("/100","12 seconds: no counter at all"),("Built","Forms completed by phone, token with a real time window")]),
ex=[("Solo","Ladder your inbox","Take the number of daily messages through six rungs.","One buildable change named"),("Pair","Caricature a service","Draw a service with one feature hugely enlarged. No real person is drawn.","Partner names the service"),("Group","Satire to proposal","Write a mock announcement that exaggerates a team habit, then a serious fix.","Everyone agrees the target is a habit, not a colleague")],
sample="Inbox x100: nobody can read, so every message must state in its subject whether action is needed. Built version: a three-word prefix rule for one team.",
debrief=["Which rung was most useful?","Could the exaggeration hurt someone if seen out of context?"],
fig='''f=[.01,.1,1,10,100]; fig,ax=plt.subplots(figsize=(7,2.8))
for i,v in enumerate(f):
    r=.12+.17*i
    ax.add_patch(plt.Circle((i,0),.12,color=N)); ax.add_patch(plt.Rectangle((i-.03,.12),.06,r,color=A)); ax.text(i,-.35,f"x{v:g}",ha="center")
ax.set_xlim(-.5,4.5); ax.set_ylim(-.5,1.05); ax.set_aspect("auto"); ax.axis("off"); ax.set_title("one feature, five rungs (drawing not to scale)",fontsize=10)''')
mod(t="Constrain: take something away on purpose",ch=[5,17],lead="A tight rule removes the first answer, which is usually the most ordinary one.",
tech="""## The technique: the constraint ladder
Choose a rule you can check mechanically: a word budget, a missing letter, one colour, three notes, ten minutes, no new purchases. Start loose and tighten once. Keep a log of what the rule forced you to invent.
## Test of a good constraint
It can be checked, it blocks the habitual move, and it still leaves more than one solution.""",
real=("Fifty words","Dr. Seuss wrote Green Eggs and Ham, published in August 1960, after his editor Bennett Cerf bet him fifty dollars that he could not write an engaging children's book using only fifty distinct words.",[("Green Eggs and Ham, publication history","https://en.wikipedia.org/wiki/Green_Eggs_and_Ham")]),
case=("A fictional safety team must rewrite a fire notice that nobody reads.",[("Rule 1","At most 30 words"),("Rule 2","Only words of one or two syllables where possible"),("Forced move","The verb comes first on every line"),("Check","Five readers act correctly after ten seconds"),("Kept","Statutory wording is left in full beside it, not replaced")]),
ex=[("Solo","Twenty-word story","Tell a complete event using at most twenty distinct words.","A script or a hand count confirms the limit"),("Pair","Three-note signature","Compose a notification sound from three pitches.","Partner sings it after two hearings"),("Group","No-slide briefing","Explain a plan with one A4 sheet and four minutes.","Listeners restate the decision needed")],
sample="Ran to the gate. The gate was shut. I sat. The gate sat. At six it let me in, and I let it be a gate again. (Count your distinct words and compare.)",
debrief=["What did the rule force that you would not have chosen?","When did the rule start to cost more than it gave?"],
fig='''fig,ax=plt.subplots(figsize=(7,2.8)); lv=["free","30 words","one syllable","verb first","no negatives"]; opts=[100,55,32,20,13]
ax.barh(lv[::-1],opts[::-1],color=T); ax.set_xlabel("room left for the habitual answer (illustrative, not measured)"); ax.set_xticks([])''')
mod(t="Make strange: analogy, nature and the far field",ch=[6,8],lead="Look at the familiar through something distant. Then carry back a structure, not a decoration.",
tech="""## The technique: the structure transfer
1. Name your problem as a function: hold, then release; enter without a shock.
2. Find three distant things that do that: an animal, a craft, a ritual.
3. Draw the mechanism of one.
4. Map each part to your problem and mark where the analogy fails.
## Related traditions
Synectics (W. J. J. Gordon) works by making the strange familiar and the familiar strange. Arthur Koestler called the meeting of two unrelated frames bisociation.""",
real=("Burrs and beaks","George de Mestral, a Swiss engineer, looked closely at burdock burrs that clung to his dog and clothes in 1941 and developed the hook and loop fastener; he filed a Swiss patent application in 1951. In a second well-known case, engineer and birdwatcher Eiji Nakatsu is credited with drawing on the kingfisher's beak in reshaping the nose of the 500 Series Shinkansen against tunnel boom, with the shape confirmed by testing and simulation.",[("WIPO: The Velcro IP story","https://www.wipo.int/de/web/ip-advantage/w/stories/the-velcro-ip-story"),("JRPass: why Shinkansen have long noses (a travel company's account)","https://www.jrpass.com/blog/why-do-shinkansen-have-such-long-noses-the-design-story?c=GBP")]),
case=("A fictional school wants parents to read notices.",[("Function","Catch attention, hold, release when done"),("Far field","A burr, a temple bell, a train announcement"),("Mechanism","The bell: one sound, a known hour, silence after"),("Transfer","One notice a week, same day and time"),("Limit","Urgent notices need a separate, rarer signal")]),
ex=[("Solo","Alien field notes","Describe brushing your teeth as an observer who knows no purpose words.","A reader needs two guesses"),("Pair","Nature function card","Draw how one leaf, shell or nest solves a problem you share.","Mechanism and failure point both labelled"),("Group","Forced marriage","Combine your service with a randomly drawn trade.","Three transferable mechanisms listed")],
sample="Queue meets bakery: bread is proofed before the customer arrives. Transfer: prepare the common case in advance. Failure: bread does not complain about privacy, so pre-filled forms need consent.",
debrief=["Did you transfer a mechanism or only a look?","Where does the analogy mislead?"],
fig='''fig,ax=plt.subplots(figsize=(7,2.8))
for x in np.arange(0,5,.5):
    t=np.linspace(0,np.pi*1.45,40); ax.plot(x+.12*np.cos(np.pi-t)+.12,1+.22*np.sin(np.pi-t),color=N,lw=2); ax.plot([x,x],[.45,1],color=N,lw=2)
for x in np.arange(.2,5,.55):
    t=np.linspace(0,np.pi,30); ax.plot(x+.24*np.cos(t),1.57-.5*np.sin(t),color=T,lw=1.5)
ax.plot([-.1,5.3],[.45,.45],color=N,lw=5); ax.plot([-.1,5.3],[1.57,1.57],color=T,lw=5); ax.text(5.5,.45,"hooks",va="center"); ax.text(5.5,1.57,"loops",va="center"); ax.set_xlim(-.2,6.2); ax.set_ylim(.2,1.8); ax.axis("off")''')
mod(t="Reorder time and viewpoint",ch=[4,13,21],lead="Run the story backwards, start after the end, or sit in another chair.",
tech="""## The technique: three reorderings
**Premortem:** assume the work has already failed, then explain how. **Backcasting:** assume success on a date, then write the steps in reverse. **Viewpoint facets:** describe the same moment from four people and join what they see, as a Cubist picture joins views.
## Rule
Keep a checkable list of events so that reordering does not become invention.""",
real=("The premortem","Gary Klein described the project premortem in Harvard Business Review in September 2007: the team is told that the project has failed and is asked to say why. Moving the viewpoint to after the failure gives people room to voice doubts.",[("Klein, Performing a Project Premortem","https://wiki.duraspace.org/download/attachments/104563925/ProjectPremortem.pdf?api=v2")]),
case=("A fictional neighbourhood festival in Kharghar, one month before opening.",[("Premortem","It is the morning after and the festival failed"),("Reasons","Rain; one volunteer held all keys; no quiet area"),("Facets","Child, vendor, resident, sanitation worker"),("New fact","The worker needs the bins placed before the stalls"),("Change","Layout reordered, two key holders, covered quiet tent")]),
ex=[("Solo","Reverse diary","Write yesterday from night to morning with causes pointing backwards.","No event contradicts the forward version"),("Pair","Four chairs","Tell one disagreement you witnessed from two invented viewpoints, with names changed.","Both versions share all checkable events"),("Group","Premortem","Run it on a real plan: silent writing, round-robin, three fixes.","Each fix has an owner and date")],
sample="Premortem reason: nobody knew who could cancel. Fix: one named person, a rain threshold and a time by which the call is made.",
debrief=["What could you say after failure that you could not say before?","Whose viewpoint is still missing?"],
fig='''fig,ax=plt.subplots(figsize=(7,2.6))
for y,l,c,d in ((1,"plan forward",N,1),(0,"premortem: start at failure and walk back",A,-1)):
    x=np.arange(5); ax.scatter(x,[y]*5,s=200,color=c)
    for i in range(4): ax.annotate("",(i+.5+.38*d,y),(i+.5-.38*d,y),arrowprops=dict(arrowstyle="->",color=c,lw=2))
    ax.text(0,y+.28,l,color="#222")
ax.set_xlim(-.4,4.4); ax.set_ylim(-.4,1.6); ax.axis("off")''')
mod(t="Change the geometry: boxes and contradictions",ch=[7,9,10],lead="Treat the problem as a space. List its dimensions, then visit corners nobody has stood in.",
tech="""## The technique: morphological box
Choose three to five independent dimensions. List options under each. Every path through the box is a candidate; four dimensions of four options give 256. Strike impossible pairs, then sample widely.
## The technique: name the contradiction
State what must be both: large and portable, open and private. Try separating in time, in space or by condition. Genrich Altshuller's TRIZ built a method around resolving such contradictions.
## Distance
Measure how far a candidate sits from today's solution by counting the dimensions changed.""",
real=("A method from an astronomer","Fritz Zwicky developed morphological analysis as a systematic way to lay out the combinations of a problem's dimensions. The box on this page is a small application of the idea.",[]),
case=("A fictional street vendor cooperative designs a new cart.",[("Power","pedal, hand, battery, none"),("Opening","side, top, rear, fold-out"),("Shade","umbrella, awning, roof, wall"),("Wash","tank, bottle, public tap, wipe"),("Pick","hand / fold-out / awning / tank: three changes from today")]),
ex=[("Solo","Box your breakfast","Build a 4 by 4 box and cook or sketch one far corner.","Distance from usual breakfast stated"),("Pair","Both at once","Resolve: a notice that is noticed and not annoying.","Separation in time, space or condition shown"),("Group","Random walk","Draw ten random paths and defend the best one.","Impossible pairs recorded")],
sample="Noticed and not annoying: separate by condition. The sign lights only when the floor is wet.",
debrief=["Which dimension did you forget at first?","Was the best path near or far?"],
fig='''rows=["power","opening","shade","wash"]; fig,ax=plt.subplots(figsize=(6,3.2)); pick=[1,3,1,0]
for i,r in enumerate(rows):
    for j in range(4): ax.add_patch(plt.Rectangle((j,3-i),.92,.8,color=A if pick[i]==j else "#dfe6ee"))
    ax.text(-.1,3.4-i,r,ha="right",va="center")
ax.plot([p+.46 for p in pick],[3.4-i for i in range(4)],color=N,lw=2,marker="o"); ax.set_xlim(-1.2,4); ax.set_ylim(-.1,4); ax.axis("off")''')
mod(t="Use the error: accidents, glitches and misuse",ch=[14,18],lead="A failure is a transformation you did not choose. Examine it before you repair it.",
tech="""## The technique: the error harvest
1. Record the fault exactly, with conditions.
2. Make it happen again.
3. Name what it preserves.
4. Ask who might want precisely this.
5. Decide: repair, keep or offer as a choice.
## Safety limit
Never provoke faults in anything that protects people, money or other people's data. Work on copies.""",
real=("A weak glue and a damaged amplifier","At 3M, Spencer Silver developed an unusually weak, reusable adhesive in 1968; his colleague Art Fry later saw a use for it as a bookmark that stayed put, and Post-it Notes went on sale in 1980. For the 1951 recording of Rocket 88, accounts say Willie Kizart's amplifier had been damaged on the way to the studio and patched with newspaper, and producer Sam Phillips kept the sound. Details of the amplifier story vary between tellings.",[("Lemelson-MIT: Art Fry and Spencer Silver","https://lemelson.mit.edu/resources/art-fry-spencer-silver"),("Rocket 88, recording history","https://en.wikipedia.org/wiki/Rocket_88")]),
case=("A fictional print shop in Panvel misregisters a batch of cards by 3 mm.",[("Record","Cyan plate shifted right, humid day"),("Repeat","Reproduced deliberately on scrap"),("Preserves","Names readable at 3 mm, not at 6 mm"),("Who wants it","A theatre group staging a play about memory"),("Decision","Offered as a named finish with a proof")]),
ex=[("Solo","Autocorrect harvest","Collect five wrong suggestions from your own typing and build a line from them.","Source of each recorded"),("Pair","Photocopy drift","Copy a copy eight times.","Name the generation where a stated invariant fails"),("Group","Wrong tool","Use one safe object as another for ten minutes.","One use worth keeping, one rejected with reason")],
sample="By the fifth photocopy the thin rules vanished and the headline gained weight. Idea kept: design the poster to look better after copying.",
debrief=["What made the error valuable to someone?","What would make keeping it irresponsible?"],
fig='''t=np.linspace(0,.01,1000); s=np.sin(2*np.pi*300*t); fig,ax=plt.subplots(figsize=(7,2.6))
ax.plot(t*1000,s,color=G,label="clean"); ax.plot(t*1000,np.tanh(4*s+.6)-.15,color=T,lw=2,label="damaged path (model)"); ax.legend(loc="upper right"); ax.set_xlabel("ms"); ax.set_yticks([])''')
mod(t="Pattern and break: symmetry as a creative tool",ch=[15,16,17,21],lead="Build an order strong enough to be predicted, then place one change where it will mean something.",
tech="""## The technique: three, three, then turn
Establish a motif. Repeat it with a symmetry: mirror, rotate, reverse or transpose. Break it once. Test whether people can say what changed.
## Where to break
Early breaks look like mistakes. Very frequent breaks become noise. Try the break after the pattern has been confirmed at least twice.
## Beyond pictures
The same move works in a speech, a timetable, a dance phrase or a product range.""",
real=("The kolam at the door","In many Indian homes a kolam or rangoli is drawn afresh at the threshold, often on a dot grid with mirrored or rotating forms. Invite practitioners to teach the grid in their own terms, and do not treat a living custom as raw material to be taken.",[]),
case=("A fictional bakery plans a week of window displays.",[("Motif","A loaf, a cup, a flower"),("Symmetry","Mirrored left and right, Monday to Thursday"),("Break","Friday: the cup lies tipped"),("Test","Passers-by asked what changed"),("Learn","The tipped cup was noticed; a changed ribbon was not")]),
ex=[("Solo","Dot-grid pattern","On a 5 by 5 grid draw a four-fold design, then change one stroke.","A viewer finds the stroke"),("Pair","Clap and turn","One claps a palindrome, the other repeats it with one beat moved.","The moved beat is identified"),("Group","Symmetric agenda","Order a meeting as A B C B A.","The closing A answers the opening A")],
sample="Meeting ring: open question, evidence, decision, evidence needed next, open question answered.",
debrief=["How many repeats did the pattern need?","What did the break say?"],
fig='''fig,ax=plt.subplots(1,5,figsize=(8,1.9)); t=np.linspace(0,2*np.pi,500)
for i,a in enumerate(ax):
    r=1+.45*np.cos(4*t); r=r*(1+(.55*np.exp(-((t-.01)**2)*14) if i==3 else 0))
    a.plot(r*np.cos(t),r*np.sin(t),color=A if i==3 else T,lw=2); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.4,2.4); a.set_ylim(-2.4,2.4)''')
mod(t="Chance and rest: prompts, dice and incubation",ch=[10,18],lead="Borrow a move you would not have chosen, work hard, then step away on purpose.",
tech="""## The technique: draw, obey, report
Write your own deck of short instructions. Draw one, follow it for ten minutes, then report what happened. Use the deck below or write better cards.
## The technique: planned incubation
Prepare thoroughly, stop, do something light, return at a set time. Graham Wallas described preparation, incubation, illumination and verification in The Art of Thought (1926). The fourth step is not optional.""",
real=("Cards in the studio, and what a review found","Brian Eno and Peter Schmidt first published Oblique Strategies, a deck of prompts for getting unstuck, in 1975. On rest, a 2009 meta-analysis by Sio and Ormerod found a positive incubation effect, larger for divergent thinking tasks and with longer preparation, and smaller when the break was filled with demanding work.",[("Eno shop: Oblique Strategies","https://www.enoshop.co.uk/product/oblique-strategies"),("Sio and Ormerod (2009), meta-analytic review","https://pubmed.ncbi.nlm.nih.gov/19210055/")]),
case=("A fictional two-person studio is stuck on a title sequence.",[("Prepare","45 minutes of options"),("Draw","Card: let the smallest thing move first"),("Obey","A full stop enters before any letter"),("Rest","A walk, no phones"),("Verify","Next morning, shown to three viewers")]),
ex=[("Solo","Write twelve cards","Each under eight words, none copied from a published deck.","A stranger can act on each"),("Pair","Blind draw","Partner's card applied to your work for ten minutes.","Result kept or rejected with a reason"),("Group","Split return","Half the group takes a light break, half carries on. Compare fresh ideas.","Reported as a classroom trial, not as proof")],
sample="Card: remove the thing you are proud of. Applied to a poster: the large photograph went, and the date became the picture.",
debrief=["Did the card help, or did permission help?","What did you verify after the idea felt right?"],
fig='''fig,ax=plt.subplots(figsize=(7,1.9)); x=0
for l,w,c in (("prepare",4,N),("rest, light task",2,A),("return and ideate",2,T),("verify",2,N)):
    ax.barh(0,w,left=x,color=c,edgecolor="white"); ax.text(x+w/2,0,l,color="white" if c!=A else "#222",ha="center",va="center",fontsize=9); x+=w
ax.axis("off")''')
mod(t="Choose, test and disclose",ch=[19,20],lead="Creativity ends in a decision somebody else can inspect.",
tech="""## The technique: profile, test, decide
Give each candidate a card. Score only on measures you can state: invariant held, reader recovery, effort, risk. Do not add unlike scores into one total without saying how you weighted them.
## The ten-minute test
Show the roughest version to five people. Ask what it is, what changed, and what they would do. Record words, not impressions.
## Disclosure
Say what was altered whenever someone could mistake it for the unaltered thing.""",
real=("Labels for synthetic media","Rules are tightening on telling audiences when content is artificially generated or manipulated; Chapter 20 sets out the instruments it checked. Treat disclosure as part of the design, and check the current law where you publish.",[]),
case=("The fictional library from Module 2 must pick one idea.",[("Candidates","Station pickup, silent evening, phone renewal"),("Profiles","Pickup: high reach, high effort, theft risk"),("Test","Five commuters shown a paper mock-up"),("Heard","Two thought it was a ticket counter"),("Decision","Trial with new sign wording, review after four weeks")]),
ex=[("Solo","Kill your favourite","Write the strongest case against your preferred idea.","A test that could prove the case"),("Pair","Five-person test","Test one mock-up with the three questions.","Verbatim answers recorded"),("Group","Decision record","One page: options, measures, choice, dissent, review date.","A person who was absent can follow it")],
sample="Dissent recorded: one member expects the station locker to be vandalised. Review trigger: two incidents in a month.",
debrief=["What would make you reverse the decision?","Who has not been asked?"],
fig='''rng=np.random.default_rng(3); fig,ax=plt.subplots(figsize=(5.5,3.4)); P=rng.uniform(.08,.92,(14,2))
for p in P: ax.scatter(*p,s=70,color=T if (p[0]>.5 and p[1]>.5) else G)
ax.axhline(.5,color=N,lw=1); ax.axvline(.5,color=N,lw=1); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("distance from today's solution"); ax.set_ylabel("readers still recover it"); ax.set_title("invented ideas: test the upper right first",fontsize=10)''')
INTRO="""## What this workshop is
Part 1 explained distortion and the order it plays against. Part 2 turns that into practice for classrooms, teams and solo makers. Twelve modules follow one route: **see, multiply, bend, constrain, estrange, reorder, recombine, harvest, pattern, loosen, choose**. No artistic training is assumed.
## The route
| Stage | Modules | You leave with |
| See | 1 | an order audit |
| Multiply | 2 | a pool of ideas |
| Bend | 3 to 9 | transformed candidates |
| Compose and loosen | 10 and 11 | pattern, break and fresh moves |
| Decide | 12 | a tested, disclosed choice |
## Working agreements
- Anyone may pass on any exercise.
- Distort objects, systems and your own work. Do not caricature people in the room or protected characteristics.
- Credit the person whose idea you built on.
- Use public or invented material, not confidential data.
## Each participant needs
Plain paper, a thick pen, index cards, a phone timer and a journal. Software is optional."""
OUTRO="""## Programme A: ninety minutes
| Minutes | Activity |
| 0 to 10 | Agreements and one order audit (Module 1) |
| 10 to 25 | Silent divergence (Module 2) |
| 25 to 55 | Operators and exaggeration (Modules 3 and 4) |
| 55 to 75 | Five-person style test in pairs (Module 12) |
| 75 to 90 | Share one card each |
## Programme B: two days
| Block | Day 1 | Day 2 |
| Morning 1 | Modules 1 and 2 | Modules 7 and 8 |
| Morning 2 | Module 3 | Module 9 |
| Afternoon 1 | Modules 4 and 5 | Modules 10 and 11 |
| Afternoon 2 | Module 6 | Module 12 and showcase |
## Programme C: six weeks, one evening each
| Week | Modules | Homework |
| 1 | 1, 2 | keep a distortion journal |
| 2 | 3, 4 | one ladder at work or home |
| 3 | 5, 6 | one constrained piece |
| 4 | 7, 8 | one premortem |
| 5 | 9, 10, 11 | a prototype with a deliberate break |
| 6 | 12 | showcase, or begin a Part 1 capstone |
## Facilitator guide
- Time every exercise aloud and stop on time.
- Let silence work; write before talk.
- Ask for the invariant before asking for opinions.
- When someone says they are not creative, give them a checkable constraint.
- Offer a seated, spoken or tactile version of any exercise.
## Journal page, one per session
| Field | Prompt |
| Reference | Where did you start? |
| Transformation | What did you twist? |
| Invariant | What refused to break? |
| Measure | How far did you push it? |
| Warrant | Why should anyone care? |
| Disclosure | Does your audience know? |
| Also | What surprised you, who saw it, and your next action with a date |
## Showcase rubric
| Criterion | Not yet | Met | Strong |
| Card complete | fields missing | all six filled | another person can verify them |
| Range | one idea | several operators tried | far and near candidates compared |
| Test | none | five responses | design changed because of them |
| Care | risk unnoticed | disclosed | affected people consulted |"""
EXTRA=[("Everyday life","Rearrange one shelf by an order nobody uses, such as how recently you were glad to own each item. Keep it a week."),
("Classroom","Explain a fraction by exaggeration: a roti cut into a thousand pieces."),("Software team","Run a premortem on the next release, then box the rollback options."),
("Family","Tell a shared memory in reverse and let others correct the checkable events."),("Public service","Audit a form for its hidden order and redraw it as a journey."),("Music circle","Take a known cycle, drop one beat on purpose and still arrive together.")]
