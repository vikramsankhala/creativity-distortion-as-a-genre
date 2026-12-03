CAP=dict(n=10,title="The distortion season: a four-art festival with a jury that explains itself",arts="Literature ;; Mathematics ;; Art ;; Music",effort="16 weeks, curatorial team",
client="Fictional Navi Mumbai Arts Festival",
case="Farhan Qureshi's board from Chapter 2 approves a season. The jury must admit, reject and compare works from four arts and defend every decision.",
req="Open call with a Distortion Card ;; Five-test admission with written reasons ;; Two jurors per work and an appeal ;; Access, consent and safety review ;; A closing report that tests the genre claim itself",
card=["Each work's declared reference","Declared by the artist","Declared by the artist","Within-art measure and reading test","A public argument about what a genre is","Cards displayed beside works"],
flow=["Open call","Admit by tests","Mount","Audience study","Report and revise"],
decisions="No cross-art ranking; one award per art ;; Disagreement of two points or more goes to a third juror ;; Report audience naming results even when they embarrass the jury",
code='''tests=["reference","rule","invariant","foregrounded","community"]
subs={"Pavement tank":([1,1,1,1,1],[1,1,1,1,1]),"Lipogram songs":([1,1,1,1,1],[1,1,1,1,0]),
      "Cut-axis poster":([1,1,1,0,0],[1,1,0,1,1])}
for name,(a,b) in subs.items():
    diff=[t for t,x,y in zip(tests,a,b) if x!=y]
    if len(diff)>=2: v="third juror: "+", ".join(diff)
    else:
        s=[min(x,y) for x,y in zip(a,b)]
        v="outside" if not(s[0] and s[2]) else "core" if all(s) else "edge, discuss "+", ".join(diff or ["failed tests"])
    print(f"{name:16s} {v}")''',
test="Dry run with ten past works ;; Jurors' agreement is recorded per test ;; Every rejection names a failed test",
release="Publish rules before the call closes, open with cards on the walls, run talks",
operate="Hear appeals ;; Collect audience reference-naming data ;; Deinstall and return works safely ;; Publish the report within six weeks ;; Revise the five tests and version them, so next year's jury knows what changed",
risks="Tests used to exclude unfamiliar traditions: require a juror who knows each reference ;; The season assumes its own thesis: invite a critic to argue it is not a genre",
deliverables="Call ;; Rules v1 ;; Jury log ;; Audience study ;; Report ;; Rules v2")
