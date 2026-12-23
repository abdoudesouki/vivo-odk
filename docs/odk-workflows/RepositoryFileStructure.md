# Repository structure

The main kinds of files in the repository:

1. Release files
2. Imports
3. [Components](#components)

## Release files
Release file are the file that are considered part of the official ontology release and to be used by the community. A detailed description of the release artefacts can be found [here](https://github.com/INCATools/ontology-development-kit/blob/master/docs/ReleaseArtefacts.md).

## Imports
Imports are subsets of external ontologies that contain terms and axioms you would like to re-use in your ontology. These are considered "external", like dependencies in software development, and are not included in your "base" product, which is the [release artefact](https://github.com/INCATools/ontology-development-kit/blob/master/docs/ReleaseArtefacts.md) which contains only those axioms that you personally maintain.

These are the current imports in VIVO

| Import | URL | Type |
| ------ | --- | ---- |
| ro | http://purl.obolibrary.org/obo/ro.owl | slme |
| skos | http://www.w3.org/2009/08/skos-reference/skos.rdf | slme |
| bibo | http://purl.org/ontology/bibo/bibo.owl | slme |
| doap | https://raw.githubusercontent.com/edumbill/doap/master/schema/doap.rdf | slme |
| vann | https://vocab.org/vann/vann-vocab-20100607.rdf | slme |
| foaf | https://xmlns.com/foaf/spec/20140114.rdf | slme |
| vitro | https://raw.githubusercontent.com/vivo-project/Vitro/main/api/src/main/resources/rdf/ontology/vitro.owl | slme |
| statistics | http://purl.org/net/OCRe/statistics.owl | slme |
| study_protocol | http://purl.org/net/OCRe/study_protocol.owl | slme |
## Components
Components, in contrast to imports, are considered full members of the ontology. This means that any axiom in a component is also included in the ontology base - which means it is considered _native_ to the ontology. While this sounds complicated, consider this: conceptually, no component should be part of more than one ontology. If that seems to be the case, we are most likely talking about an import. Components are often not needed for ontologies, but there are some use cases:

1. There is an automated process that generates and re-generates a part of the ontology
2. A part of the ontology is managed in ROBOT templates
3. The expressivity of the component is higher than the format of the edit file. For example, people still choose to manage their ontology in OBO format (they should not) missing out on a lot of owl features. They may choose to manage logic that is beyond OBO in a specific OWL component.

