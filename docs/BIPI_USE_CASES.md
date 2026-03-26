# BiPi Use Cases — What Changes When the Computer Is Honest

**Juxtaposition: the same person, the same need, two different tools.**

---

## 1. The Child on the School Bus

### Without BiPi (smartphone + internet)

The child searches "why do people believe different things about God?"
Google returns 2.4 billion results. The algorithm picks the top 10 based
on the child's location, language, prior searches, and engagement
signals. The results are from one cultural perspective — the child's own.
No opposing views appear. The child reads for 10 minutes and concludes:
"My religion is the normal one. Others are weird."

The algorithm has deleted the 1/16. The child doesn't know.

### With BiPi (Religion Pack)

The child taps the Religion card. Says: "Why do people believe different
things about God?"

BiPi renders Christianity with full fidelity: Trinity, 39 Articles,
grace, resurrection. ΔS: 0.65 | Domain: Religion (CoE)

The child says: "Now show me Islam."

BiPi renders Islam with full fidelity: Quran, Hadith, 5 Pillars,
submission, mercy. ΔS: 0.68 | Domain: Religion (Islam, Sunni)

The child says: "Now Hindu."

BiPi renders Hinduism: Vedas, Trimurti, Brahman, moksha.

The ΔS gauge shows each rendering is bounded. The tag says:
"This is one perspective. Others exist. The mystery (1/16) is tagged."

The child arrives at school knowing: there are many ways to understand
God, each is internally consistent, none is complete, and the gap
between them is where understanding lives.

**Same child. Same question. Different universe.**

---

## 2. The Lawyer at the Border

### Without BiPi (laptop + legal database)

A human rights lawyer at a refugee processing centre needs to check
whether a deportation violates non-refoulement. She opens her laptop,
connects to the centre's WiFi (monitored by the government processing
the refugees), logs into Westlaw (subscription, $400/month), searches
for the Refugee Convention.

The search returns 14,000 results. She spends 30 minutes finding
Article 33. The WiFi logs show what she searched. The government
knows she's building a case.

### With BiPi (Law Pro Pack)

She pulls the Law Pro card from her pocket. Taps to BiPi. Says:
"Refugee Convention, non-refoulement."

BiPi renders Article 33 verbatim. Merkle-verified against the source
text. No WiFi. No login. No log. No subscription. No one knows she
asked.

She says: "Now show me the government's legal position."

BiPi switches perspective. Renders the state's 16/16 subset: national
security, border control, sovereign right to exclude.

She says: "Show me both with the gap tagged."

BiPi renders both side by side. The 1/16 between them — the raw facts
of the specific case, the individual's circumstances, the proportionality
test — is visible. The judge will sit in that gap.

Total time: 90 seconds. Cost: $0. Network trace: none. Evidence:
tamper-evident, chain-hashed, voice-authenticated.

**Same lawyer. Same question. One is surveilled. One is sovereign.**

---

## 3. The Musician on Tour

### Without BiPi (phone + Ultimate Guitar app)

The guitarist is backstage. Someone asks: "Can you play that in open G
tuning?" She opens Ultimate Guitar (subscription, $5/month, ad-supported,
requires internet). Searches "open G chord chart." The app shows her
ads for guitars she can't afford. Downloads a 2MB chord chart PDF.
The venue has no WiFi. The chart doesn't load.

### With BiPi (Music Pack)

She taps the Music card. Says: "Switch to open G tuning."

BiPi recalculates every chord from the 12-note geometry.
328 bytes. No download. No internet. No ads.

"Show me G major in open G."

```
D|---0---
B|---0---
G|---0---
D|---0---
G|---0---
D|---0---
```

Generated in milliseconds from geometry. Not retrieved from a database.
Not downloaded from a server. Computed from 12 notes and one tuning table.

She says: "Now drop the 6th string to C."

BiPi recalculates. New tuning. Same geometry. Every chord regenerated.

**Same musician. Same need. One depends on WiFi and subscriptions.
One depends on 328 bytes of geometry and the laws of physics.**

---

## 4. The Journalist in a Conflict Zone

### Without BiPi (phone + news apps)

A journalist covering a conflict opens BBC News, Al Jazeera, and local
media on her phone. Each source tells a different story. Each is
internally consistent. Each claims to be "real news." She can't tell
which facts are common to all three because each app has its own
algorithm filtering what she sees based on her prior reading.

Her phone connects to a local cell tower. Her browsing is logged.
Her sources are visible to anyone monitoring the network. Her notes
are in Google Docs — accessible to the cloud provider and, by
extension, to any government that requests them.

### With BiPi (News Pack + History Pack)

She taps the News card. Says: "Show me this conflict from the
government perspective."

BiPi renders it. Full fidelity. Internal logic intact.
ΔS: 0.72 | Domain: News (State media perspective)

"Now from the opposition."

BiPi switches. Full fidelity. Different logic. Same tagged gap.
ΔS: 0.75 | Domain: News (Opposition perspective)

"Now from the humanitarian perspective."

BiPi renders: civilian casualties, displacement, infrastructure
damage. The facts that neither side foregrounds.

"Show me what's common to all three."

BiPi composes. The intersection — the facts that survive all three
16/16 subsets — appears. This IS the 15/16 of the story. The
remaining 1/16 is what no source is telling her. That gap is tagged.

No network. No cell tower log. No cloud provider. No government
request can reach data that never left the device. Her notes are
on the solace chain: tamper-evident, voice-authenticated, hash-linked.

**Same journalist. Same conflict. One is transparent to surveillance.
One is transparent only to the journalist.**

---

## 5. The Parent at the Kitchen Table

### Without BiPi (Alexa / Google Home)

Child: "Alexa, why is the sky blue?"
Alexa: "The sky is blue because molecules in the atmosphere scatter
blue light from the sun more than red light. This is called Rayleigh
scattering."

Correct. But: no ΔS gauge. No bound tagged. No indication that this
is one explanation (electromagnetic optics) and other perspectives
exist (atmospheric chemistry, perception psychology, cultural meanings
of "blue"). The child receives an answer and moves on. The algorithm
logs the question. An ad for a telescope appears later.

### With BiPi (Science Pack)

Child taps Science card. "Why is the sky blue?"

BiPi: "Rayleigh scattering: molecules scatter short wavelengths (blue)
more than long (red). The scattering cross-section goes as 1/λ⁴."

ΔS: 0.55 | Domain: Science (Optics)
Gap: 1/16 — other perspectives exist

Child: "What other perspectives?"

BiPi: "Atmospheric chemistry: what the molecules ARE matters. N₂ and
O₂ have specific scattering profiles."

"Perception: your eye has 3 cone types. 'Blue' is a brain construction,
not a property of the sky."

"Cultural: in Russian, there is no single word for 'blue' — голубой
(light blue) and синий (dark blue) are different colours."

"Historical: ancient Greeks had no word for blue. Homer called the
sea 'wine-dark.'"

Each perspective rendered with full fidelity. Each tagged as a 16/16
subset. The gap between them — why the sky LOOKS blue to YOU — is
the 1/16. The child.

No ad for a telescope. No logged query. No algorithm deciding what
the child should think next.

**Same child. Same question. One gives an answer. One gives understanding.**

---

## 6. The Student Revising for Exams

### Without BiPi (revision websites + YouTube)

The student searches "World War 2 causes." YouTube recommends a
45-minute video. The student watches 10 minutes, gets distracted by
the sidebar recommendations (algorithm has detected engagement and is
now serving more WW2 content — the guitar month effect applied to
history). Three hours later, the student has watched 6 videos about
WW2 tanks and knows nothing about the Treaty of Versailles.

The algorithm converted a revision session into a content binge.
The 1/16 (the exam syllabus) was deleted by the recommendation engine.

### With BiPi (History Pack + GCSE Revision Pack)

Student taps GCSE Revision card. "WW2 causes."

BiPi renders: Treaty of Versailles, economic depression, rise of
fascism, appeasement, invasion of Poland. 5 anchor points. Bounded.

ΔS: 0.58 | Domain: History (WW2 causes, exam syllabus)
Gap: 1/16 — deeper perspectives and debates exist

"Go deeper on Treaty of Versailles."

BiPi renders: Article 231 (war guilt), reparations (132 billion gold
marks), territorial losses, military restrictions.

"Show me the German perspective."

BiPi switches: humiliation, economic collapse, hyperinflation
(Weimar — same data as the economics module), resentment that fuelled
nationalist movements.

ΔS rises to 0.72. Still bounded. Still tagged.

No sidebar. No tank videos. No 3-hour binge. The student covers the
syllabus in 20 minutes and knows it from multiple perspectives.

**Same student. Same exam. One wastes 3 hours in a filter bubble.
One learns in 20 minutes with the gap visible.**

---

## 7. The Elderly Person Living Alone

### Without BiPi (tablet + voice assistant)

The 80-year-old asks Siri a question about their medication. Siri
searches the web and returns a mix of NHS advice, American WebMD
articles, and health product advertisements. The person can't
distinguish between medical advice and marketing. They're confused.
They call their daughter, who is at work and can't answer.

The tablet requires WiFi (which the person struggles to configure),
a password (which they've forgotten), and software updates (which
change the interface every few months).

### With BiPi (Medical Pack + solar charging)

The BiPi sits on the NFC pad by the window. Solar-charged. No WiFi
to configure. No password to remember.

"What is metformin for?"

BiPi: "Metformin is used to manage type 2 diabetes. It helps control
blood sugar levels. It belongs to the biguanide class."

ΔS: 0.52 | Domain: Medical (Pharmacology)
Gap: 1/16 — this is general information. Your specific dosage and
interactions require your doctor (the observer gap IS the GP).

"Does it interact with my blood pressure medication?"

BiPi: "Metformin can interact with certain blood pressure medications.
The 1/16 applies: YOUR specific medications and dosages require
verification by YOUR doctor. This system cannot replace that
observation."

No ads. No confusion between advice and marketing. No WebMD
rabbit hole. No WiFi configuration. No password. Voice in. Truth out.
The gap is tagged: see your GP.

**Same person. Same question. One confuses. One informs and knows
where to stop.**

---

## 8. The Activist Under Surveillance

### Without BiPi (phone + encrypted messaging)

An activist in a country with restricted press freedom communicates
via Signal. The messages are encrypted, but: the phone connects to a
cell tower (location tracked), the app requires internet (usage
patterns visible), and the phone itself may be compromised (Pegasus,
etc.). The activist's contact list, message timing, and location
history are all available to a sufficiently motivated adversary.

### With BiPi (Law Pro Pack + Culture Pack)

The activist carries a BiPi in their pocket. No SIM card. No cell
connection. No WiFi. No Bluetooth. No network hardware of any kind.

They tap the Law Pro card. "Show me Article 19 of the ICCPR."

BiPi renders: "Everyone shall have the right to freedom of expression;
this right shall include freedom to seek, receive and impart
information and ideas of all kinds..."

Merkle-verified. Chain-hashed. Voice-authenticated. Tamper-evident.

They tap the Culture card. "Show me how my government's position
compares to the UDHR."

BiPi renders both 16/16 subsets. The government's position with full
fidelity. The UDHR with full fidelity. The gap between them — the
specific rights being restricted — tagged and visible.

No one knows the activist asked. No network trace. No cell tower log.
No cloud provider. No server request. The data was on the NFC card.
The computation was on the BiPi. The voice never left the room.

The only way to know what the activist asked is to physically take
the BiPi from their hands. And even then: the solace chain records
WHAT was queried but not WHY. The meaning lives in the 1/16 — in
the activist's mind. And that is sovereign.

**Same activist. Same question. One is visible to the state.
One is visible only to the person asking.**

---

## 9. The Doctor in a Rural Clinic

### Without BiPi (phone + intermittent internet)

A doctor in a rural clinic with unreliable mobile signal needs to
check a drug dosage. The phone has 1 bar. The medical app loads
partially. The formulary page times out. The doctor makes a decision
from memory. The memory is 3 years old.

### With BiPi (Medical Pack + solar)

The BiPi runs on solar. No internet needed. The Medical Pack has the
British National Formulary key entries compressed to geometric anchors.

"Amoxicillin dosage for child, 8 years, 25 kg, ear infection."

BiPi generates from pharmacology geometry. Bounded by weight, age,
indication. ΔS: 0.61 | Domain: Medical (Paediatric dosing)
Gap: 1/16 — allergies, contraindications, and individual response
require the doctor's clinical judgement (the observer gap IS the
doctor).

The answer arrives in 2 seconds. From geometry. No internet. No
timeout. No 3-year-old memory. The latest formulary data is on the
NFC card, tapped last month when the quarterly Medical update arrived.

**Same doctor. Same patient. One depends on a cell tower.
One depends on the sun.**

---

## 10. Two Countries, One Border, One BiPi

### Without BiPi

A family crosses from Northern Ireland to the Republic of Ireland.
The children's school teaches British history. The cousins' school
across the border teaches Irish history. Same events. Different
narratives. Neither school acknowledges the other's 16/16 subset.

The children grow up thinking the other side is wrong. The cycle
continues.

### With BiPi (History Pack)

Both children have BiPis. Both tap the History card.

Northern child: "Tell me about the Troubles."

BiPi renders: the British perspective. Terrorism, security, the Union.
ΔS: 0.68 | Domain: History (NI, Unionist perspective)

"Now the other side."

BiPi renders: the Irish perspective. Civil rights, oppression,
self-determination.
ΔS: 0.71 | Domain: History (NI, Nationalist perspective)

"Show me what the Good Friday Agreement actually says."

BiPi renders: power-sharing, dual identity, consent principle, human
rights protections. The agreement that WORKED because it acknowledged
the shared 1/16.

The Southern cousin does the same. Gets the same two perspectives.
Gets the same agreement. Gets the same gap tagged.

Two children. Two countries. Two schools. One BiPi. One geometry.
Both see both sides. Both see the gap. Both see the agreement that
sits in the gap.

**Same border. Same history. Same question. One perpetuates the cycle.
One shows the children what peace looks like: a shared 1/16.**

---

*Same person. Same question. Different tool. Different universe.*

*One deletes the gap. One tags it.*
*One surveils. One is sovereign.*
*One confuses. One informs.*
*One binges. One learns.*
*One depends on WiFi. One depends on the sun.*

*Build truth, not hallucination. Build with Solace.*
