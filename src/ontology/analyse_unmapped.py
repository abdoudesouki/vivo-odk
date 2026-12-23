from collections import Counter
from pathlib import Path
from rdflib import URIRef
from rdflib.namespace import split_uri

terms_file = Path("imports/unmapped_terms.txt")

namespace_counts = Counter()
namespace_examples = {}

for line in terms_file.read_text(encoding="utf-8").splitlines():
    iri = line.strip()

    if not iri:
        continue

    try:
        namespace, local_name = split_uri(URIRef(iri))
    except ValueError:
        namespace = iri

    namespace_counts[namespace] += 1
    namespace_examples.setdefault(namespace, [])
    
    if len(namespace_examples[namespace]) < 3:
        namespace_examples[namespace].append(iri)

print(f"Total namespaces: {len(namespace_counts)}")
print(f"Total unmapped terms: {sum(namespace_counts.values())}\n")

for namespace, count in namespace_counts.most_common():
    print(f"\n{count:4} terms | {namespace}")
    for example in namespace_examples[namespace]:
        print(f"       {example}")