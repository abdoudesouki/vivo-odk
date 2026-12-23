from rdflib import Graph, URIRef
from pathlib import Path
from collections import defaultdict

g = Graph()
g.parse("vivo-edit.owl")

prefixes = ["ARG", "ERO", "BFO", "IAO", "OBI", "UO"]

declared = defaultdict(list)

for s, p, o in g:
    if p == URIRef("http://www.w3.org/1999/02/22-rdf-syntax-ns#type"):
        if str(s).startswith("http://purl.obolibrary.org/obo/"):
            identifier = str(s).rsplit("/", 1)[-1]

            for prefix in prefixes:
                if identifier.startswith(prefix + "_"):
                    declared[prefix].append(identifier)

for prefix in prefixes:
    values = sorted(set(declared[prefix]))
    print(f"\n{prefix}: {len(values)} declared entities")
    for value in values:
        print(" ", value)