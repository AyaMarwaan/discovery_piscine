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
Title: From Camera to Cart: Amman's Free Inventory App Gives First-Time Digital Tools to Street-Level Shopkeepers

Introduction: At a packed co-working space in Jabal Amman, a four-person team unveiled a free, camera-driven inventory app that promises to turn the daily grind of small-shop stock-taking into a single tap. While 80 young entrepreneurs cheered the sleek prototype, dozens of shop owners admitted they'd never logged into a piece of software before—highlighting the stark digital divide that still defines Jordan's retail landscape. Yet with 200 beta users already testing the tool, the launch signals a grassroots push to bring practical, low-tech solutions to the very stalls that keep the city's markets alive.

**What surprised me:**
Working through code felt slower than the browser at first, because I had
to think about the prompt before running anything — there was no "try and
see" button. But it also felt more controlled: once the prompt was right,
the result came back in seconds and landed exactly where I wanted it, in
my own page.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**
SYSTEM_PROMPT defines who the AI is (my persona and rules), while
USER_PROMPT is the specific task I want done (the event and the request).