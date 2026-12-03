CAP=dict(n=5,title="The caricature desk: exaggeration with a review gate",arts="Art ;; Literature ;; Mathematics",effort="4 weeks, team of 4",
client="Fictional Harbour Weekly",
case="The paper wants a weekly caricature and column about invented civic characters, produced quickly without insulting groups or being mistaken for news.",
req="Parameter-based caricature with a recorded k ;; Column built on one altered premise ;; Review gate with a second editor ;; Visible satire label and correction route",
card=["A character's established features and public conduct","Differences scaled; one premise pushed","Likeness and traceable conduct","k and premise count","Public criticism with wit","Satire label on image and column"],
flow=["Pick conduct","Draw and write","Gate review","Publish","Respond and correct"],
decisions="Exaggerate conduct and chosen features, not markers of group identity ;; Cap k at 3 unless the editor signs ;; No synthetic voice or photographic fake",
code='''def gate(item):
    problems=[]
    if item["k"]>3 and not item["signed"]: problems.append("k above 3 without signature")
    if item["premises"]!=1: problems.append("needs exactly one altered premise")
    if item["group_feature"]: problems.append("exaggerates a group marker")
    if not item["label"]: problems.append("no satire label")
    return problems
queue=[dict(id="W1",k=2.0,signed=False,premises=1,group_feature=False,label=True),
       dict(id="W2",k=3.5,signed=False,premises=2,group_feature=False,label=False)]
for q in queue:
    p=gate(q); print(q["id"],"PASS" if not p else "HOLD: "+"; ".join(p))
assert not gate(queue[0]) and len(gate(queue[1]))==3''',
test="The gate holds the second item for three reasons ;; A reader panel names the target conduct ;; No panellist reads the column as a news report",
release="Two unpublished pilot weeks, then launch with a published standards note",
operate="Answer complaints within a stated time ;; Publish corrections ;; Quarterly review of who has been targeted ;; Retire a running character that has become a stand-in for a group ;; Keep the gate log",
risks="Defamation or harm: legal review for any real person ;; Image shared without label: place the label inside the picture",
deliverables="Style guide ;; Gate checklist and log ;; Four pilots ;; Complaints procedure")
