"""Check the December 12 feed comparison against the recorded public-film counts."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1]
comparison = (root / "dmm/torznab-comparison.md").read_text()
guide = (root / "dmm/sonarr-radarr-indexer.md").read_text()
description = next(line for line in guide.splitlines() if line.startswith("description:"))
# Counts only. Never put feed responses, user keys or download links in the fixture.
with (root / "checks/fixtures/torznab-2026-12-12.csv").open() as source:
    rows = {(row["Title"], row["Feed"]): row for row in csv.DictReader(source)}
assert len(rows) == 24
for title in {name for name, _ in rows}:
    cells = []
    for provider in ("rd", "ad", "dl"):
        full = rows[title, provider]
        filtered = rows[title, provider + "/cached"]
        assert full["100 seeders"] == filtered["Items"] == filtered["100 seeders"]
        cells.append(filtered["Items"] + " / " + full["Items"])
    assert "| " + " | ".join([title, *cells]) + " |" in comparison, title

assert int(rows["Sintel", "rd"]["Items"]) > int(rows["Sintel", "rd/cached"]["Items"])
assert "/cached" in description and "uncached" in description.lower(), (
    "The search description needs to say the full feed includes uncached releases "
    "and identify /cached as the filter."
)
print("Torznab comparison and feed description agree with all 12 search pairs.")
