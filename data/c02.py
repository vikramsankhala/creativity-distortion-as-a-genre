CAP=dict(n=2,title="Water that has never been seen: a defamiliarised audio walk",arts="Literature ;; Music ;; Art",effort="3 weeks, pair",
client="Fictional Konkan Civic Museum",
case="Visitors stop listening at the second exhibit. The museum asks for six stops narrated by a voice that has never seen indoor water, with sound that bends further from ordinary at each stop.",
req="Six scripts of 90 words that never name the object ;; A sound bed whose pitch bend grows stop by stop ;; Printed plain-language alternative ;; All voices recorded with written consent",
card=["Habitual names and room sound","Names withheld, pitch of the bed bent","The object stays identifiable","Banned-word count and cents of bend","Visitors look longer","The entrance panel says names are withheld and sound is processed"],
flow=["Choose objects","Write and ban names","Compose bend","Visitor trial","Run and revise"],
decisions="Bend grows in equal steps so a visitor can feel direction ;; The final stop returns to unbent pitch and names the object ;; A transcript is offered at every stop",
code='''import re
stops={"tap":("A silver neck bows from the wall and weeps when its ear is turned.",["tap","water"]),
       "pot":("A round belly of clay keeps the morning cool in its dark.",["pot","water","clay"])}
bad={k:[w for w in b if re.search(rf"\\b{w}\\b",t.lower())] for k,(t,b) in stops.items()}
for k,v in bad.items(): print(f"{k}: leaked words {v or 'none'}")
bend=[0,10,20,35,50,0]
for i,c in enumerate(bend,1): print(f"stop {i}: bend {c:2d} cents, drone {220*2**(c/1200):7.2f} Hz")
assert bend[-1]==0 and all(a<b for a,b in zip(bend[:4],bend[1:5]))''',
test="The leak checker flags banned names, including the deliberate one in the clay pot script ;; Eight of ten trial visitors identify each object by the end of its stop ;; Audio peaks stay under the museum limit",
release="Soft launch with staff on one weekday, then public opening with transcripts",
operate="Count completions per stop ;; Collect misidentifications and rewrite the worst stop monthly ;; Check headsets and volume ;; Re-confirm voice consent yearly ;; Retire the walk with an archived script",
risks="Strangeness shuts out new learners of the language: provide the plain version ;; Processed voice mistaken for a real witness: label it",
deliverables="Scripts ;; Sound files ;; Transcript ;; Consent forms ;; Visitor report")
