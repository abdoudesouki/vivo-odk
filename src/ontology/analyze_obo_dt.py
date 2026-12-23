from pathlib import Path
from collections import defaultdict
import re

terms = Path("imports/unmapped_terms.txt").read_text(
    encoding="utf-8"
).splitlines()

groups = defaultdict(list)

for iri in terms:
    if "purl.obolibrary.org/obo/" not in iri:
        continue

    identifier = iri.rsplit("/", 1)[-1]
    match = re.match(r"^([A-Za-z][A-Za-z0-9]*)_", identifier)

    prefix = match.group(1) if match else "OTHER"
    groups[prefix].append(identifier)

for prefix, identifiers in sorted(groups.items()):
    print(f"\n### {prefix} ({len(identifiers)})")
    for identifier in sorted(identifiers):
        print(identifier)