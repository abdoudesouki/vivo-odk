from rdflib import Graph, URIRef
from pathlib import Path
from collections import defaultdict

g = Graph()
g.parse("vivo-edit.owl")

prefixes = ["ARG", "ERO", "BFO", "IAO", "OBI", "UO"]

base = "http://purl.obolibrary.org/obo/"

for prefix in prefixes:
    print(f"\n{'=' * 70}")
    print(f"{prefix}")
    print("=" * 70)

    entities = set()

    for s, p, o in g:
        for term in (s, o):
            if isinstance(term, URIRef):
                iri = str(term)

                if iri.startswith(base + prefix + "_"):
                    entities.add(term)

    for entity in sorted(entities, key=str):
        axioms = list(g.triples((entity, None, None)))

        if not axioms:
            continue

        print(f"\n{entity}")

        for s, p, o in axioms:
            print(f"  {p} -> {o}")