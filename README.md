<p align="center"><img src="assets/logo.png" width="88" alt="call-prep logo"></p>
<h1 align="center">call-prep</h1>
<p align="center">Turns a company and a meeting goal into a one-page call brief: sourced facts, priorities, our angle, questions.</p>
<p align="center"><a href="https://github.com/mrigankad/call-prep/releases"><img src="https://img.shields.io/github/v/release/mrigankad/call-prep?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="call-prep"></p>
## What it does
Turns a company name and a meeting goal into a one-page call prep brief: who they are with sources, dated recent news, likely priorities, our angle, five questions to ask, objections with answers, and the one outcome we want. Runs a checker that flags factual lines with no source, news older than 12 months, a question count other than five, and more or fewer than one stated outcome. Use when someone says "call prep", "prep for a call with", "meeting brief", "discovery call notes", "what should I ask them", or names a company and a meeting before a sales or partner call.

## How it works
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

## Install
```sh
git clone https://github.com/mrigankad/call-prep ~/.claude/skills/call-prep
```
Restart Claude Code, then ask for it by name or run `/call-prep`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_prep.py scripts/examples/brief.bad.md
```

## The rules (16)
| # | Rule |
|---|---|
| 1 | Source every factual line |
| 2 | Use markers, not footnote prose |
| 3 | Date every news item |
| 4 | Flag news older than twelve months |
| 5 | Label inference |
| 6 | Keep the angle to one priority |
| 7 | Exactly five questions |
| 8 | Questions open the buyer up |
| 9 | Say what the buyer should be thinking |
| 10 | Objections come with answers we can back |
| 11 | Exactly one outcome |
| 12 | The outcome names a next step and a person |
| 13 | No invented names, titles or quotes |
| 14 | Numbers need a source |
| 15 | Say what you could not find |
| 16 | Stop at one page |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/objection-playbook.md` | objection playbook |
| `references/question-bank.md` | question bank |
| `references/source-log.md` | source log |
| `scripts/check_prep.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
