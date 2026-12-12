"""Check that readers can reach each section’s pages without opening the sidebar."""
from collections import Counter
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []


def links(index):
    targets = re.findall(r"(?<!!)\[[^\]\n]+\]\(([^):#]+\.md)(?:#[^)]*)?\)", (ROOT / index).read_text())
    return Counter((ROOT / index.parent / target).resolve().relative_to(ROOT) for target in targets)


def check(index, expected, unique=False):
    found = links(index)
    for page in sorted(expected - found.keys()):
        errors.append(f"{index}: missing {page}")
    for page, count in found.items():
        if not (ROOT / page).is_file():
            errors.append(f"{index}: broken link to {page}")
        if unique and count > 1:
            errors.append(f"{index}: lists {page} {count} times")


# Each section should be browsable from its landing page, even with the sidebar closed.
guides = set()
for section in ("guides", "dmm", "rex", "zurg"):
    for file in sorted((ROOT / section).rglob("index.md")):
        index = file.relative_to(ROOT)
        children = set()
        for child in list(file.parent.glob("*.md")) + list(file.parent.glob("*/index.md")):
            if child != file and not re.search(r"^visibility: hidden$", child.read_text(), re.M):
                children.add(child.relative_to(ROOT))
        if index != Path("guides/index.md"):
            check(index, children)
        if index.parent.as_posix() in {"guides", "dmm", "rex", "zurg/guides", "zurg/setup", "zurg/migrate"}:
            guides.update(children)

check(Path("index.md"), {Path(section, "index.md") for section in ("guides", "dmm", "zurg", "rex")})
check(Path("guides/index.md"), guides, unique=True)
if errors:
    sys.exit("\n".join(errors))
print(f"Section indexes and {len(guides)} guide links checked.")
