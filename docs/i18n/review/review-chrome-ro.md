# CAO_CRM — Romanian interface strings, review

The Romanian documentation is generated with Widoco and LODE, and neither tool
ships a Romanian language pack: there is no `ro.properties` in Widoco 1.4.25 and
no `ro.xml` in LODE, nor in their current source repositories. Everything the
two tools write themselves — section headings, the labels above each list of
super-classes and domains, the navigation links, the metadata labels, the legend
— therefore came out in English, around Romanian content. The strings below are
the project's proposal to fill that gap. **None of them has been reviewed yet**:
they did not exist at the time of the review of the 130 glossary terms, the
introduction, the abstract, the description and the acknowledgments, which
Roxana Patras (Universitatea „Alexandru Ioan Cuza”, Iaşi) returned on
1 September 2026.

For each string: the **English** as the two tools write it, the **French** as
they themselves render it (an authoritative parallel for the same interface
concept — it is what the French edition of this documentation displays), and the
**Romanian** proposal to correct. Edit the Romanian column directly in this file;
the corrections will be carried back into the project's own files.

Nothing here belongs to the CIDOC-CRM / LRMoo / CRMdig model or to the CAO_CRM
ontology itself. These are interface strings only.

---

## A. Section headings

| English (Widoco / LODE) | Français (their own rendering) | Română — TO REVIEW |
| --- | --- | --- |
| Abstract | Résumé | **Rezumat** |
| Overview | Aperçu | **Prezentare generală** |
| Description | Description | **Descriere** |
| References | Références | **Referințe** |
| Acknowledgments | Remerciements | **Mulțumiri** |
| Legend | Légende | **Legendă** |
| Classes | Classes | **Clase** |
| Object Properties | Propriétés d'objet | **Proprietățile obiectului** |
| Data Properties | Propriétés de donnée | **Proprietățile datelor** |
| Annotation Properties | Annotation de propriétés | **Proprietățile adnotării** |
| Cross-reference for | Réference croisée pour | **Referințe încrucișate pentru** |
| classes, object properties and data properties | classes, propriétés d'objet et propriétés de donnée | **clase, proprietățile obiectului și proprietățile datelor** |

---

## B. Cross-reference labels (above each list of super-classes, domains, ranges...)

| English (Widoco / LODE) | Français (their own rendering) | Română — TO REVIEW |
| --- | --- | --- |
| has super-classes | a pour super-classes | **are ca supraclase** |
| has sub-classes | a pour sous-classes | **are ca subclase** |
| has super-properties | a pour super-propriétés | **are ca supraproprietăți** |
| has sub-properties | a pour sous-propriétés | **are ca subproprietăți** |
| is in domain of | a pour domaine | **este inclus în domeniul lui** |
| is in range of | a pour cible | **este inclus în codomeniul lui** |
| has domain | a pour domaine | **are ca domeniu** |
| has range | a pour cible | **are ca codomeniu** |
| is inverse of | est inverse de | **este inversul lui** |
| is subclass of | est une sous-classe de | **este o subclasă a** |
| is equivalent to | est équivalent à | **este echivalent cu** |
| is disjoint with | est disjoint de | **este disjunct cu** |
| Is defined by | Est défini par | **Este definit de** |
| has members | a pour membres | **are ca membri** |
| has keys | a pour clés | **are ca chei** |
| has facts | a pour faits | **are ca fapte** |
| has equivalent properties | a pour propriétés équivalentes | **are ca proprietăți echivalente** |
| has sub-property chains | a pour chaînes de sous-propriétés | **are ca lanțuri de subproprietăți** |

---

## C. Navigation links ("back to ToC or Class ToC")

| English (Widoco / LODE) | Français (their own rendering) | Română — TO REVIEW |
| --- | --- | --- |
| back to | Retour à | **înapoi la** |
| ToC | Table des matières | **Cuprins** |
| or | ou | **sau** |
| Class ToC | Retour vers les classes | **Clasele Cuprinsului** |
| Object Property ToC | Retour vers les propriétés d'objet | **Proprietățile obiectelor Cuprinsului** |
| Data Property ToC | Retour vers les propriétés de données | **Proprietățile datelor Cuprinsului** |
| Annotation Property ToC | Retour vers les annotations de propriétés | **Proprietățile adnotării Cuprinsului** |

---

## D. Metadata labels, at the top of the page

| English (Widoco / LODE) | Français (their own rendering) | Română — TO REVIEW |
| --- | --- | --- |
| Release: | Release: | **Data publicării:** |
| Modified on: | Date modifiée: | **Modificat la:** |
| This version: | Cette version: | **Această versiune:** |
| Latest version: | Dernière version: | **Ultima versiune:** |
| Revision: | Révision: | **Revizie:** |
| Issued on: | Émis le: | **Emis la:** |
| Authors: | Auteurs: | **Autori:** |
| Contributors: | Contributeurs: | **Contribuitori:** |
| Source: | Source: | **Sursă:** |
| Download serialization: | Télécharger sérialisation: | **Descărcați serializarea:** |
| License: | Licence: | **Licență:** |
| Cite as: | Citer en tant que: | **Citați ca:** |

---

## E. Tooltips of the c / op / dp / ap markers, and the legend

| English (Widoco / LODE) | Français (their own rendering) | Română — TO REVIEW |
| --- | --- | --- |
| class | classe | **clasă** |
| object property | Propriété d'objet | **proprietatea obiectului** |
| data property | Propriété de donnée | **proprietatea datelor** |
| annotation property | Annotation de propriété | **proprietatea adnotării** |
| Classes | Classes | **Clase** |
| Object Properties | Propriétés d'objet | **Proprietățile obiectului** |
| Data Properties | Propriétés de donnée | **Proprietățile datelor** |
| Annotation Properties | Annotation de propriétés | **Proprietățile adnotării** |

---

## F. Table of contents heading (built by the page's own script)

| English (Widoco / LODE) | Français (their own rendering) | Română — TO REVIEW |
| --- | --- | --- |
| <h2>Table of contents</h2> | <h2>Sommaire</h2> | **<h2>Cuprins</h2>** |

---

## G. Provenance page (provenance-ro.html)

| English (Widoco / LODE) | Français (their own rendering) | Română — TO REVIEW |
| --- | --- | --- |
| Provenance for | Provenance pour | **Proveniența pentru** |
| Documentation | Documentation | **Documentație** |
| Ontology created by: | Ontologie créée par: | **Ontologie creată de:** |
| Ontology contributed to by: | Contributeurs: | **Contribuitori la ontologie:** |
| is a specialization of the generic URI | est une spécialisation de l'URI générique | **este o specializare a URI-ului generic** |
| The documentation was generated at | Cette documentation a été générée le | **Documentația a fost generată la** |
| back to | Retour | **înapoi la** |
| documentation | documentation | **documentație** |
| TTL format | format TTL | **format TTL** |

---

## I. Whole sentences written by Widoco itself

Longer than a table cell, so quoted in full. Wording may be reordered freely as long as the meaning holds.

**`provHead`**

**English (source)**
> Provenance of this page

**Français (their own rendering)**
> Provenance de cette page

**Română — PLEASE REVIEW / CORRECT BELOW**
> Proveniența acestei pagini

---

**`crossRefPlaceHolder`**

**English (source)**
> This section provides details for each class and property defined by

**Français (their own rendering)**
> Cette section donne les détails de chaque classe et propriété définie par

**Română — PLEASE REVIEW / CORRECT BELOW**
> Această secțiune prezintă detalii pentru fiecare clasă și proprietate definită de

---

**`ackText`**

**English (source)**
> The authors would like to thank   for developing  , a Live OWL Documentation Environment, which is used for representing the Cross Referencing Section of this document and   for developing  , the program used to create the template used in this documentation.

**Français (their own rendering)**
> Les auteurs voudraient remercier   pour le développement de  , un Live OWL Documentation Environment, utilisé pour représenter la section de référencement croisé de ce document et   pour le développement de  , le programme utilisé pour créer le modèle de cette documentation.

**Română — PLEASE REVIEW / CORRECT BELOW**
> Autorii doresc să îi mulțumească lui   pentru dezvoltarea  , un Live OWL Documentation Environment, utilizat pentru a reprezenta secțiunea de referințe încrucișate a acestui document, și lui   pentru dezvoltarea  , programul folosit pentru a crea șablonul acestei documentații.

---

**`result`**

**English (source)**
> The ontology documentation was the result of using the   (which itself uses   for generating the crossreference section).

**Français (their own rendering)**
> La documentation de l'ontologie résulte de l'utilisation de   (qui utilise   pour générer les sections de référencement croisé).

**Română — PLEASE REVIEW / CORRECT BELOW**
> Documentația ontologiei a fost generată cu   (care folosește la rândul său   pentru generarea secțiunii de referințe încrucișate).

---

## H. Front-matter prose

These three are ours, not Widoco's, but they were left out of the earlier review
for the same reason and come back with this one. The first is the one-sentence
subtitle printed under the title on the PDF cover page and shown beside the
Romanian entry on the site's home page; the second is the tooltip shown on the
small dagger (†) that marks every label and definition translated by the project
rather than taken from an official source.

**`subtitle`**

**English (source)**
> A semantic framework developed by the “Metadata” working group of the Consortium-HN ARIANE to structure the organization, description, and interoperability of metadata describing textual corpora

**Français (their own rendering)**
> Un cadre sémantique développé par le groupe de travail « Métadonnées » du Consortium-HN ARIANE pour structurer l'organisation, la description et l'interopérabilité des métadonnées décrivant les corpus textuels

**Română — PLEASE REVIEW / CORRECT BELOW**
> Un cadru semantic dezvoltat de grupul de lucru „Metadate” al Consorțiului-HN ARIANE pentru a structura organizarea, descrierea și interoperabilitatea metadatelor care descriu corpusurile textuale

---

**`overlay_marker_tooltip`**

**English (source)**
> Translation by the CAO_CRM team, reviewed by a native speaker; no official Romanian label or definition exists in the CIDOC-CRM/LRMoo/CRMdig sources.

**Français (their own rendering)**
> Traduction de travail de l'équipe CAO_CRM, absente des sources officielles CIDOC-CRM/LRMoo/CRMdig.

**Română — PLEASE REVIEW / CORRECT BELOW**
> Traducere realizată de echipa CAO_CRM, revizuită de un vorbitor nativ; nu există etichetă sau definiție oficială în limba română în sursele CIDOC-CRM/LRMoo/CRMdig.

---
