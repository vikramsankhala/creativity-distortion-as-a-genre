Q=["Where did you start?","What did you twist?","What refused to break?","How far did you push it?","Why should anyone care?","Does your audience know?"]
F=["Reference","Transformation","Invariant","Measure","Warrant","Disclosure"]
def rows(s): return [[x.strip() for x in l.split("|")] for l in s.strip().split("\n")]
LAB=rows("""
An original line drawing of a face|Rotate, bulge, scramble|Face arrangement, lost only in the scramble|Spread of pairwise distance ratios|Shows distortion apart from rigid motion and destruction|All three are shown side by side
Entries to a fictional jury|Apply the five genre tests|The same rules for every entry|Tests met out of five|A rejected artist is owed reasons|Scores are labelled as human judgements
Plain wording|Intensifiers and impossible quantities|Sentence sense|Marker count per passage|Shows what a surface count can and cannot see|The word list is printed
Story time|Reorder the telling|The set of events|Fraction of event pairs inverted|Order controls curiosity|The chronology is plotted
Ordinary sentences|Letter ban and noun substitution|Syntax|Violations and words replaced|A rule forces invention|The small word list is stated
Our natural law|Change one rule|Consistency of the changed rule|Consequences listed and gaps left|Makes habit visible|The altered rule is declared first
A target set of distances|Embed in the plane|The pairs being compared|Metric distortion ratio|Some loss is unavoidable|Optimiser result is separated from proof
The globe|Three projections|One of angle or area per map|Tissot ellipse shape and area factors|Every map chooses its loss|Projection named on each panel
A square grid|Four plane maps|Connectivity, and angle for two|Crossing angle|Separates kinds of invariance|Formulas shown
A clean tone and an orbit|Undersample, clip, perturb|Rules of each system|Alias frequency, harmonics, separation|Small changes can matter greatly|Sampling rate and settings printed
A shape seen head on|Ground anamorphosis|Reading from one viewpoint|Stretch for a stated eye height|Rewards finding the place|Viewpoint printed
An average of invented faces|Exaggerate differences|Identity, up to a limit|Factor k and distance from average|Shows how character is made|Faces declared invented
One cube|Two views in one frame|Which edges join|Number of viewpoints|Adds movement to a still image|Construction shown
A clean poster image|Seeded row shifts and offsets|Legibility to a point|Correlation with original|Makes the medium visible|Seed and strength recorded
Pure ratios|Temper or leave a wolf|Octave and note names|Cents|Buys freedom of key|Both tunings are played
A tonic and an interval|Slide and oscillate a pitch|The tonic|Roughness estimate and cents|Tension asks for rest|The model is named as simplified
A steady twelve-pulse cycle|Rubato, swing, phase|The cycle length|Timing shifts and agreement count|Pull against pulse|Pattern declared original
A clean riff|Soft clipping|Pitch and rhythm|Total harmonic distortion|A new colour of sound|Clean and driven are both played
A reference order in four arts|Reorder each|The items|Inversion fraction|Tests what can be compared|Blind spot admitted
Data on an honest axis|Cut the axis|The numbers themselves|Lie factor|Shows how trust is bent|Both axes shown
A synthetic uneven pulse|Remove fitted layers|Data held out for testing|Prediction error in milliseconds|Finds order without inventing it|Data declared synthetic
Six equal actions|Resize and move by use|All actions stay available|Expected index of difficulty|Shorter waits for most|Cost to the rare action printed
True letter shapes|Lengthen along the view|Apparent shape for one viewer|Lengthening factor|Readability from the seat|Approximation and eye height stated
An even grid and shares of use|Fisheye lens and area strip|Order, boundary and share|Scale at focus and edge|Detail without losing the whole|Panels are labelled
Join and leave journeys|Compare and repair friction|The right to leave|Ratio of estimated times|Fair choice|Invented flows and crude timing stated""")
CPL=rows("""
A square|Push its corners|Four corners|Symmetries kept out of eight|Names what is lost step by step|Each count is shown
A closed ring of episodes|Change the return|Most paired positions|Mirror score|The change is heard against the ring|Letters are shown
A five-fold rosette|Add an asymmetric term|The closed outline|Five-fold error|Shows symmetry breaking by degree|Term and size printed
A four-fold knot|Lengthen one arm|The grid and other arms|Quarter-turn mismatch|The flaw draws the eye|Flaw size labelled
A motif and its mirrors|Lower and stretch one note|Contour|Cents and duration|Memory is corrected|Ordered version plays first
A strict repeating string|Redraw symbols at random|Alphabet and length|Compression ratio|Locates order against noise|Limits of the proxy stated
A modular type scale|Break the last step|Earlier ratios|Ratio between steps|One signal that stands out|Ratios printed""")
# workshop exercises: Reference|Transformation|Invariant|Measure
EX=rows("""
Your route to scale|Keep decisions only|Turn order|Can a friend follow it
A shop receipt|Sort rules into keep, bend, drop|What the customer needs|Rules in each group
Your weekly meeting|Draw as a transit line|Decisions that must happen|Stations removed
A bus ticket's usual use|Find thirty other uses|It is still that ticket|Uses and bends marked
Two similar questions|Alone against aloud|Equal time|Distinct ideas
One sheet of three ideas|Pass and build|The question|Chains of building
An umbrella|Seven operators|Named for each result|Results with an invariant
A familiar object|One operator, guessed blind|Reference recoverable|Guesses out of five
One object|Two operators in both orders|The object's job|Differences between orders
Messages per day|Six rungs of scale|The people receiving|Rung where something new appears
A service|One feature hugely enlarged|Service recognisable|Guesses needed
A team habit|Mock announcement then fix|Target is the habit|Agreement of all present
A complete event|Twenty distinct words|The event|Word count
A notification|Three pitches only|Recognisable signature|Hearings before it is sung
A plan|One sheet, four minutes|Decision needed|Listeners who restate it
Brushing teeth|Remove purpose words|Checkable actions|Guesses needed
A shared problem|Borrow a natural mechanism|The function|Parts mapped and failure point
Your service|Merge with a random trade|Your user's need|Transferable mechanisms
Yesterday|Tell it backwards|Events|Contradictions found
A witnessed disagreement|Two invented viewpoints|Shared events, names changed|Mismatched facts
A real plan|Assume it failed|The plan's goal|Fixes with owner and date
Your breakfast|Four by four box|Still breakfast|Dimensions changed
An ignored but annoying notice|Separate the contradiction|The message|Time, space or condition used
Today's solution|Ten random paths|Impossible pairs excluded|Paths and distance
Typing suggestions|Harvest the wrong ones|Source recorded|Suggestions used
A page|Copy the copy eight times|A stated feature|Generation where it fails
A safe object|Use it as another|Nothing damaged|Uses kept and rejected
A dot grid|Four-fold design, one stroke changed|The rest of the pattern|Viewers who find it
A clapped palindrome|Move one beat|Cycle length|Beat identified
A meeting agenda|Ring order|The topics|Does the end answer the start
Your habits of making|Twelve prompt cards|Under eight words|Cards a stranger can act on
Your current work|Partner's card|Your goal|Kept or rejected with reason
A shared question|Break against carrying on|Same time overall|Fresh ideas in each half
Your favourite idea|Argue against it|The need it serves|Test that could sink it
A mock-up|Show to five people|Same three questions|Verbatim answers
A set of options|Decide on one page|Dissent stays visible|Can an absentee follow it""")
# worked examples then sample answers, all six fields
WE=rows("""
Hospital floor plan|Line diagram of a visit|Visit order and turns|Floor detail removed|Patients find the next step|Labelled as not to scale
Visitors the library has now|Silent writing and passing|The question|31 ideas, then builds|Reaches working adults|All clusters kept for review
The usual tiffin box|Substitute, modify, eliminate, reverse|Separate, leak-free food|Four operators|A fresher lunch|Changes announced on the band
A 20 minute wait|Multiply and divide|Customer still served|Five rungs of change|Shows what the wait hides|The time window is stated
A long fire notice|30 word budget|Statutory text beside it|Word count|People act in time|Full wording remains visible
A school notice|Borrow the temple bell's rhythm|Parents get the facts|One a week|Attention that releases|Urgent signal explained
A festival plan|Premortem and four viewpoints|Date and purpose|Changes to layout|Avoidable failures found|Reasons shared with volunteers
Today's cart|One path through the box|Sells and moves safely|Three dimensions changed|Better work for vendors|Prototype marked as such
Aligned print|3 mm shift reproduced|Names readable|Millimetres|A finish that means memory|Offered with a proof
An orderly window|Mirror, then tip a cup|Products visible|One change on day five|Makes passers-by look|Nothing to hide; tested openly
A stalled title sequence|One card and a walk|The title is readable|One move|Unblocks the work|Card use recorded
Three candidate ideas|Profile and test|Reader recovery|Five commuters|A choice others can inspect|Dissent and review date written""")
SA=rows("""
Scaled commute map|Decisions only|Turn order|One exit number restored|A friend can travel it|Marked not to scale
A bus ticket|Context, shape, scale, genre|Recognisably the ticket|Four bends|Shows the range of moves|Operators named
An umbrella|Reverse|Folds to carry|One operator|Waters a plant|Shown as a concept
An inbox rule|Times one hundred, then back|Action messages seen|Three-word prefix|Less missed work|Rule agreed by the team
A plain event|Very small vocabulary|The event|Distinct words, count them|Sound and play|Constraint stated
A queue|Borrow the bakery|Privacy and consent|One mechanism|Shorter waiting|Pre-filled data disclosed
An event plan|Imagine failure|The event goes ahead or is called|One rule and one owner|No confusion in rain|Threshold published
A notice|Separate by condition|Warning arrives when needed|Lit only when wet|Noticed, not annoying|Behaviour explained
A clean poster|Repeated photocopy|Headline readable|Five generations|Design that ages well|Process credited
A meeting agenda|Ring order|Same topics|Five steps|Closure that answers|Agenda shared
A poster|Remove the proud element|Date and place|One removal|Clearer notice|Photo credit moved if still used
A decision|Record dissent|The trigger for review|Two incidents a month|Accountable choice|Record open to the team""")
REAL={1:rows("Geographic network|Diagram on circuit-like lines|Station order and connections|Distance and direction given up|Riders can plan a journey|Printed credit calls it a diagram")[0],
5:rows("Ordinary children's vocabulary|A fifty word budget|A story that carries a reader|50 distinct words|A wager turned into rhythm and play|The book does not need to announce it; the account of the bet is public")[0],
6:rows("A burdock burr|Copied as woven hooks and loops|Grip that releases|From seed to fabric fastener|Reusable fastening|Described in patents")[0],
9:rows("A clean guitar tone|Damaged and patched amplifier|The tune and beat|Not measured in the accounts|A sound the producer kept|Heard openly on the record; the story varies")[0]}
LAB+=rows("""
A fixed string of letters|Move the word breaks|Every letter in order|Number of readings|A second sense appears|Word list printed
A soft steady line|Make one note loud|Tune and tempo|Surprisal in bits|Shows why repeats weaken|Volume warning given
A valid chain of algebra|Divide by zero once|Appearance of logic|First false line|Teaches the hidden condition|Declared a false proof
Two audiences' reactions|Compare, not average|Each group's ratings|Gap and highest hurt|Protects the minority view|Ratings declared invented""")
CPL+=rows("""
A pattern of two|Swerve on the third|The first two items|Distance from the pattern|The break is what is heard|Features declared invented""")
assert len(LAB)==29 and len(CPL)==8 and len(EX)==36 and len(WE)==12 and len(SA)==12
assert all(len(r)==6 for r in LAB+CPL+WE+SA) and all(len(r)==4 for r in EX)
