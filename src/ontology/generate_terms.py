from rdflib import Graph, URIRef
from pathlib import Path
from collections import defaultdict

# Source ontology
SOURCE = Path("vivo-edit.owl")

# ODK imports directory
IMPORTS_DIR = Path("imports")
IMPORTS_DIR.mkdir(exist_ok=True)

# Map external namespaces to ODK import IDs.
# Adjust these mappings to match your vivo-odk.yaml.
NAMESPACE_MAP = {
    "http://xmlns.com/foaf/0.1/": "foaf",
    "http://purl.org/ontology/bibo/": "bibo",
    "http://usefulinc.com/ns/doap#": "doap",
    "http://purl.org/vocab/vann/": "vann",
    "http://www.w3.org/2004/02/skos/core#": "skos",
    "http://purl.obolibrary.org/obo/RO_": "ro",
    "http://vitro.mannlib.cornell.edu/ns/vitro/public#": "vitro",
}

# Namespaces to exclude
EXCLUDED = [
    "http://vivoweb.org/ontology/core#",
    "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "http://www.w3.org/2000/01/rdf-schema#",
    "http://www.w3.org/2002/07/owl#",
    "http://www.w3.org/2001/XMLSchema#",
]

# Load ontology
graph = Graph()
graph.parse(SOURCE)

print(f"Loaded {len(graph)} triples from {SOURCE}")

# Collect external IRIs
external_iris = set()

for subject, predicate, obj in graph:
    for term in (subject, predicate, obj):
        if not isinstance(term, URIRef):
            continue

        iri = str(term)

        if any(iri.startswith(ns) for ns in EXCLUDED):
            continue

        external_iris.add(iri)

# Group terms by import
grouped = defaultdict(set)
unmapped = set()

for iri in external_iris:
    matched = False

    for namespace, import_id in NAMESPACE_MAP.items():
        if iri.startswith(namespace):
            grouped[import_id].add(iri)
            matched = True
            break

    if not matched:
        unmapped.add(iri)

# Write ODK term files
for import_id, terms in grouped.items():
    output = IMPORTS_DIR / f"{import_id}_terms.txt"

    with output.open("w", encoding="utf-8") as file:
        for term in sorted(terms):
            file.write(term + "\n")

    print(f"{output}: {len(terms)} terms")

# Write unmapped terms for manual inspection
unmapped_file = IMPORTS_DIR / "unmapped_terms.txt"

with unmapped_file.open("w", encoding="utf-8") as file:
    for term in sorted(unmapped):
        file.write(term + "\n")

print(f"\nUnmapped terms: {len(unmapped)}")
print(f"See: {unmapped_file}")
print("\nFinished.")