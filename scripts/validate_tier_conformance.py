#!/usr/bin/env python3
"""Check published base-tier obligations against the adopter checklist.

This validates document parity, not the truth or sufficiency of adopter evidence.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / "docs/conformance"
EXPECTED = {"M": 7, "O": 9, "A": 7}


def rows(text, tier, checklist=False):
    result = {}
    for line in text.splitlines():
        fields = [field.strip() for field in line.strip("|").split("|")]
        if not fields or not re.fullmatch(rf"{tier}-\d+", fields[0]):
            continue
        if len(fields) != (6 if checklist else 4) or any(not f for f in fields[:4]):
            raise ValueError(f"malformed requirement row: {line}")
        if fields[0] in result:
            raise ValueError(f"duplicate obligation: {fields[0]}")
        result[fields[0]] = tuple(fields[1:4])
    return result


def compare(profile, checklist, tier):
    expected = {f"{tier}-{i}" for i in range(1, EXPECTED[tier] + 1)}
    if set(profile) != expected or profile != checklist:
        raise ValueError(f"{tier}: scope, obligation, applicability or assessment mismatch")


def reported_eligibility(requirements, responses):
    """Check reported checklist decisions, not evidence authenticity or truth."""
    for ident, (_, applicability, _) in requirements.items():
        response = responses.get(ident, {})
        if not response.get("evidence"):
            return False
        if response.get("result") == "Yes":
            continue
        if (response.get("result") == "N/A"
                and applicability != "Required"
                and response.get("condition_false") is True):
            continue
        return False
    return True


def boundary_cases(tiers):
    inherited = {}
    for tier, obligations in tiers.items():
        inherited.update(obligations)
        yes = {ident: {"result": "Yes", "evidence": "reviewed-fixture"} for ident in inherited}
        assert reported_eligibility(inherited, yes)
        critical = {"M": "M-7", "O": "O-9", "A": "A-7"}[tier]
        missing = {key: record for key, record in yes.items() if key != critical}
        assert not reported_eligibility(inherited, missing)
        no = dict(yes, **{critical: {"result": "No", "evidence": "reviewed-fixture"}})
        assert not reported_eligibility(inherited, no)
        na = dict(yes, **{critical: {"result": "N/A", "evidence": "scope-fixture", "condition_false": True}})
        assert reported_eligibility(inherited, na) == (tier == "M")
        na[critical].pop("evidence")
        assert not reported_eligibility(inherited, na)
        if tier != "M":
            inherited_failure = dict(yes, **{"M-1": {"result": "No", "evidence": "reviewed-fixture"}})
            assert not reported_eligibility(inherited, inherited_failure)


def main():
    checklist = (ROOT / "tsmm-conformance-checklist.md").read_text()
    tiers = {}
    for tier, name in zip(EXPECTED, ("minimal", "operational", "assured")):
        profile = rows((ROOT / f"tsmm-profile-{name}.md").read_text(), tier)
        actual = rows(checklist, tier, checklist=True)
        compare(profile, actual, tier)
        tiers[tier] = profile
        # Falsify each parity axis using the actual published rows.
        key = next(iter(profile))
        mutations = [{k: v for k, v in actual.items() if k != key}]
        for index in range(3):
            changed = list(actual[key]); changed[index] += " changed"
            mutations.append(dict(actual, **{key: tuple(changed)}))
        for mutation in mutations:
            try:
                compare(profile, mutation, tier)
            except ValueError:
                continue
            raise AssertionError(f"{tier}: altered checklist accepted")
    boundary_cases(tiers)
    print("tier conformance parity: 23 obligations; 12 negative mutations and 17 reported eligibility cases passed")


if __name__ == "__main__":
    main()
