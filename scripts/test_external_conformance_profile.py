#!/usr/bin/env python3
"""Exercise the same CLI that the repository candidate gate invokes."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
profile = json.loads((ROOT / "model/external-conformance-profile.json").read_text())

def set_requirement(data, **fields):
    data["requirements"][0].update(fields)

def extension(data, **fields):
    data["requirements"].append(dict(id="TSMM-CONF-LOCAL-EXT", semantic="local-extension",
                                     required=False, claim="Optional local assessment.", **fields))

def check(name, mutate, accepted=False):
    data = copy.deepcopy(profile)
    mutate(data)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "model").mkdir()
        (root / "scripts").mkdir()
        shutil.copyfile(ROOT / "scripts/validate_external_conformance_profile.py",
                        root / "scripts/validate_external_conformance_profile.py")
        (root / "model/external-conformance-profile.json").write_text(json.dumps(data))
        run = subprocess.run([sys.executable, str(root / "scripts/validate_external_conformance_profile.py")],
                             capture_output=True, text=True)
        if (run.returncode == 0) != accepted:
            raise AssertionError(f"{name}: {run.returncode}: {run.stdout}{run.stderr}")
        if not accepted and "external conformance profile invalid:" not in run.stderr:
            raise AssertionError(f"{name}: not a controlled rejection: {run.stderr}")


if __name__ == "__main__":
    check("baseline", lambda d: None, True)
    check("optional extension", extension, True)
    check("optionalized core", lambda d: set_requirement(d, required=False))
    check("altered claim", lambda d: set_requirement(d, claim="Identity alone suffices."))
    check("altered semantic", lambda d: set_requirement(d, semantic="identity"))
    check("unsupported TSMM", lambda d: d.update(tsmm_version="999.0.0"))
    check("unsupported profile", lambda d: d.update(profile_version="999.0.0"))
    check("duplicate core", lambda d: d["requirements"].append(d["requirements"][0]))
    check("missing core", lambda d: d["requirements"].pop(0))
    check("rewritten invariants", lambda d: d.update(invariants=["unrelated MUST NOT become PASS"] * 4))
    check("mandatory extension", lambda d: (extension(d), d["requirements"][-1].update(required=True)))
    check("duplicate semantic", lambda d: (extension(d), d["requirements"][-1].update(semantic="authority")))
    print("external conformance profile: 12 CLI regression cases passed")
