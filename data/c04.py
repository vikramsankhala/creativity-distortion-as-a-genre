CAP=dict(n=4,title="Five songs without a letter: a constrained song cycle",arts="Literature ;; Music ;; Mathematics",effort="6 weeks, writer, composer and singer",
client="Fictional Pune Chamber Voices",
case="The ensemble wants five short songs. Each bans one vowel in the text and one pitch class in the melody, and the two bans must be audible as a pair.",
req="Five original texts, each missing one vowel (the code core shows two) ;; Five original melodies, each avoiding one pitch class ;; A programme note that states both rules ;; Rights agreement among the three makers",
card=["Ordinary lyric and full scale","Vowel and pitch class forbidden","Syntax and tonal centre","Violation count","Listeners attend to the gap","The programme prints each rule"],
flow=["Assign rules","Draft text and tune","Machine check","Rehearse","Perform and publish"],
decisions="Never ban the tonic ;; Check titles and credits too, and decide in advance whether they are exempt ;; The singer may veto an unsingable line",
code='''cycle={"no E":("Rain on our tin roof, a slow soft drum at dusk","e",[0,2,4,7,9,7,4,2,0],5),
       "no O":("Bells sing in the lane; stars wake, calm and near","o",[0,2,5,7,11,7,5,2,0],4)}
for name,(text,vowel,tune,pc) in cycle.items():
    tv=[w for w in text.lower().split() if vowel in w]; mv=[n for n in tune if n%12==pc]
    print(f"{name}: text violations {tv or 0}, melody violations {len(mv)}, starts and ends on tonic {tune[0]==tune[-1]==0}")
    assert not tv and not mv''',
test="Both checks return zero ;; A singer sings each line at tempo twice without stumbling ;; Two listeners can state a rule after hearing a song",
release="Preview reading, premiere, then score and texts published with the card",
operate="Log performer corrections ;; Version the score ;; Handle performance permissions ;; Review after three performances which rule listeners noticed",
risks="Constraint swallows meaning: allow a song to be cut ;; Accidental likeness to an existing tune: have a second musician listen",
deliverables="Texts ;; Score ;; Checker ;; Rights note ;; Programme")
