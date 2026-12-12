#!/usr/bin/env python3
"""The zurg+rex APK downloads without signing in; only the engine needs sponsor access.

Until 2026-12-10 the APK came from the private sponsor releases, so the Android guide
told readers to sign in to GitHub before downloading. The landing page and the guide's
Step 1 now say no sign-in is needed, but a Troubleshooting row still sent anyone whose
download failed to sign in with a sponsor account (Fizzy #898). This check fails when a
download step or download troubleshooting row asks for GitHub, sign-in or sponsorship
again. Signing in belongs to installing the engine (Step 3), which this leaves alone.

Usage: python3 checks/public_apk.py [guide.md]
"""
import re
import sys
from pathlib import Path

GUIDE = Path(__file__).resolve().parent.parent / "zurg" / "guides" / "android.md"
GATED = re.compile(r"sign[- ]?in|log[- ]?in|github|sponsor|gatekeeper|invite", re.I)
# Saying the download needs no sign-in is the point, not a gate.
NO_SIGN_IN = re.compile(r"\bno sign[- ]?in\b", re.I)


def sections(text):
    """Each `## ` heading with the text under it."""
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    return dict(zip(parts[1::2], parts[2::2]))


def problems(text):
    found = []
    for heading, body in sections(text).items():
        if re.match(r"Step \d+\. (Download|Install it)\b", heading):
            for line in body.splitlines():
                if GATED.search(NO_SIGN_IN.sub("", line)):
                    found.append(f"{heading}: {line.strip()}")
        if heading == "Troubleshooting":
            for line in body.splitlines():
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) == 2 and re.search(r"download", cells[0], re.I) and GATED.search(NO_SIGN_IN.sub("", line)):
                    found.append(f"Troubleshooting: {line.strip()}")
    return found


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else GUIDE
    text = path.read_text(encoding="utf-8")
    if "No sign-in is needed" not in text:
        print(f"{path}: Step 1 no longer says the APK needs no sign-in")
        return 1
    found = problems(text)
    for problem in found:
        print(f"{path}: the public APK is described as gated: {problem}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
