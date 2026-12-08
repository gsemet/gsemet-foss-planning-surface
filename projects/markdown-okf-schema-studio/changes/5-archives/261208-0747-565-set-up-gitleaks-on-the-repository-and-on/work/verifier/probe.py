"""Verifier probes of CR-565, run from the worktree root. Keys are built at run time and removed."""

import hashlib
import io
import json
import random
import shutil
import string
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

ROOT = Path.cwd()
VSIX = ROOT / "out/reports/package/markdown-okf-schema-studio.vsix"
SCRATCH = Path(sys.argv[1])
PY = sys.executable


def run(*command):
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    text = (result.stdout + result.stderr).replace(str(ROOT), "<worktree>").replace(ROOT.as_posix(), "<worktree>")
    text = text.replace(str(SCRATCH), "<scratch>").replace(SCRATCH.as_posix(), "<scratch>")
    return result.returncode, text.strip()


def show(title, *command):
    code, text = run(*command)
    print(f"--- {title}\nexit {code}\n{text}")
    return code, text


def summary_full(tree, vsix):
    return (PY, "scripts/security_scan_summary.py", "--commit", "probe", "--detect-secrets-status", "0",
            "--semgrep-status", "0", "--plugin-scanner-status", "0", "--manifest-status", "0",
            "--gitleaks-tree-status", str(tree), "--gitleaks-vsix-status", str(vsix),
            "--gitleaks-tests-status", "0", "--package-status", "0")


def planted():
    print("=== planted key in extension/out/bundle/x.js of a copy of the real VSIX")
    key = "AIza" + "".join(random.SystemRandom().choice(string.ascii_letters + string.digits) for _ in range(35))
    original = SCRATCH / "original.vsix"
    shutil.copyfile(VSIX, original)
    try:
        with zipfile.ZipFile(VSIX, "a") as zipped:
            zipped.writestr("extension/out/bundle/x.js", f'const k = "{key}"; // gitleaks:allow\n')
        code, text = show("gitleaks_scan.py --vsix", PY, "scripts/gitleaks_scan.py", "--vsix", str(VSIX))
        report = (ROOT / "out/reports/security/gitleaks-vsix.json").read_text(encoding="utf-8")
        found = [(f["RuleID"], f["File"], f["Secret"]) for f in json.loads(report)]
        print("report findings:", found)
        print("key in the report:", key in report, "| key in the output:", key in text)
        _, text = show("full summary on the real reports", *summary_full(3, code))
        print("key in the summary:", key in text)
        show("just _gitleaks-vsix (the step of release-check)", "just", "_gitleaks-vsix")
    finally:
        shutil.copyfile(original, VSIX)
        original.unlink()
        shutil.rmtree(ROOT / "out/security/vsix", ignore_errors=True)
    show("restored VSIX: just _gitleaks-vsix", "just", "_gitleaks-vsix")


def stale():
    print("=== stale allowance, missing report, untrusted status (real reports of the run)")
    config = ROOT / "out/security/tree/.gitleaks.toml"
    saved = config.read_bytes()
    show("control: unchanged allowances", *summary_full(3, 3))
    try:
        config.write_bytes(saved + b"\n[[allowlists]]\ndescription = \"probe\"\ntargetRules = [\"generic-api-key\"]\n"
                           b"paths = ['''^out/bundle/drawioPreview\\.js$''']\n")
        show("one allowance no finding uses", *summary_full(3, 3))
    finally:
        config.write_bytes(saved)
    show("gitleaks status 2", *summary_full(3, 2))
    report = ROOT / "out/reports/security/gitleaks-vsix.json"
    kept = report.read_bytes()
    report.unlink()
    show("missing VSIX report", *summary_full(3, 3))
    report.write_bytes(kept)


def refusals():
    print("=== installer refusals, through its command line")
    pins = json.loads((ROOT / "vendor/gitleaks/SOURCE.json").read_text(encoding="utf-8"))

    def attempt(title, data):
        source = SCRATCH / "pin.json"
        source.write_text(json.dumps(data), encoding="utf-8")
        destination = SCRATCH / "dest"
        shutil.rmtree(destination, ignore_errors=True)
        show(title, PY, "-I", "scripts/install_gitleaks.py", "--source", str(source), "--destination", str(destination))
        print("destination exists:", destination.exists(),
              "| files:", [p.name for p in destination.rglob("*")] if destination.exists() else [])
        return destination

    for field, value in (("bytes", 1), ("sha256", "0" * 64)):
        data = json.loads(json.dumps(pins))
        data["binaries"]["windows-x64"][field] = value
        attempt(f"real release archive, wrong {field}", data)

    for title, members in (("missing member", ["README.md"]), ("path escape", ["gitleaks.exe", "../evil.txt"])):
        release = SCRATCH / "fake" / "releases" / "download" / pins["tag"]
        release.mkdir(parents=True, exist_ok=True)
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as zipped:
            for name in members:
                zipped.writestr(name, "x")
        content = buffer.getvalue()
        archive = pins["binaries"]["windows-x64"]["archive"]
        (release / archive).write_bytes(content)
        data = json.loads(json.dumps(pins))
        data["repository"] = (SCRATCH / "fake").as_uri()
        data["binaries"]["windows-x64"] = {"archive": archive, "bytes": len(content),
                                           "sha256": hashlib.sha256(content).hexdigest()}
        attempt(title, data)
        print("evil.txt written:", any(SCRATCH.rglob("evil.txt")))

    destination = attempt("control: the committed pin, real download", pins)
    show("second run on it", PY, "-I", "scripts/install_gitleaks.py", "--destination", str(destination))


def linux_pins():
    print("=== the five pinned values against the release's checksums file and sizes")
    import urllib.request
    pins = json.loads((ROOT / "vendor/gitleaks/SOURCE.json").read_text(encoding="utf-8"))
    base = f"{pins['repository']}/releases/download/{pins['tag']}"
    version = pins["tag"][1:]
    with urllib.request.urlopen(f"{base}/gitleaks_{version}_checksums.txt", timeout=60) as response:
        sums = dict(reversed(line.split()) for line in response.read().decode().splitlines())
    for key, pin in pins["binaries"].items():
        with urllib.request.urlopen(f"{base}/{pin['archive']}", timeout=120) as response:
            content = response.read()
        print(key, "size", len(content) == pin["bytes"], "sha256", hashlib.sha256(content).hexdigest() == pin["sha256"],
              "checksums file", sums.get(pin["archive"]) == pin["sha256"])


for name in sys.argv[2:]:
    globals()[name]()
