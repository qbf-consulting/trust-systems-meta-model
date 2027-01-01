#!/usr/bin/env python3
"""Qualify the proposed successor; never overwrite the 2026.3 receipt."""
import copy
import datetime
import importlib
import json
import pathlib
import sys
import tempfile
from jsonschema import Draft7Validator, FormatChecker
from qualify_tsms_decision_resolution import ROOT, TSMM_REPO, TIS_REPO, TGA_REPO, fetch

TSMM_COMMIT = "0a59c2d5d5c89f2f4413c7f1aac45d907bf46530"
TIS_COMMIT = "45f652de3e655bb1528e7b9416f5a269c7e4753b"
TGA_COMMIT = "40bc2c49d006784195d7c3fe4829ce51da4cd4d1"
OUTPUT = ROOT / "artifacts/e2e/decision-resolution-successor/qualification.json"


def cases(fixtures):
    valid, pending = fixtures["resolved"], fixtures["unresolved"]
    yield "resolved", valid, True, True, "resolved"
    yield "unresolved", pending, True, True, "unresolved"
    mutations = [
        ("invalid-uri", valid, ("transition_basis", "evidence_refs"), ["not a URI"], False, True, "indeterminate"),
        ("extra-property", valid, ("override_authority",), True, False, True, "indeterminate"),
        ("short-proposition", valid, ("condition", "proposition"), "short", False, True, "indeterminate"),
        ("resolved-before-established", valid, ("condition", "resolved_at"), "2026-09-27T00:00:00Z", True, False, "indeterminate"),
        ("observed-before-resolution", valid, ("observed_at",), "2026-09-27T00:00:00Z", True, False, "indeterminate"),
        ("unresolved-observed-too-early", pending, ("observed_at",), "2026-09-27T00:00:00Z", True, False, "indeterminate"),
        ("invalid-date", valid, ("condition", "resolved_at"), "2026-02-30T00:00:00Z", False, False, "indeterminate"),
        ("equal-established", valid, ("condition", "resolved_at"), "2026-09-28T01:55:00Z", True, True, "resolved"),
        ("offset-equivalent", valid, ("condition", "resolved_at"), "2026-09-28T03:55:00+02:00", True, True, "resolved"),
        ("fraction-after-observation", valid, ("condition", "resolved_at"), "2026-09-28T02:00:00.000000001Z", True, False, "indeterminate"),
        ("unsupported-context", valid, ("transition_basis", "primary_category"), "evaluation_context_change", True, True, "indeterminate"),
        ("peer-pressure", valid, ("transition_basis", "primary_category"), "peer_pressure", False, True, "indeterminate"),
    ]
    for label, base, path, value, schema_ok, chronology_ok, expected in mutations:
        record = copy.deepcopy(base)
        target = record
        for key in path[:-1]:
            target = target[key]
        target[path[-1]] = value
        yield label, record, schema_ok, chronology_ok, expected
    record = copy.deepcopy(valid)
    del record["provenance"]
    yield "missing-provenance", record, False, True, "indeterminate"


def qualify(validator, chronology, consume, fixtures):
    results = []
    for label, record, expected_schema, expected_chronology, expected in cases(fixtures):
        schema_ok, chronology_ok = validator.is_valid(record), chronology(record)
        actual = consume(record)
        passed = (schema_ok == expected_schema and chronology_ok == expected_chronology
                  and actual == expected and (actual != "resolved" or (schema_ok and chronology_ok)))
        results.append(dict(case=label, schemaValid=schema_ok, chronologyValid=chronology_ok,
                            expected=expected, actual=actual, status="pass" if passed else "fail"))
    return results


def evaluate():
    semantic = json.loads(fetch(TSMM_REPO, TSMM_COMMIT, "model/decision-resolution-semantics.json"))
    if semantic != json.loads((ROOT / "model/decision-resolution-semantics.json").read_text()):
        raise ValueError("TSMM semantic source differs from pin")
    invariants = {item["id"]: item for item in semantic["invariants"]}
    if set(invariants) != {"TSMM-DR-01", "TSMM-DR-02", "TSMM-DR-03"}:
        raise ValueError("unexpected semantic invariants")
    schema = fetch(TIS_REPO, TIS_COMMIT, "decision/decision-resolution-evidence.schema.json")
    chronology = fetch(TIS_REPO, TIS_COMMIT, "tools/decision_resolution_chronology.py")
    inputs = ["validation/tsms/tis/decision-resolution-evidence.schema.json",
              "scripts/decision_resolution_chronology.py",
              "scripts/validate_decision_resolution_consumer.py",
              "validation/tsms/decision-resolution-consumer.json"]
    formats = FormatChecker()
    if not {"uri", "date-time"} <= formats.checkers.keys():
        raise RuntimeError("missing required URI/date-time checkers")
    parsed = json.loads(schema)
    if parsed["x-tsmm-semantic-binding"]["authorityTransfer"] is not False:
        raise ValueError("unexpected authority transfer")
    validator = Draft7Validator(parsed, format_checker=formats)
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        for path in inputs:
            file = root / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(fetch(TGA_REPO, TGA_COMMIT, path), encoding="utf-8")
        if (root / inputs[0]).read_bytes() != schema.encode() or (root / inputs[1]).read_bytes() != chronology.encode():
            raise ValueError("consumer inputs differ from authoritative TIS pins")
        sys.path.insert(0, str(root / "scripts"))
        try:
            consumer = importlib.import_module("validate_decision_resolution_consumer")
            fixtures = json.loads((root / inputs[3]).read_text())
            consumer.falsify(fixtures["resolved"], fixtures["unresolved"])
            results = qualify(validator, consumer.chronology_valid, consumer.consume, fixtures)
            mutant = qualify(validator, consumer.chronology_valid, lambda _: "resolved", fixtures)
        finally:
            sys.path.pop(0)
            for module in ("validate_decision_resolution_consumer", "decision_resolution_chronology"):
                sys.modules.pop(module, None)
    mutant_rejected = all(row["status"] == "fail" for row in mutant if row["expected"] != "resolved")
    return dict(profile="decision-resolution-successor-proposal",
                status="pass" if mutant_rejected and all(r["status"] == "pass" for r in results) else "fail",
                pins={"tsmm": TSMM_COMMIT, "tis": TIS_COMMIT, "tga": TGA_COMMIT},
                cases=results, alwaysResolvedMutantRejected=mutant_rejected,
                nonClaims=["Proposed source revisions, not released or independently certified.",
                           "Chronology and schema validity do not authenticate history or authorize effects."],
                executedAt=datetime.datetime.now(datetime.timezone.utc).isoformat())


def main():
    try:
        result = evaluate()
    except Exception as exc:
        result = {"profile":"decision-resolution-successor-proposal", "status":"indeterminate",
                  "reason": f"{type(exc).__name__}: {exc}"}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Decision-resolution successor: {result['status'].upper()} — {len(result.get('cases', []))} cases")
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
