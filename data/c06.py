CAP=dict(n=6,title="Told out of order: an interactive story with a doubtful witness",arts="Literature ;; Mathematics ;; Music",effort="6 weeks, team of 3",
client="Fictional Little Banyan Books",
case="A publisher wants a twelve-scene web story readers may open in several orders. One narrator is unreliable, and every route must still allow the truth to be recovered.",
req="Twelve scenes with story time (the code core models six) ;; At least two clues against the narrator on every route ;; A short motif that detunes as order departs from chronology ;; Reading progress stored only on the reader's device",
card=["Chronological, honest account","Reordered scenes; slanted narration; detuned motif","Events and physical clues","Inversion fraction; clues per route","Reader becomes investigator","The cover says the narrator may not be trusted"],
flow=["Map events","Place clues","Check all routes","Reader beta","Release and patch"],
decisions="The first draft carried three clue scenes and the checker failed it, so a fourth was added ;; Compute coverage over every allowed route instead of sampling ;; Detune the motif by at most 50 cents ;; Offer a chronological mode after completion",
code='''import itertools
time=[1,2,3,4,5,6]; clue={2,3,4,5}           # scenes carrying evidence (indices by story time)
openings=[(6,),(5,)]; routes=[o+p for o in openings for p in itertools.permutations([t for t in time if t not in o],3)]
def inv(r): P=list(itertools.combinations(r,2)); return sum(a>b for a,b in P)/len(P)
worst=min(len(clue&set(r)) for r in routes)
print("routes:",len(routes)," fewest clues on any route:",worst)
ex=max(routes,key=inv); print("most shuffled route:",ex," inversion",round(inv(ex),2)," detune",round(50*inv(ex)),"cents")
assert worst>=2''',
test="Every route carries at least two clues ;; Beta readers reconstruct the main event ;; The page works with a keyboard and screen reader",
release="Beta with twenty readers, fix contradictions, then publish with a version number",
operate="Fix reported continuity errors with a change log ;; Do not silently alter clues ;; Watch for broken links and browser changes ;; Yearly accessibility check ;; Publish a final edition",
risks="Readers feel cheated: fair clues on all routes ;; Collecting reading data without need: store locally",
deliverables="Event map ;; Route checker ;; Web story ;; Motif files ;; Change log")
