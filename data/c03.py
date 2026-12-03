CAP=dict(n=3,title="The honest atlas: projections you can see and hear",arts="Mathematics ;; Art ;; Music",effort="3 weeks, team of 2",
client="Fictional Deccan Schools Atlas",
case="Teachers want students to stop trusting country sizes on a wall map. The brief: a spread and a short sound piece in which area distortion is heard as pitch.",
req="Three projections with computed area factors ;; Sonification with a published mapping ;; Captions naming what each map keeps ;; Colour-blind safe palette",
card=["Areas on the globe","Projection; area factor mapped to pitch","Latitude order","Area factor","Distortion becomes perceptible","The mapping rule is printed beside the player"],
flow=["Choose projections","Compute factors","Map to pitch","Classroom test","Maintain edition"],
decisions="One octave per factor of two, so equal ratios sound as equal intervals ;; Start every sweep at the equator as the audible reference",
code='''import numpy as np
lats=[0,20,40,60,70,80]
def area(name,la):
    c=np.cos(np.radians(la)); return {"Mercator":1/c**2,"plate carree":1/c,"equal-area":1.0}[name]
for name in ("Mercator","plate carree","equal-area"):
    f=[area(name,l) for l in lats]; hz=[110*v for v in f]
    print(f"{name:13s} factors", " ".join(f"{v:5.1f}" for v in f)); print(f"{'':13s} pitch Hz", " ".join(f"{v:5.0f}" for v in hz))
    assert all(b>=a-1e-9 for a,b in zip(f,f[1:])) and np.isclose(f[0],1)''',
test="Every factor is 1 at the equator ;; Students rank three maps by area distortion after listening ;; Captions are checked by a geography teacher",
release="Print a classroom proof, trial with two classes, then print the edition",
operate="Collect errata by form ;; Reissue the audio page if the player breaks ;; Revisit captions each reprint ;; Keep the code with the edition so figures can be regenerated",
risks="Pitch above comfortable range near the poles: stop at 80 degrees ;; Students read pitch as population: say area aloud",
deliverables="Atlas spread ;; Sound piece ;; Computation notebook ;; Teacher note ;; Errata process")
