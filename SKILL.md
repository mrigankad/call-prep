---
name: call-prep
description: |
  Turns a company name and a meeting goal into a one-page call prep brief: who they are with sources, dated recent news, likely priorities, our angle, five questions to ask, objections with answers, and the one outcome we want.
  Runs a checker that flags factual lines with no source, news older than 12 months, a question count other than five, and more or fewer than one stated outcome.
  Use when someone says "call prep", "prep for a call with", "meeting brief", "discovery call notes", "what should I ask them", or names a company and a meeting before a sales or partner call.
metadata:
  version: "1.0.0"
---

# Call prep

## Why it exists
A call goes badly when the person on our side walks in with a company summary from memory, a list of features to pitch, and no idea what the buyer is worried about this quarter. A one-page brief with sources, dated news, and one outcome keeps the meeting about the buyer and makes it easy to check that the facts are still true before the call.

Two things separate a useful brief from a pile of research:
- **Every fact points somewhere.** A reader can open the source and confirm it in a minute.
- **One outcome.** The meeting has one thing it has to produce. Everything else in the brief serves it.

## Working rules
- The brief fits on one page. Aim for 450 to 600 words in total.
- Plain words. No em or en dashes.
- Use only sources you opened, or that the user gave you. If a source could not be opened, say so in the brief.
- Mark our opinion as opinion, and inference as inference.
- Do not invent names, job titles, quotes, numbers or dates. If a contact is not known, write "contact not confirmed".

## How to work
1. **Confirm the meeting goal** in one sentence, plus the attendees' roles if known. If the goal is missing, ask once. Without a goal there is no outcome, and without an outcome the brief cannot pass.
2. **Gather sources.** Start with the company's own site (about, product, press page), then press releases and filings, then news. Prefer news from the last 12 months. Record each source as `[S1]`, `[S2]` and so on, with title, publisher, date and URL. Read `references/source-log.md`.
3. **Write who they are.** Three to five facts: what they sell, to whom, where they operate, size if they state it. Each line ends with a source marker.
4. **Write recent news.** Two to four items, newest first. Each item has a date in `YYYY-MM-DD`, `YYYY-MM` or `Month YYYY` form, one sentence on what happened, and a source. Flag anything older than 12 months and keep it only if it still shapes their priorities.
5. **Write likely priorities.** Three items. Each is tied to a fact from sections 3 or 4. Label a guess as "inferred".
6. **Write our angle.** One paragraph that links one of our offers to one of their priorities. Mark it as our view.
7. **Write five questions.** Use `references/question-bank.md`. Each question should make the buyer talk about a priority, not answer yes or no.
8. **Write objections and answers.** Two to four objections, each with an answer we can back with a source or a known fact.
9. **Write the one outcome.** One sentence: the next step, the person who takes it, and the date only if the user gave one.
10. **Check and fix.** Save as `brief.md` and run `python -I scripts/check_prep.py brief.md`. Fix every FAIL. Resolve each WARN or write down why it stays. Run again until the score is at least 90 with no FAILs. Use `references/objection-playbook.md` for the answers.

## Output spec
A markdown file with these sections, in this order:
- `# Call prep: <company>` with the meeting goal on the next line
- `## Who they are`
- `## Recent news`
- `## Likely priorities`
- `## Our angle`
- `## Questions to ask` (numbered 1 to 5)
- `## Objections and answers`
- `## Outcome we want` (one sentence)
- `## Sources` (`[S1]` to `[Sn]`, each with title, publisher, date, URL)

The checker output goes under the brief, with the score and any WARN kept.

## Worked example
Input: company "Harbor Lane Logistics", a regional freight carrier. Meeting goal: agree a two-week route data review with their operations lead.

What the brief leads with. Three facts about them, each sourced: three distribution centres in the north and one in the south, a fleet of about 240 vehicles, a second warehouse opened in the south in October. Two dated news items from the last 12 months, plus one from March of the previous year flagged as older than 12 months and kept because the electric van pilot is now the main fleet plan.

Priorities are labelled as inferred. The warehouse and a route planner job posting suggest cost per route as the first priority.

Our angle names one priority and one offer: the route planning module, with a two-week review as the first step.

Five questions, each open. The first uses the warehouse fact. The last one finds the decision path.

Objections: two prepared, the old tool that did not stick and the south site still settling. Each answer ends with a question that hands the call back.

Outcome, one sentence: agree a two-week route data review with their operations lead, with the start date set on the call.

The sample in `scripts/examples/brief.sample.md` scores 96 with one WARN kept on purpose. The bad sample scores 46 because its facts have no sources, one news item is undated, and the outcome bundles three actions.

## 1. Source every factual line
A factual line is any bullet in who they are, recent news or priorities. Each one ends with a source marker such as `[S2]` or carries a URL.
Before: "They run three distribution centres in the north."
After: "They run three distribution centres in the north [S1]."

## 2. Use markers, not footnote prose
Keep the body clean. Put the detail in the Sources section and cite by marker.
Before: "According to their annual report published last spring..."
After: "Revenue grew 14% in the last reported year [S3]."

## 3. Date every news item
A news item with no date is a rumour until someone dates it. Use the date of the event, not the date of the article, and say which one when they differ.
Before: "They announced a new warehouse."
After: "2026-10 Announced a second warehouse in the south [S2]."

## 4. Flag news older than twelve months
The checker marks it as a WARN. Keep it only when it still shapes a current priority, and say that in the line.
Before: "2024-03 Opened a pilot in the east [S4]."
After: "2024-03 Opened a pilot in the east [S4]. Older than 12 months, kept because the pilot is now the main expansion plan."

## 5. Label inference
Some priorities are read between the lines. Say so.
Before: "Priority: cutting delivery costs."
After: "Priority: cutting delivery costs (inferred from the 2026-10 warehouse move and a hiring page for route planners) [S2][S5]."

## 6. Keep the angle to one priority
Our angle names one of their priorities and one of our offers. Two priorities make a brochure.
Before: "We help with costs, growth, compliance and their hiring."
After: "Our route planning module targets the delivery-cost priority above, and the first step is a two-week review of their current route data."

## 7. Exactly five questions
The checker counts. Five is enough to fill the call without a list that nobody reads.
Before: seven questions, two of them yes or no.
After: five numbered questions, each starting with what, how or why.

## 8. Questions open the buyer up
A question the buyer can answer with "yes" gives you nothing. Ask about their priority, their process or the decision.
Before: "Do you have a problem with route costs?"
After: "What did route costs look like the last time you reviewed them, and who made the call?"

## 9. Say what the buyer should be thinking
Do not put a sales pitch into the who-they-are section. That section is for facts about them. Pitch only in the angle.

## 10. Objections come with answers we can back
Each answer needs a fact, a reference or a test we can run. "Our product is the best" is not an answer.
Before: "Objection: too expensive. Answer: we are great value."
After: "Objection: too expensive. Answer: the pilot is fixed-scope and ends with a cost-per-route number they can compare [S6]."

## 11. Exactly one outcome
The meeting produces one thing. Two outcomes means neither gets pursued. The checker fails zero or more than one.
Before: "Outcome: book a follow-up, send the deck, and agree on a pilot."
After: "Outcome: agree a two-week route data review with their operations lead."

## 12. The outcome names a next step and a person
An outcome with no owner stays open. Name the role on their side who takes the step.

## 13. No invented names, titles or quotes
If a person is not confirmed by a source, do not name them. If a quote is not in a source, do not quote it.

## 14. Numbers need a source
Any number in the brief has a marker next to it. A number in our angle is a claim, so it needs a source too.
Before: "We cut route costs by a fifth for similar fleets."
After: "We cut route costs by a fifth for similar fleets in a 2025 pilot [S7]."

## 15. Say what you could not find
A gap is useful information. "No news found in the last 12 months" tells the caller to ask about it.

## 16. Stop at one page
If the brief runs past 600 words, cut the least useful fact from who they are, then the least useful news item. Do not shrink the font.

## When not to act
- The company is a person's private concern or a private individual. Do not build a dossier on a person. Prepare for the company's business only.
- The user wants a brief about a competitor to use in an unfair comparison. Offer a fact-based comparison with sources instead.
- No sources can be opened and the user has none to give. Say so and stop. A brief with no sources fails the rule that matters most.
- The meeting is with a regulator or a court. Use the legal team's process, not this one.

## What to return
- The brief in the output spec order, or the path to `brief.md`.
- The checker score, for example "Score: 92/100", and each WARN kept with one sentence on why.
- The one outcome, quoted exactly.
- Any source that could not be opened, so the user knows where the brief is thin.

## References
- `references/source-log.md`: how to record sources, rank them, date them and write the Sources section.
- `references/question-bank.md`: five-question sets by meeting type, with good and bad examples.
- `references/objection-playbook.md`: common objections, answer structure, and how to check an answer before the call.
- `scripts/check_prep.py`: dependency-free checker. Run `python -I scripts/check_prep.py brief.md`. Use `--today YYYY-MM-DD` to test news age against a fixed date. Samples are in `scripts/examples/`.
