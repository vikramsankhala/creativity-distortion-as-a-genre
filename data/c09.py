CAP=dict(n=9,title="The distortion detective: a public literacy kit",arts="Literature ;; Mathematics ;; Art ;; Music",effort="8 weeks, team of 4",
client="Fictional Citizens' Reading Circle, Navi Mumbai",
case="Members forward charts, quotations, photographs and voice notes and cannot tell which bends are fair. The circle wants a workshop kit and a simple review desk.",
req="Card worksheet in two languages ;; Lie-factor and quotation-omission checks ;; A rule for saying 'cannot tell' ;; No uploading of members' private messages without consent",
card=["The source data, text or recording","Cut axis, trimmed quotation, cropping, voice cloning","What the forwarder claims is preserved","Lie factor; omitted words; provenance found or not","Members decide before forwarding","Each finding states its evidence"],
flow=["Collect with consent","Trace source","Measure","Report","Follow up"],
decisions="Verdicts are faithful, distorted and disclosed, distorted and undisclosed, or cannot tell ;; Never rely on a detector's score alone for synthetic media ;; Delete submissions after thirty days",
code='''import difflib
def lie(a,b,base): return (((b-base)-(a-base))/(a-base))/((b-a)/a)
original="The scheme may reduce waiting time in some wards if staffing is maintained."
forwarded="The scheme reduce waiting time in wards."
removed=[w for w in difflib.ndiff(original.rstrip(".").split(),forwarded.rstrip(".").split()) if w.startswith("- ")]
print("words removed:",[w[2:] for w in removed])
hedges={"may","some","if"}; lost=hedges&{w[2:].lower() for w in removed}
print("hedges lost:",sorted(lost)); print(f"chart lie factor: {lie(40,44,38):.1f}")
assert lost==hedges and lie(40,44,0)==1''',
test="The quotation check finds all three lost hedges ;; Two reviewers agree on eight of ten practice items ;; Members can explain 'cannot tell'",
release="Pilot workshop, revise the worksheet, then monthly sessions",
operate="Publish findings with corrections ;; Track disagreements between reviewers ;; Update legal notes each quarter from official sources ;; Rotate reviewers ;; Close the desk with an archive of method, not of personal data",
risks="Desk seen as partisan: apply one rubric and publish it ;; Wrong verdict: visible correction",
deliverables="Worksheet ;; Rubric ;; Checks ;; Privacy note ;; Findings log")
