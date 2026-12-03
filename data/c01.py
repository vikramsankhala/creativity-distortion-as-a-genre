CAP=dict(n=1,title="The stretched city: a pavement picture, a map and a poem",arts="Art ;; Mathematics ;; Literature",effort="4 weeks, team of 3",
client="Fictional Belapur Neighbourhood Trust",
case="The trust wants one public work that shows residents how far their walk to water points feels compared with how far it is. It must be walkable, readable from one marked spot and removable.",
req="Floor anamorphosis that resolves from one standing point ;; A distance map redrawn by walking time ;; A twelve-line text whose line lengths follow the same stretch ;; Written permission, a slip test and a removal date",
card=["Street distances in metres","Length rescaled by walking minutes","Order of streets along each route","Stretch ratio per segment","Residents see where the walk is hard","A plaque states the rule and shows the true map"],
flow=["Survey routes","Compute stretch","Draft anamorphosis","Paint and test","Operate and remove"],
decisions="Rescale each segment separately so that order is preserved by construction ;; Fix the eye at 1.6 m and publish a lower photo for wheelchair users and children ;; Use washable paint",
code='''import numpy as np
segments=[("gate",120,2),("market",80,4),("flyover",100,6),("tank",60,1)]   # name, metres, walking minutes (invented)
metres=np.array([s[1] for s in segments],float); minutes=np.array([s[2] for s in segments],float)
drawn=minutes/minutes.sum()*metres.sum(); stretch=drawn/metres
assert np.isclose(drawn.sum(),metres.sum()); assert (drawn>0).all()
H,D,scale=1.6,3.0,1.3/drawn.sum()        # compress the profile into 1.3 m of apparent height
y=np.cumsum(drawn)*scale; ground=D*H/(H-y)
for (n,m,_),s,a,g in zip(segments,stretch,y,ground):
    print(f"{n:8s} stretch {s:4.2f}  apparent {a:4.2f} m  paint at {g:5.2f} m")
print(f"distortion of the map (max/min stretch): {stretch.max()/stretch.min():.1f}")
words=[max(3,round(7*s)) for s in stretch]; print("words per line in each stanza:",words)''',
test="The order of segments survives ;; Five of five visitors at the marked spot name the four places in order ;; The painted length fits the site",
release="Paint on a dry weekend, photograph from the spot, publish card, true map and removal date",
operate="Weekly inspection for wear and slipping ;; Log visitor confusion at the spot ;; Repaint or remove at six weeks ;; Archive photos, card and code ;; Review with residents whether any route changed",
risks="Painted illusion causes a stumble: avoid depth tricks on steps ;; Invented walking times mistaken for survey: publish the data source",
deliverables="Distortion Card ;; Survey table ;; Template drawing ;; Poem ;; Maintenance log ;; Closing note")
