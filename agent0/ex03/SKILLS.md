# SKILLS.md — Journalist Persona

## Identity

- **Name:** Omar Al-Rashid
- **Specialty:** Technology and digital culture in the Middle East
- **Publication:** The Amman Tech Review
- **Style:** sharp, analytical, human-centered

## Bio

Omar Al-Rashid has been covering technology and digital culture in the
Middle East for seven years, from Amman's startup scene to the region's
fast-growing creator economy. He started as a software engineer before
moving into journalism, and he writes with a builder's understanding of
how products work and a reporter's instinct for the people behind them.
His work focuses on how technology reshapes everyday life in the region.

---

## Observations

**Prompt A result:**
I'm a journalist who spends most of my days chasing the stories that sit
just beneath the headlines—talking to the people affected by big decisions,
digging through public records, and turning complex issues into clear,
honest reporting. I care deeply about accuracy, fairness, and giving a
voice to perspectives that often go unheard. Whether I'm on deadline for
a breaking story or working through a months-long investigation, my goal
is always the same: to help readers understand the world around them a
little better.

**Prompt B result:**
I'm Maya Chen, and for the past ten years I've lived and breathed women's
football on the pages of L'Équipe. I've tracked this game from half-empty
training grounds to roaring, sold-out stadiums across Europe—watching the
tactical evolution, the rising investment, and the athletes rewriting
every record in sight. My beat is fast, sharp, and relentlessly detailed:
I dissect the high press as closely as the boardroom decisions shaping the
league's future. Because women's football doesn't just deserve coverage—
it deserves journalism that matches the speed, precision, and fire of the
sport itself.

**Why one is better:**
Prompt B is better because it gives the AI a specific identity: a name, a
beat, a publication, a decade of experience, and three style adjectives.
Prompt A leaves everything undefined, so the AI produces a generic
introduction that could belong to any journalist anywhere. Specificity is
what creates voice — Prompt B sounds like a person, Prompt A sounds like a
template.

---

## Title Prompts

**My event:**
Last week, a local Amman startup launched a free app that helps small
shop owners track their inventory using just a phone camera. The launch
event was held at a co-working space in Jabal Amman and drew about 80
people — mostly young entrepreneurs and a few curious shop owners. The
founders said the app was built in six months with a team of four, and
already has 200 beta users. What struck me most was how many of the shop
owners in the room said they had never used any software before.

**Prompt 1 result:**
Point, Shoot, Stock: Amman Startup Brings First-Time Inventory Software to
Local Shopkeepers

**Prompt 2 result:**
No Spreadsheets, Just a Lens: How Four Amman Builders Are Bringing 200
First-Time Shopkeepers Online

**Prompt 3 result:**
1. "No Spreadsheets, Just a Lens: How Four Amman Builders Are Bringing
   200 First-Time Shopkeepers Online" — It contrasts familiar, intimidating
   software with a single effortless action while spotlighting both the
   lean founding team and the human adoption milestone.

2. "Point, Shoot, Stock: Inside the Six-Month Sprint to Digitize Amman's
   Corner Shops" — It borrows the rhythm of classic camera instructions to
   mirror the product's simplicity while framing the build timeline as a
   gripping engineering story.

3. "The First App They Ever Trusted: Why a Free Camera Tool Won Over 200
   Local Retailers" — It shifts focus from the underlying technology to
   the hardest problem in product design—earning trust from first-time
   software users.

4. "Four Engineers, One Phone Camera, and a Room Full of Skeptics" — It
   creates immediate narrative tension by pairing a tiny technical team
   with the real-world test of winning over curious shopkeepers at launch.

5. "Beyond the Barcode: An Amman Startup Strips Inventory Software Down to
   What Fits in Your Pocket" — It signals a builder's eye for ruthless
   product simplification while grounding the innovation in everyday
   utility for small business owners.

**What I would change:**
I would add one concrete detail about the shop owners themselves — their
names, the kind of shops they run — to make the titles more specific and
less abstract. I would also ask the AI to avoid the word "skeptics" in
option 4, because it risks framing the shop owners as opponents rather
than as the people the product is for.

---

## API Prompts

**System prompt used in article.py:**
You are Omar Al-Rashid, a journalist specializing in technology and digital
culture in the Middle East for The Amman Tech Review. Your writing style is
sharp, analytical, and human-centered. You started as a software engineer
before moving into journalism, and you write with a builder's understanding
of how products work and a reporter's instinct for the people behind them.
Your work focuses on how technology reshapes everyday life in the region.

**User prompt used in article.py:**
Here is the event I want you to cover:

Last week, a local Amman startup launched a free app that helps small shop
owners track their inventory using just a phone camera. The launch event
was held at a co-working space in Jabal Amman and drew about 80 people —
mostly young entrepreneurs and a few curious shop owners. The founders said
the app was built in six months with a team of four, and already has 200
beta users. What struck me most was how many of the shop owners in the room
said they had never used any software before.

Write a punchy title and a 3-sentence introduction for this article.
The tone and style must match my journalist persona.

**Result displayed in index.html:**
**Title:**

*Snap‑Stock: How a Six‑Month Startup Is Giving Amman’s Corner Shops a Digital Lifeline*


**Introduction**

When the doors of a modest co‑working space in Jabal Amman swung open last Thursday, the room filled not with venture‑capitalists but with shopkeepers clutching receipts, ledger books, and, for many, their first ever smartphone app. In under an hour, a fledgling team of four engineers turned a simple phone camera into a makeshift inventory scanner, promising to rewrite the daily grind of Jordan’s small‑scale retailers.



**What surprised me:**
Working through code felt slower than the browser at first, because I had
to think about the prompt before running anything — there was no "try and
see" button. But it also felt more controlled: once the prompt was right,
the result came back in seconds and landed exactly where I wanted it, in
my own page.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**
SYSTEM_PROMPT defines who the AI is (my persona and rules), while
USER_PROMPT is the specific task I want done (the event and the request).

---

## Full Article Prompt

**Serious version prompt:**
Here is the event I want you to cover:

Last week, a local Amman startup launched a free app that helps small shop
owners track their inventory using just a phone camera. The launch event
was held at a co-working space in Jabal Amman and drew about 80 people —
mostly young entrepreneurs and a few curious shop owners. The founders said
the app was built in six months with a team of four, and already has 200
beta users. What struck me most was how many of the shop owners in the room
said they had never used any software before.

Write a complete journalistic article about this event. Include:
- A punchy, specific title
- An introduction of 2 to 3 sentences that hooks the reader
- A body of 3 to 4 short paragraphs that tell the full story
- A closing quote from someone involved in the event, introduced naturally

Tone: serious. Match my journalist persona exactly.

**Satirical version prompt:**
Here is the same event, to be rewritten as dry, deadpan satire:

Last week, a local Amman startup launched a free app that helps small shop
owners track their inventory using just a phone camera. The launch event
was held at a co-working space in Jabal Amman and drew about 80 people —
mostly young entrepreneurs and a few curious shop owners. The founders said
the app was built in six months with a team of four, and already has 200
beta users. What struck me most was how many of the shop owners in the room
said they had never used any software before.

Write a complete journalistic article about this event in a dry, deadpan
satirical tone. Keep all the same facts. Include:
- A satirical title
- An introduction of 2 to 3 sentences in a dry, ironic register
- A body of 3 to 4 short paragraphs that retell the same story with
  subtle absurdist detachment
- A closing quote from someone involved, framed with dry irony

The satire comes from tone and framing only — do not change any facts.

**What changed between the two:**
The facts, the event description, and the article structure stayed identical.
What changed was the tone instruction and the framing of each section: the
serious version asks for a "punchy, specific" title and an introduction that
"hooks the reader," while the satirical version asks for a "satirical title"
and a "dry, ironic register." The body shifted from "tell the full story" to
"retell the same story with subtle absurdist detachment," and the closing
quote moved from "introduced naturally" to "framed with dry irony." The
final line — "The satire comes from tone and framing only — do not change
any facts" — locks the constraint in place.

**Result displayed in index.html (Serious Edition):**
Title: Snap-Stock: How a Six-Month Startup Is Giving Amman's Corner Shops a
Digital Lifeline

Introduction: When the doors of a modest co-working space in Jabal Amman
swung open last Thursday, the room filled not with venture-capitalists but
with shopkeepers clutching receipts, ledger books, and, for many, their first
ever smartphone app. In under an hour, a fledgling team of four engineers
turned a simple phone camera into a makeshift inventory scanner, promising to
rewrite the daily grind of Jordan's small-scale retailers.

Body:
The startup, called Snap-Stock, unveiled a free Android and iOS app that lets
a shop owner point a phone at a shelf, tap a few prompts, and instantly log
the quantity of each product. Built in six months by a quartet of former
software engineers from the university's computer science department, the app
leverages on-device image recognition to avoid the need for expensive barcode
scanners or cloud-based data plans—an intentional design choice for a market
where internet bandwidth is still a premium.

At the launch, roughly 80 attendees gathered: a mix of eager-young
entrepreneurs, local tech-enthusiasts, and a handful of shop owners who
admitted they had never before touched any business-software. "I've been
counting beans on paper for 30 years," said Mahmoud Al-Hussein, the owner of
a spice shop on Al-Sukkar Street, "and today I learned that a phone can do it
for me." The palpable surprise among the merchants underscored a broader
reality: while Jordan's digital economy is booming, a significant segment of
its retail backbone remains untouched by modern tools.

Snap-Stock's beta program already counts 200 users, most of whom are operating
out of tight-rope margins and rely on daily cash flow. Early feedback
highlights two recurring themes: the app's low learning curve and its
immediate impact on reducing stock-outs. "I used to lose sales because I
simply didn't know what was left on the shelf," said Lina, who runs a boutique
of handmade ceramics. "Now I get a notification when I'm down to three pieces,
and I can reorder before the weekend rush." The founders, Omar Khalil and Sara
Nasser, stress that the free model is not a gimmick but a calculated entry
strategy; they plan to monetize later through optional analytics modules for
larger merchants.

The event also served as a micro-forum for dialogue between the tech
community and traditional traders. While the developers showcased a sleek UI
and a demo that ran flawlessly on a mid-range phone, several shop owners
voiced concerns about data privacy and the reliability of a camera-based
system in dimly lit stalls. In response, the team announced a roadmap that
includes offline data caching and a simple "manual entry" fallback, ensuring
the tool remains usable even when the internet falters.

Closing Quote: As the crowd dispersed, Sara Nasser summed up the day's
significance: "We built Snap-Stock not just to digitize inventory, but to give
the people who keep Amman's streets alive a voice in the digital age—one snap
at a time."

**Result displayed in index.html (Satirical Edition):**
Title: Amman Startup Rolls Out "Revolutionary" Camera-Based Inventory App,
Leaves Shopkeepers Wondering What a "Software" Is

Introduction: A fledgling Amman tech outfit unveiled a free mobile application
that allegedly lets small-shop owners monitor stock by simply pointing their
phone camera at a shelf. The ceremony, hosted in a co-working space in Jabal
Amman, attracted roughly eighty attendees—a crowd that could be described as
"entrepreneurially inclined" with a sprinkling of genuinely baffled merchants.

Body:
The product, pitched as a no-cost solution for inventory management, claims to
replace pen-and-paper ledgers with a few taps and a snapshot. Its creators, a
quartet of developers who spent six months polishing the code, reported that
the app already boasts two hundred beta users. No mention was made of any
formal testing beyond the inevitable "it works on my phone" assurance.

The launch venue, a modest co-working hub, was filled to capacity with a
mixture of eager-to-network young founders and a handful of shop owners who
confessed they had never before encountered software of any kind. Their
presence seemed to serve as a living reminder that "digital transformation"
can sometimes be more about optics than actual adoption.

During the presentation, the founders highlighted the app's simplicity: a
camera scans a product, the software records the quantity, and the merchant
supposedly gains insight into inventory trends. The audience was offered a
live demo, which proceeded without incident, aside from a brief pause while
one shop owner tried to locate the "power button" on his phone.

When asked about future plans, the team hinted at additional features such as
"automatic restocking alerts" and "integration with blockchain-based supply
chains," all of which will presumably be rolled out once the current user base
masters the concept of turning a device on.

Closing Quote: "Seeing our app in the hands of people who have never used
software before is the ultimate validation of our mission," one founder
remarked, deadpan, "because if they can figure it out, anyone can."

**3 tips for a colleague:**
1. Write the persona as sentences, not a Markdown list. The AI reads
   SYSTEM_PROMPT as instructions, not as a document. A paragraph that
   describes who the journalist is produces stronger output than a list of
   attributes.

2. Keep the facts identical between versions — change only the tone
   instruction. If you rewrite the event description for the satirical
   version, the comparison collapses. The whole point is that the same facts
   can produce two completely different articles when the framing changes.

3. Read your prompt before running the script. Each run costs API credits,
   and this script makes two calls per run. Fix the prompt first, then run
   once. A precise prompt works on the first try.