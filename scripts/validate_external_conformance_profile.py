#!/usr/bin/env python3
"""Validate the repository-owned external conformance profile.

The validator is intentionally dependency-free so candidate validation remains
reproducible in constrained environments.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "model" / "external-conformance-profile.json"

REQUIRED_TOP = {
    "profile_id",
    "profile_version",
    "tsmm_version",
    "status",
    "authority",
    "requirements",
    "dispositions",
    "invariants",
}
REQUIRED_DISPOSITIONS = {"PASS", "PARTIAL", "FAIL", "INDETERMINATE"}
REQUIRED_REQUIREMENTS = {
    "TSMM-CONF-AUTHORITY",
    "TSMM-CONF-DELEGATION",
    "TSMM-CONF-SCOPE",
    "TSMM-CONF-CURRENT-STATE",
    "TSMM-CONF-EVIDENCE",
}


def fail(message: str) -> None:
    raise SystemExit(f"external conformance profile invalid: {message}")


# Canonical JSON digest of the published 1.0.0 core profile (TSMM 0.24.0).
# A core change requires a governed profile version, not refreshing this digest.
CORE_DIGEST = "6ded3f71202d89cde5dcfe1ac76b06d6ca8af96e3e39bc155edf6d94c1a00eba"


def validate(data: object) -> None:
    if not isinstance(data, dict):
        fail("profile must be an object")
    missing = REQUIRED_TOP - data.keys()
    if missing:
        fail(f"missing top-level keys: {sorted(missing)}")

    if data.keys() != REQUIRED_TOP:
        fail("unexpected top-level keys")

    authority = data["authority"]
    if not isinstance(authority, dict) or authority.get("owner") != "TSMM":
        fail("authority.owner must be TSMM")
    if authority.get("scope") != "semantic-conformance-profile":
        fail("authority.scope must remain semantic-conformance-profile")

    requirements = data["requirements"]
    if not isinstance(requirements, list) or not requirements:
        fail("requirements must be a non-empty list")

    ids = []
    semantics = []
    for requirement in requirements:
        if not isinstance(requirement, dict):
            fail("each requirement must be an object")
        for key in ("id", "semantic", "required", "claim"):
            if key not in requirement:
                fail(f"requirement missing {key}")
        if set(requirement) != {"id", "semantic", "required", "claim"}:
            fail("unexpected requirement keys")
        if not isinstance(requirement["id"], str) or not re.fullmatch(r"TSMM-CONF-[A-Z0-9-]+", requirement["id"]):
            fail("invalid requirement identifier")
        for key in ("semantic", "claim"):
            if not isinstance(requirement[key], str) or not requirement[key].strip():
                fail(f"{requirement['id']} {key} must be non-empty text")
        if requirement["id"] not in REQUIRED_REQUIREMENTS and requirement["required"] is not False:
            fail("extensions under this profile version must be optional")
        semantics.append(requirement["semantic"])
        if not isinstance(requirement["required"], bool):
            fail(f"{requirement['id']} required must be boolean")
        ids.append(requirement["id"])

    if len(ids) != len(set(ids)):
        fail("requirement ids must be unique")

    missing_requirements = REQUIRED_REQUIREMENTS - set(ids)
    if missing_requirements:
        fail(f"missing core requirements: {sorted(missing_requirements)}")

    if len(semantics) != len(set(semantics)):
        fail("semantic identifiers must be unique")

    core = dict(data, requirements=[r for r in requirements if r["id"] in REQUIRED_REQUIREMENTS])
    # Requirement order has no semantic effect, but restore the published order
    # to compare the exact protected contract.
    order = ["TSMM-CONF-AUTHORITY", "TSMM-CONF-DELEGATION", "TSMM-CONF-SCOPE",
             "TSMM-CONF-CURRENT-STATE", "TSMM-CONF-EVIDENCE"]
    core["requirements"].sort(key=lambda r: order.index(r["id"]))
    payload = json.dumps(core, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    if hashlib.sha256(payload.encode("utf-8")).hexdigest() != CORE_DIGEST:
        fail("published core profile 1.0.0 changed; governed version required")

    dispositions = set(data["dispositions"])
    if dispositions != REQUIRED_DISPOSITIONS:
        fail(f"dispositions must be exactly {sorted(REQUIRED_DISPOSITIONS)}")

    invariants = data["invariants"]
    if not isinstance(invariants, list) or len(invariants) < 4:
        fail("at least four fail-safe invariants are required")
    if not all(isinstance(item, str) and "MUST NOT become PASS" in item for item in invariants):
        fail("each invariant must explicitly prevent unsafe PASS promotion")

    print(f"external conformance profile valid: {data['profile_id']} ({len(ids)} requirements)")


def reject_duplicate_keys(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            fail(f"duplicate JSON key: {key}")
        data[key] = value
    return data


def main() -> None:
    try:
        data = json.loads(PROFILE.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
    except (OSError, json.JSONDecodeError) as exc:
        fail(str(exc))
    validate(data)


if __name__ == "__main__":
    main()
