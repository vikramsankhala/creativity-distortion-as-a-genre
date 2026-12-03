CAP=dict(n=8,title="Broken but readable: a glitch identity for a festival",arts="Art ;; Mathematics ;; Music",effort="3 weeks, designer and developer",
client="Fictional Thane Student Arts Fest",
case="The fest wants forty posters, each damaged differently, all readable, with a stinger sound damaged by the same seed.",
req="Seeded generator for image and sound ;; Automatic legibility floor ;; Human spot check ;; No flashing in video ;; Source files kept",
card=["Clean poster and clean stinger","Row shift, channel offset, quantisation, bit reduction","Date, venue and rhythm","Correlation and reading test","Identity that is never twice the same","Seed printed on each poster"],
flow=["Master art","Generate by seed","Gate","Print and play","Support and archive"],
decisions="Reject any seed below the floor and record the rejection ;; Tie sound bit depth to the same seed ;; Keep a static fallback poster",
code='''import numpy as np
rng=np.random.default_rng(0); master=(rng.random((60,100))>.7).astype(float)
def glitch(seed):
    g=np.random.default_rng(seed); a=master.copy()
    for _ in range(8):
        r=g.integers(0,55); a[r:r+5]=np.roll(a[r:r+5],int(g.integers(-6,7)),axis=1)
    return a,int(g.integers(3,7))
accepted=[]; rejected=0; s=0
while len(accepted)<40:
    a,bits=glitch(s); score=np.corrcoef(a.ravel(),master.ravel())[0,1]
    if score>=0.45: accepted.append((s,score,bits))
    else: rejected+=1
    s+=1
print(f"accepted 40 seeds, rejected {rejected}; lowest accepted score {min(x[1] for x in accepted):.2f}")
print("first five (seed, score, sound bits):",[(x[0],round(float(x[1]),2),x[2]) for x in accepted[:5]])
assert np.array_equal(glitch(accepted[0][0])[0],glitch(accepted[0][0])[0])''',
test="Same seed reproduces the same file ;; Five of five readers get date and venue on a sample of ten ;; Video passes a flash review",
release="Proof print, approve seeds, publish with the generator version",
operate="Handle venue changes by regenerating from the same seeds ;; Keep a register of printed seeds ;; Remove outdated posters ;; Archive the generator and library versions",
risks="Library update changes output: pin versions ;; Legibility proxy fooled: keep the human check",
deliverables="Generator ;; Seed register ;; Posters ;; Stinger ;; Handover note")
