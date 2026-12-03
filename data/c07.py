CAP=dict(n=7,title="The comma garden: a walk through tunings",arts="Music ;; Mathematics ;; Art",effort="5 weeks, team of 3",
client="Fictional Aravalli Science Park",
case="The park wants a garden path of twelve posts. Each post sounds the next pure fifth and visitors arrive back, audibly, not quite home.",
req="Twelve tones folded into one octave ;; A spiral layout whose gap at the end equals the comma to scale ;; Quiet hours and volume limits ;; Weather-safe, low-power playback",
card=["A closed circle of fifths","Pure 3:2 stacked without tempering","Every step is the same ratio","Cents of the final gap","The impossibility is walked","The sign gives the arithmetic"],
flow=["Compute tones","Lay out spiral","Build posts","Tune on site","Maintain"],
decisions="Fold octaves for comfortable listening ;; Draw angle as 360 degrees per 1200 cents so the gap is visible ;; Provide a button for equal temperament comparison",
code='''import math
base=220.0; f=base; posts=[]
for k in range(13):
    cents=1200*math.log2(f/base); posts.append((k,f,cents%1200)); f*=1.5
    while f>=2*base: f/=2
for k,hz,c in posts: print(f"post {k:2d}: {hz:7.2f} Hz  angle {c*0.3:6.1f} deg")
gap=1200*math.log2(posts[-1][1]/base); print(f"gap at the end: {gap:.2f} cents = {gap*0.3:.1f} degrees")
assert abs(gap-23.46)<0.01''',
test="Measured post frequencies are within 1 cent of the table ;; Visitors point to the gap on the spiral ;; Sound at the boundary stays within local limits",
release="Bench test, site tuning on a mild day, opening with guides",
operate="Monthly frequency check ;; Replace batteries and seals ;; Log complaints on noise ;; Update the sign if hardware changes ;; Plan safe decommissioning",
risks="Cheap oscillators drift: use digital synthesis ;; Neighbours disturbed: quiet hours",
deliverables="Tone table ;; Layout ;; Build notes ;; Maintenance schedule ;; Visitor card")
