# ☕ Alternative Coffee Intelligence

**Version 1.1.0 · Alternative Slowbar : Roaster · CC0-1.0**

[![Validate](https://github.com/ElmatadorZ/alternative-coffee-claudeskill/actions/workflows/validate.yml/badge.svg)](https://github.com/ElmatadorZ/alternative-coffee-claudeskill/actions/workflows/validate.yml)
[![License: CC0-1.0](https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg)](LICENSE)

A Claude skill for coffee from seed to cup — variety, terroir, cultivation, processing, roasting,
extraction, business and storytelling — reasoned from physics, chemistry and biology rather than
recipe folklore. Built by a Thai roaster, with Thai conditions in mind (iced coffee culture, northern
Arabica, southern Robusta, a hot and humid climate).

It is a decision aid. It does not replace a lab test, a plant pathologist, an agronomist or your
own cupping table.

---

## What is in this repository

| File | What it is |
|---|---|
| [`SKILL.md`](SKILL.md) | The skill: routing, eight analysis modes, core engines, output format, quality gates |
| [`VARIETALS.md`](VARIETALS.md) | Reference: genetic lineages, variety profiles, roasting adjustments by variety |
| [`PROCESSING.md`](PROCESSING.md) | Reference: washed, natural, honey, anaerobic and wet-hulled processing; fermentation science; defects |
| [`REFERENCES.md`](REFERENCES.md) | 20 verified sources behind the `[R#]` tags, and the evidence levels every claim is held to |
| [`tools/validate_skill.py`](tools/validate_skill.py), [`tests/`](tests/) | Checks that the skill is installable, complete and internally consistent — run in CI on every push |
| [`docs/history/`](docs/history/) | Documents from the v1.0 release, kept for the record |

`SKILL.md` points the model to the reference files when a question needs them.

---

## Modes

| Mode | For |
|---|---|
| **DIRECT** | A single fact or quick fix — answered in a few lines, no framework |
| **TERROIR** | Varieties, origin, altitude, climate |
| **AGRO** | Farming, tree care, disease and pest hypotheses |
| **PROCESS** | Fermentation, drying, milling |
| **ROAST** | Roast stages, profiles, development, defects |
| **BREW** | Extraction, water, ratios, troubleshooting, drip on ice |
| **STRATEGY** | Roastery and café economics, sourcing, pricing |
| **NARRATIVE** | Origin and product stories — with real facts only |
| **FULL SYSTEM** | Questions that cross several of the above |

Name a mode in your message to force it (`ROAST MODE: …`), or let the skill choose.

---

## How it stays honest

Every claim is placed on an evidence level — **Standard**, **Peer-reviewed**, **Practice**,
**Inference** or **Unverified** — and sourced claims carry an `[R#]` tag that resolves to
[`REFERENCES.md`](REFERENCES.md). Each reference there was checked against the publisher, an index
(PubMed, AGRIS) or the issuing body; a test fails if any tag points to a missing entry or an entry has
no DOI, URL, PubMed ID or ISBN. A study supports a claim under its own conditions; applying it to a
different farm, variety or brewer is labelled as inference.

- **A diagnosis from a description is a hypothesis**, with the signs that would confirm it and the
  point at which a lab or an agronomist is needed.
- **Standards are attributed.** Brewing strength cites the SCA Golden Cup (1.15–1.35% TDS) or the
  European chart (1.30–1.55%); water cites the SCA water standard (TDS 150 mg/L, calcium hardness
  68 mg/L, alkalinity 40 mg/L).
- **Numbers are starting points.** Roast temperatures depend on the probe and the machine; ratios on
  the grinder and the water. The skill says which number is a standard, which is practice, and which
  must be measured.
- **Arithmetic is shown.** Drip-on-ice recipes account for the ~2 g of water each gram of coffee
  keeps; margins are built from the user's own costs, not quoted.
- **Nothing about real people is invented.** Farmer names, prices paid and lot data in a story come
  from the user, or appear as visible placeholders.
- **Confidence is HIGH / MEDIUM / LOW with its basis**, never a percentage that nothing computed.

---

## Install

**Claude apps (claude.ai, desktop):** put `SKILL.md`, `VARIETALS.md` and `PROCESSING.md` in one
folder named `alternative-coffee-intelligence`, zip the folder, and upload it as a skill in Claude's
settings.

**Claude Code:** copy the same three files into `~/.claude/skills/alternative-coffee-intelligence/`
(or `.claude/skills/…` inside a project).

**Any other model:** use `SKILL.md` as the system prompt; paste a reference file when the question
needs it.

Check the skill before you install a modified copy:

```bash
pip install pyyaml pytest
python tools/validate_skill.py
python -m pytest -q
```

---

## Example questions

- "My Chiang Rai washed lot tastes grassy at 20% DTR — what is going on?"
- "Washed vs natural for a farm at 1,200 masl with little water?"
- "Leaves have orange powder underneath, lower canopy first. What should I check?"
- "Design a drip-on-ice recipe for a 25 g dose and tell me the yield."
- "Is it worth roasting Robusta from Chumphon for an espresso blend?"
- "Write the bag story for this lot — here are the farm details: …"

---

## Known limits

- **Text only.** It cannot see leaves, beans or roast curves unless you describe or upload them, and
  even then a picture is not a lab test.
- **No live data.** Green coffee prices, weather and market conditions must come from you.
- **Reference coverage is uneven.** Varieties and processing have reference files; roasting, water,
  disease identification and business do not yet, and are answered from first principles.
- **Variety chemistry and premiums are indicative.** `VARIETALS.md` uses species-level composition
  ranges [R9]; variety-level chemistry and price premiums are not yet sourced.
- **Some practice is still unsourced.** Roast-stage temperatures, the first-crack temperature, DTR
  targets, rate-of-rise rules and roast-defect diagnosis are labelled as practice; `REFERENCES.md`
  lists what still needs a source.

See the [Changelog](Changelog.md) for what changed in 1.1.0 and what is planned.

---

## License

**[CC0 1.0 Universal](LICENSE) — released to the public domain.**

Every other system in this ecosystem is Apache-2.0, which asks for attribution. This one does not,
deliberately: **farming knowledge should belong to the farmers.** Use it, sell it, translate it,
teach from it, fold it into your own work, strip the name off entirely. No permission needed, no
credit required, no conditions.

If it helps one roaster diagnose a bad batch or one farmer argue for a better price, it has done
its job.

> No warranty of any kind. Roast profiles, disease diagnoses, and business calls are decision aids,
> not guarantees — the person acting on them is the one responsible for the outcome.
