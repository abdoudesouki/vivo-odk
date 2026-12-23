from collections import Counter
from pathlib import Path
import re

terms = Path("imports/unmapped_terms.txt").read_text(
    encoding="utf-8"
).splitlines()

prefixes = Counter()

for iri in terms:
    if "purl.obolibrary.org/obo/" in iri:
        identifier = iri.split("/")[-1]

        match = re.match(r"^([A-Za-z][A-Za-z0-9]*)_", identifier)

        if match:
            prefixes[match.group(1)] += 1
        else:
            prefixes["OTHER"] += 1

print("OBO ontology prefixes:\n")

for prefix, count in prefixes.most_common():
    print(f"{prefix:15} {count:5}")