"""Completeness and internal-consistency checks for SKILL.md.

These exist because SKILL.md was silently truncated in March 2026: the Drip on Ice
edit cut the file off in the middle of Mode 7, and Mode 8, the core engines, the
output structure and the quality gates disappeared. Every earlier check still
passed, because none of them looked at whether the file was whole.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT = (ROOT / "SKILL.md").read_text(encoding="utf-8")
BODY = TEXT.split("\n---\n", 1)[1] if TEXT.startswith("---") else TEXT


def test_code_fences_balanced():
    assert TEXT.count("```") % 2 == 0, "unclosed code fence — the file is probably truncated"


def test_every_mode_in_routing_table_is_defined():
    for n in range(1, 9):
        assert re.search(rf"^## .*MODE {n}:", BODY, re.M), f"MODE {n} has no section"


def test_core_sections_present():
    for heading in ("CORE ENGINES", "OUTPUT STRUCTURE", "QUALITY GATES", "FINAL DIRECTIVE"):
        assert re.search(rf"^## .*{heading}", BODY, re.M), f"missing section: {heading}"


def test_file_ends_cleanly():
    tail = TEXT.rstrip().splitlines()[-1]
    assert not tail.rstrip().endswith(":"), f"file ends mid-structure: {tail!r}"


def test_every_referenced_file_exists():
    for name in set(re.findall(r"`([A-Za-z_/-]+\.md)`", BODY)):
        assert (ROOT / name).exists(), f"SKILL.md references {name}, which does not exist"


def test_readme_lists_only_existing_files():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in set(re.findall(r"\*\*([A-Z_]+\.md)\*\*", readme)):
        assert (ROOT / name).exists() or (ROOT / "references" / name).exists(), \
            f"README advertises {name}, which does not exist"


def _grams(label: str) -> float:
    m = re.search(rf"^{label}:\s*~?(\d+)\s*g", BODY, re.M)
    assert m, f"recipe line '{label}:' not found"
    return float(m.group(1))


def test_drip_on_ice_yield_accounts_for_retention():
    """Ground coffee keeps roughly 2 g of water per gram of dose; that water never
    reaches the cup. The stated yield must be within 10% of what mass balance allows."""
    dose, water, ice, stated = (_grams(k) for k in ("Dose", "Hot water", "Ice in server", "Final yield"))
    expected = water - 2.0 * dose + ice
    assert abs(stated - expected) <= 0.10 * expected, \
        f"stated yield {stated} g, mass balance gives ~{expected:.0f} g"


def test_golden_cup_range_is_cited_correctly():
    """SCA Golden Cup strength is 1.15–1.35 % TDS; 1.15–1.45 is no published standard."""
    assert not re.search(r"1\.15\s*[-–]\s*1\.45", BODY)


REFS = (ROOT / "REFERENCES.md").read_text(encoding="utf-8")


def test_every_citation_resolves():
    """A citation tag that points nowhere is an invented citation."""
    defined = set(re.findall(r"^\*\*\[(R\d+)\]\*\*", REFS, re.M))
    for name in ("SKILL.md", "VARIETALS.md", "PROCESSING.md"):
        used = set(re.findall(r"\[(R\d+)\]", (ROOT / name).read_text(encoding="utf-8")))
        missing = used - defined
        assert not missing, f"{name} cites {sorted(missing)}, not in REFERENCES.md"


def test_every_reference_is_checkable():
    """Each entry must carry a DOI, a URL, a PubMed ID or an ISBN, so a reader can verify it."""
    entries = re.split(r"^\*\*\[R\d+\]\*\*", REFS, flags=re.M)[1:]
    assert entries, "no references found"
    for e in entries:
        body = e.split("\n\n**[")[0]
        assert re.search(r"doi\.org/|https?://|PubMed \d+|ISBN [\d-]+", body), \
            f"reference without a way to check it: {body[:80]!r}"


def test_skill_states_evidence_levels():
    for level in ("Standard", "Peer-reviewed", "Practice", "Inference", "Unverified"):
        assert level in BODY, f"evidence level '{level}' not defined in SKILL.md"
