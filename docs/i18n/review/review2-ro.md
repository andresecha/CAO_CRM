# CAO_CRM — Romanian translation review

For each term below: the **official English source** (with a link to the live published English documentation, in case anything looks wrong or unclear), the **French reference** (official where CIDOC-CRM/LRMoo/CRMdig provide one, a working translation otherwise), and the **Romanian working translation** to review and correct in place. Edit directly in this file; anything you change will be carried back into the project's translation files.

---

## A. Acknowledgments (docs/postprocess_acknowledgments.py)

**English (source)**
> The Metadata Working Group of the Huma-Num ARIANE Consortium would like to express its sincere gratitude to Andrés Echavarría Peláez and Mélanie Bouland for their outstanding contribution to the design, coordination, and development of this ontology.
> The Working Group also gratefully acknowledges the support of the Huma-Num IR* research infrastructure, and extends its special thanks to Fatiha Idmhand, Ioana Galleron, and Sabine Loudcher for their commitment as coordinators of the ARIANE Consortium from 2023 to 2026, as well as for their roles as coordinators and active members of the Working Group.
> The Working Group further wishes to thank all members of the AMIS (Advanced Metadata Intelligent System) project, Ala Eddine Laouir, Ameni Guizani, Roxana Patras, Amelia Sanz, and Simone Rebora, whose careful reading, insightful comments, and stimulating discussions have significantly enriched this work, which lies at the intersection of knowledge modelling, Semantic Web technologies, Digital Humanities, and Comparative Literary Studies.
> The Working Group also wishes to thank the members of the Huma-Num MASAPlus Consortium, and especially Florian Hivert and Olivier Marlet, for their valuable advice, recommendations, and constructive discussions throughout the development of this ontology.

**Français (reference, working translation)**
> Le groupe de travail « Métadonnées » du Consortium Huma-Num ARIANE tient à remercier chaleureusement Andrés Echavarría Peláez et Mélanie Bouland pour leur implication remarquable dans la conception, le suivi et le développement de cette ontologie.
> Il remercie également l'infrastructure IR* Huma-Num pour son soutien, et tout particulièrement Fatiha Idmhand, Ioana Galleron et Sabine Loudcher, pour leur engagement en tant que coordinatrices du Consortium ARIANE de 2023 à 2026, ainsi que pour leur rôle de responsables et de membres actives du groupe de travail.
> Il adresse en outre ses sincères remerciements à l'ensemble des personnes impliquées dans le projet AMIS (Advanced Metadata Intelligent System), Ala Eddine Laouir, Ameni Guizani, Roxana Patras, Amelia Sanz et Simone Rebora, dont le regard attentif, les remarques et les échanges ont contribué à enrichir ce travail, qui se situe à l'intersection de la modélisation des connaissances, des technologies du Web sémantique, des humanités numériques et des études littéraires comparées.
> Le groupe de travail tient également à remercier les membres du consortium Huma-Num MASAPlus, et tout particulièrement Florian Hivert et Olivier Marlet, pour leurs conseils avisés, leurs recommandations et leurs échanges tout au long de l'élaboration de cette ontologie.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
> Grupul de lucru „Metadate” al Consorțiului Huma-Num ARIANE dorește să le mulțumească călduros D-lui Dr. Andrés Echavarría Peláez și D-nei Dr. Mélanie Bouland pentru implicarea lor remarcabilă în conceperea, coordonarea și dezvoltarea acestei ontologii.
> De asemenea, Grupul de lucru „Metadate” mulțumește infrastructurii de cercetare IR* Huma-Num pentru sprijinul acordat și, în mod special, Doamnelor Profesoare Fatiha Idmhand, Ioana Galleron și Sabine Loudcher pentru implicarea lor în calitate de coordonatoare ale Consorțiului ARIANE în perioada 2023-2026, precum și pentru rolul lor de responsabile și membre active.
>  Grupul de lucru „Metadate” adresează, de asemenea, sincere mulțumiri tuturor persoanelor implicate în proiectul AMIS (Advanced Metadata Intelligent System), Dr. Ala Eddine Laouir, Dr. Ameni Guizani, Prof. Univ. Dr. Roxana Patras, Prof. Univ. Dr. Amelia Sanz și Conf. Univ. Dr. Simone Rebora, a căror atenție, observații și schimburi de idei au contribuit la îmbogățirea acestui demers, situat la intersecția dintre modelarea cunoașterii, tehnologiile Web-ului semantic, științele umaniste digitale și studiile de literatură comparată.
> Grupul de lucru dorește de asemenea să mulțumească membrilor consorțiului Huma-Num MASAPlus, în mod special D-lui Dr. Florian Hivert și Dr. Olivier Marlet, pentru sfaturile lor avizate, recomandările și schimburile de cunoaștere mobilizate pe parcursul elaborării acestei ontologii.

---

## B. Introduction (docs/intro-*.html, "Status of this document")

**English (source)**
> This document describes **CAO_CRM** (Corpus Author Ontology CRM), an ontology module developed within the Huma-Num ARIANE Consortium (Analyses, Research, Artificial Intelligence and New Digital Editions) to describe the metadata of textual corpora and, more specifically, literary objects.

**Français (reference)**
> Ce document décrit **CAO_CRM** (Corpus Author Ontology CRM), un module ontologique développé au sein du Consortium Huma-Num ARIANE (Analyses, Recherches, Intelligence Artificielle et Nouvelles Éditions numériques) pour décrire les métadonnées des corpus textuels et, plus particulièrement, des objets littéraires.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
> Acest document descrie **CAO_CRM** (Corpus Author Ontology CRM), un modul ontologic dezvoltat în
cadrul Consorțiului Huma-Num ARIANE (Analyses, Recherches, Intelligence Artificielle et Nouvelles
Éditions numériques) pentru a descrie metadatele corpusurilor textuale și, în mod particular, ale obiectelor
literare.

---

## C. Ontology abstract & description (docs/config-*.properties)

**English (source) — abstract**
> This version (1.0, published July 8, 2026) of CAO_CRM is a complete re-encoding, in RDF/OWL, of the conceptual model originally discussed and diagrammed by Mélanie Bouland within the Consortium Huma-Num ARIANE. The encoding was produced independently by Andrés Echavarría Peláez, for the AMIS project, using a reproducible method: the exact set of classes and properties needed was extracted from the official CIDOC CRM 7.1.3, LRMoo 1.1.1 and CRMdig 5.0 releases with the ROBOT ontology toolkit, in a single combined pass to preserve cross-ontology relationships within the chosen scope. The result was reasoned over with the HermiT OWL reasoner to confirm logical consistency, validated against SHACL constraints, and visually checked in Protégé, then re-verified by a chain of three independent, successive audits.

**Français (reference) — abstract**
> Cette version (1.0, publiée le 8 juillet 2026) de CAO_CRM est un réencodage complet, en RDF/OWL, du modèle conceptuel discuté et schématisé à l'origine par Mélanie Bouland au sein du Consortium Huma-Num ARIANE. L'encodage a été réalisé de façon indépendante par Andrés Echavarría Peláez, pour le projet AMIS, selon une méthode reproductible : l'ensemble exact des classes et propriétés nécessaires a été extrait des versions officielles de CIDOC CRM 7.1.3, LRMoo 1.1.1 et CRMdig 5.0 avec l'outil ROBOT, en une seule passe combinée afin de préserver les relations traversant les trois ontologies dans le périmètre choisi. Le résultat a été soumis au raisonneur OWL HermiT pour en confirmer la cohérence logique, validé contre des contraintes SHACL, et vérifié visuellement dans Protégé, puis revérifié par une chaîne de trois audits indépendants et successifs.

**Romanian — PLEASE REVIEW / CORRECT BELOW — abstract**
> Această versiune (1.0, publicată pe 8 iulie 2026) a CAO_CRM este o recodare completă, în RDF/OWL, a modelului conceptual discutat și schematizat inițial de Dr. Mélanie Bouland în cadrul Consorțiului Huma-Num ARIANE. Codarea a fost realizată independent de Dr. Andrés Echavarría Peláez, pentru proiectul AMIS, urmând o metodă reproductibilă: setul exact de clase și proprietăți necesare a fost extras din versiunile oficiale ale CIDOC CRM 7.1.3, LRMoo 1.1.1 și CRMdig 5.0 cu instrumentul ROBOT, într-o singură trecere combinată în vederea păstrării relațiilor comune celor trei ontologii în perimetrul ales. Rezultatul a fost supus raționatorului OWL HermiT pentru a-i confirma consistența logică, a fost validat prin raportare la restricțiile SHACL, și a fost verificat vizual în Protégé, iar apoi reverificat printr-un lanț de trei audituri independente și succesive.

**English (source) — description**
> This ontological model formalizes and improves the description of metadata around corpora. Named CAO_CRM, it implements -- as a bounded, composed subset of CIDOC CRM and its extensions LRMoo and CRMdig -- the conceptual model discussed and diagrammed by Mélanie Bouland within the Consortium Huma-Num ARIANE. This particular RDF/OWL encoding is a new, independent implementation, distinct from the file originally delivered by Ms. Bouland: it was built with the ROBOT ontology toolkit (module extraction, http://robot.obolibrary.org/), reasoned over with the HermiT OWL reasoner (http://www.hermit-reasoner.com/), checked against SHACL constraints, and visually validated in Protégé (https://protege.stanford.edu/), then re-verified by a chain of three independent, successive audits.

**Français (reference) — description**
> Ce modèle ontologique formalise et améliore la description des métadonnées autour de corpus. Nommé CAO_CRM, il met en œuvre -- comme sous-ensemble borné et composé de CIDOC CRM et de ses extensions LRMoo et CRMdig -- le modèle conceptuel discuté et schématisé par Mélanie Bouland au sein du Consortium Huma-Num ARIANE. Cet encodage RDF/OWL précis est une implémentation nouvelle et indépendante, distincte du fichier initialement livré par Mme Bouland : il a été construit avec l'outil ROBOT (extraction de module, http://robot.obolibrary.org/), soumis au raisonneur OWL HermiT (http://www.hermit-reasoner.com/), vérifié contre des contraintes SHACL, et validé visuellement dans Protégé (https://protege.stanford.edu/), puis revérifié par une chaîne de trois audits indépendants et successifs.

**Romanian — PLEASE REVIEW / CORRECT BELOW — description**
> Acest model ontologic formalizează și îmbunătățește descrierea metadatelor specifice corpusurilor. Numit CAO_CRM, modelul de față implementează -- ca subset delimitat și compus din CIDOC CRM și din extensiile acestuia, LRMoo și CRMdig -- modelul conceptual discutat și schematizat de Dr. Mélanie Bouland în cadrul Consorțiului Huma-Num ARIANE. Această codare RDF/OWL în particular este o implementare nouă și independentă, distinctă de fișierul livrat inițial de Doamna Bouland: a fost construită cu instrumentul ROBOT (extracție de modul, http://robot.obolibrary.org/), a fost supusă raționatorului OWL HermiT (http://www.hermit-reasoner.com/), a fost verificată prin raportare la restricțiile SHACL, și a fost validată vizual în Protégé (https://protege.stanford.edu/), iar apoi reverificată printr-un lanț de trei audituri independente și succesive.

---

## D. Term-by-term glossary (CIDOC-CRM / LRMoo / CRMdig classes and properties)


## 1. `E12_Production` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E12_Production)

**English (official source)**
- Label: Production
- Comment: This class comprises activities that are designed to, and succeed in, creating one or more new items.
It specializes the notion of modification into production. The decision as to whether or not an object is regarded as new is context sensitive. Normally, items are considered “new” if there is no obvious overall similarity between them and the consumed items and material used in their production. In other cases, an item is considered “new” because it becomes relevant to documentation by a modification. For example, the scribbling of a name on a potsherd may make it a voting token. The original potsherd may not be worth documenting, in contrast to the inscribed one.
This entity can be collective: the printing of a thousand books, for example, would normally be considered a single event.
An event should also be documented using an instance of E81 Transformation if it results in the destruction of one or more objects and the simultaneous production of others using parts or material from the originals. In this case, the new items have separate identities and matter is preserved, but identity is not.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Production
- Comment: Cette classe comprend les activités conçues pour créer un ou plusieurs nouveaux éléments, et qui y parviennent effectivement. Elle spécialise la notion de modification en celle de production. La décision de considérer ou non un objet comme nouveau dépend du contexte. Normalement, un élément est considéré comme « nouveau » s'il ne présente aucune similitude globale évidente avec les éléments consommés et les matériaux utilisés pour sa production. Dans d'autres cas, un élément est considéré comme « nouveau » parce qu'une modification le rend pertinent pour la documentation. Par exemple, le griffonnage d'un nom sur un tesson de poterie peut en faire un jeton de vote. Le tesson d'origine peut ne pas mériter d'être documenté, contrairement au tesson inscrit. Cette entité peut être collective : l'impression de mille livres, par exemple, serait normalement considérée comme un événement unique. Un événement doit également être documenté au moyen d'une instance de Transformation s'il entraîne la destruction d'un ou plusieurs objets et la production simultanée d'autres objets utilisant des parties ou des matériaux issus des originaux. Dans ce cas, les nouveaux éléments possèdent des identités distinctes, et la matière est préservée, mais non l'identité.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Proces de producție
- Comment: Această clasă cuprinde activități concepute pentru a crea efectiv unul sau mai multe elemente noi. E12_Proces_de_producție specializează noțiunea de modificare în cea de producție. Decizia dacă un obiect este sau nu considerat nou depinde de context. De regulă, obiectele sunt considerate „noi” dacă nu există nicio similitudine generală evidentă între ele, pe de o parte, și elementele consumate și materialul folosit în producerea acestora, pe de altă parte. În alte cazuri, un obiect este considerat „nou” pentru că o modificare îl face relevant pentru documentare. De exemplu, mâzgălirea unui nume pe un ciob de ceramică îl poate transforma într-un jeton de vot. Ciobul original poate să nu merite documentat, spre deosebire de cel inscripționat. Această entitate poate fi și colectivă: tipărirea a o mie de cărți, de exemplu, ar fi de regulă considerată un singur eveniment. Un eveniment trebuie de asemenea documentat printr-o instanță de E81_Transformare dacă are ca rezultat distrugerea unuia sau mai multor obiecte și, simultan, producerea altora folosind părți sau material din cele originale. În acest caz, noile elemente au identități separate: materia este păstrată, dar identitatea nu.

---

## 2. `E18_Physical_Thing` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E18_Physical_Thing)

**English (official source)**
- Label: Physical Thing
- Comment: This class comprises all persistent physical items with a relatively stable form, human-made or natural.
Depending on the existence of natural boundaries of such things, the CIDOC CRM distinguishes the instances of E19 Physical Object from instances of E26 Physical Feature, such as holes, rivers, pieces of land, etc. Most instances of E19 Physical Object can be moved (if not too heavy), whereas features are integral to the surrounding matter.
An instance of E18 Physical Thing occupies not only a particular geometric space at any instant of its existence, but in the course of its existence it also forms a trajectory through spacetime, which occupies a real, that is phenomenal, volume in spacetime. We include in the occupied space the space filled by the matter of the physical thing and all its inner spaces, such as the interior of a box. For the purpose of more detailed descriptions of the presence of an instance of E18 Physical Thing in space and time it can be associated with its specific instance of E92 Spacetime Volume by the property P196 defines (is defined by).
The CIDOC CRM is generally not concerned with amounts of matter in fluid or gaseous states, as long as they are not confined in an identifiable way for an identifiable minimal time-span.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Chose matérielle
- Comment: Cette classe comprend toutes les choses matérielles persistantes, d'origine humaine ou naturelle, dotées d'une forme relativement stable. Selon l'existence ou non de limites naturelles de ces choses, le CIDOC CRM distingue les instances d'Objet physique de celles de Caractéristique physique, telles que des trous, des rivières, des parcelles de terrain, etc. La plupart des instances d'Objet physique peuvent être déplacées (si elles ne sont pas trop lourdes), tandis que les caractéristiques font partie intégrante de la matière environnante. Une chose matérielle occupe non seulement un espace géométrique particulier à chaque instant de son existence, mais forme également, au cours de son existence, une trajectoire à travers l'espace-temps, qui occupe un volume réel, c'est-à-dire phénoménal, dans l'espace-temps. On inclut dans l'espace occupé l'espace rempli par la matière de la chose matérielle ainsi que tous ses espaces intérieurs, tel l'intérieur d'une boîte. Pour permettre une description plus détaillée de la présence dans l'espace et le temps d'une chose matérielle, celle-ci peut être associée à son instance spécifique de Volume spatio-temporel au moyen de la propriété P196 définit (est défini par). Le CIDOC CRM ne se préoccupe généralement pas des quantités de matière à l'état fluide ou gazeux, tant qu'elles ne sont pas confinées de façon identifiable pendant une durée minimale identifiable.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Obiect material
- Comment: Această clasă cuprinde toate obiectele materiale persistente într-o formă relativ stabilă, create de om sau naturale. În funcție de existența unor limite naturale ale acestor lucruri, CIDOC CRM face distincția între instanțele E19_Obiect_material și E26_Trăsătură_fizică, precum găuri, râuri, parcele de teren etc. Majoritatea instanțelor de E19_Obiect_material sunt deplasabile (dacă nu sunt prea grele), în timp ce „trăsăturile” sunt parte integrantă a materiei înconjurătoare. O instanță de „Obiect material” ocupă nu doar un spațiu geometric particular în fiecare moment al existenței sale, dar formează de asemenea, pe parcursul existenței sale, o traiectorie prin spațiu-timp, care ocupă un volum real, adică fenomenal, în spațiu-timp. Includem în spațiul ocupat spațiul umplut de materia lucrului fizic, precum și toate spațiile sale interioare, de pildă, interiorul unei cutii. Pentru a permite descrieri mai detaliate ale prezenței în spațiu și timp a unei instanțe de „obiect material”, aceasta poate fi asociată cu o instanță de E92_Volum_spațio-temporal și cu proprietatea P196_definește (este definit de...). CIDOC CRM nu se ocupă, în general, de cantități de materie în stare fluidă sau gazoasă, atât timp cât acestea nu sunt limitate într-un mod identificabil pentru un interval de timp minim identificabil.

---

## 3. `E1_CRM_Entity` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E1_CRM_Entity)

**English (official source)**
- Label: CRM Entity
- Comment: This class comprises all things in the universe of discourse of the CIDOC Conceptual Reference Model.
It is an abstract concept providing for three general properties:
Identification by name or appellation, and in particular by a preferred identifier
Classification by type, allowing further refinement of the specific subclass to which an instance belongs
Attachment of free text and other unstructured data for the expression of anything not captured by formal properties
All other classes within the CIDOC CRM are directly or indirectly specialisations of E1 CRM Entity.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Entité CRM
- Comment: Cette classe comprend toutes les choses relevant de l'univers de discours du CIDOC Conceptual Reference Model. C'est un concept abstrait qui fournit trois propriétés générales : l'identification par un nom ou une appellation, et en particulier par un identifiant privilégié ; la classification par type, permettant d'affiner la sous-classe spécifique à laquelle appartient une instance ; l'attachement de texte libre et d'autres données non structurées pour exprimer tout ce que les propriétés formelles ne permettent pas de saisir. Toutes les autres classes du CIDOC CRM sont, directement ou indirectement, des spécialisations d'Entité CRM.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Entitate CRM
- Comment: Această clasă cuprinde toate lucrurile din universul de discurs al CIDOC Conceptual Reference Model. E1_Entitate_CRM este un concept abstract care oferă trei proprietăți generale: identificarea prin nume sau denumire, și în special printr-un identificator preferat; clasificarea prin tip, care permite rafinarea suplimentară a subclasei specifice căreia îi aparține o instanță; atașarea de text liber și de alte date nestructurate pentru exprimarea a orice nu este surprins prin proprietățile formale. Toate celelalte clase din cadrul CIDOC CRM sunt, direct sau indirect, specializări ale E1_Entitate_CRM.

---

## 4. `E21_Person` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E21_Person)

**English (official source)**
- Label: Person
- Comment: This class comprises real persons who live or are assumed to have lived.
Legendary figures that may have existed, such as Ulysses and King Arthur, fall into this class if the documentation refers to them as historical figures. In cases where doubt exists as to whether several persons are in fact identical, multiple instances can be created and linked to indicate their relationship. The CIDOC CRM does not propose a specific form to support reasoning about possible identity.
In a bibliographic context, a name presented following the conventions usually employed for personal names will be assumed to correspond to an actual real person (an instance of E21 Person), unless evidence is available to indicate that this is not the case. The fact that a persona may erroneously be classified as an instance of E21 Person does not imply that the concept comprises personae.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Personne
- Comment: Cette classe comprend les personnes réelles qui vivent ou dont on suppose qu'elles ont vécu. Les figures légendaires ayant pu exister, telles qu'Ulysse ou le roi Arthur, relèvent de cette classe si la documentation les mentionne comme des personnages historiques. Lorsqu'un doute existe quant à savoir si plusieurs personnes sont en réalité identiques, plusieurs instances peuvent être créées et reliées entre elles pour indiquer leur relation. Le CIDOC CRM ne propose pas de forme spécifique pour raisonner sur une identité possible. Dans un contexte bibliographique, un nom présenté selon les conventions habituellement employées pour les noms de personnes sera supposé correspondre à une personne réelle effective (une instance de Personne), sauf si des éléments indiquent le contraire. Le fait qu'un personnage (persona) puisse être classé par erreur comme une instance de Personne n'implique pas que le concept comprenne les personae.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Persoană
- Comment: Această clasă cuprinde persoanele reale care trăiesc sau despre care se presupune că au trăit. Figurile legendare care este posibil să fi existat, precum Ulise sau regele Arthur, se încadrează în E21_Persoană dacă documentația se referă la ele drept personaje istorice. În cazurile în care există îndoieli privind suprapunerea identităților mai multor persoane, pot fi create mai multe instanțe de E21_Persoană și legate între ele pentru a indica relația lor. CIDOC CRM nu propune o formă specifică pentru a raționa asupra identității posibile. Într-un context bibliografic, se va presupune că un nume prezentat conform convențiilor utilizate în mod obișnuit pentru numele de persoane corespunde unei persoane reale efective (o instanță de persoană), cu excepția cazului în care există dovezi care indică altfel. Faptul că un personaj (persona) poate fi clasificat eronat drept o instanță de E21_Persoană nu implică și faptul că această entitate ar include și „personae”.

---

## 5. `E22_Human-Made_Object` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E22_Human-Made_Object)

**English (official source)**
- Label: Human-Made Object
- Comment: This class comprises all persistent physical objects of any size that are purposely created by human activity and have physical boundaries that separate them completely in an objective way from other objects.
The class also includes all aggregates of objects made for functional purposes of whatever kind, independent of physical coherence, such as a set of chessmen.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Objet élaboré par l’humain
- Comment: Cette classe comprend tous les objets physiques persistants, de quelque taille que ce soit, créés intentionnellement par une activité humaine et présentant des limites physiques qui les séparent complètement, de façon objective, des autres objets. Cette classe comprend également tous les regroupements d'objets réalisés à des fins fonctionnelles, quelles qu'elles soient, indépendamment de leur cohérence physique, comme un jeu d'échecs.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Obiect creat de om
- Comment: Această clasă cuprinde toate obiectele materiale persistente, de orice dimensiune, create în mod intenționat prin activitate umană și care au limite fizice ce le separă complet, în mod obiectiv, de alte obiecte. E22_Obiect_creat_de_om include de asemenea toate agregatele de obiecte create în scopuri funcționale de orice fel, independent de coerența lor fizică, de pildă, un set de piese de șah.

---

## 6. `E2_Temporal_Entity` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E2_Temporal_Entity)

**English (official source)**
- Label: Temporal Entity
- Comment: This class comprises all phenomena, such as the instances of E4 Periods and E5 Events, which happen over a limited extent in time. This extent in time must be contiguous, i.e., without gaps. In case the defining kinds of phenomena for an instance of E2 Temporal Entity cease to happen, and occur later again at another time, we regard that the former instance of E2 Temporal Entity has ended and a new instance has come into existence. In more intuitive terms, the same event cannot happen twice.
In some contexts, such phenomena are also called perdurants. This class is disjoint from E77 Persistent Item and is an abstract class that typically has no direct instances. E2 Temporal Entity is specialized into E4 Period, which applies to a particular geographic area (defined with a greater or lesser degree of precision), and E3 Condition State, which applies to instances of E18 Physical Thing.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Entité temporelle
- Comment: Cette classe comprend tous les phénomènes, tels que les périodes et les événements, qui se produisent sur une étendue temporelle limitée. Cette étendue temporelle doit être contiguë, c'est-à-dire sans discontinuité. Si les types de phénomènes définissant une entité temporelle donnée cessent de se produire, puis se reproduisent plus tard à un autre moment, on considère que l'instance antérieure d'entité temporelle a pris fin et qu'une nouvelle instance est apparue. En termes plus intuitifs, un même événement ne peut se produire deux fois. Dans certains contextes, de tels phénomènes sont également appelés « perdurants ». Cette classe est disjointe d'Élément persistant et constitue une classe abstraite qui n'a généralement pas d'instances directes. Entité temporelle se spécialise en Période, qui s'applique à une zone géographique particulière (définie avec un degré de précision plus ou moins grand), et en État matériel, qui s'applique aux choses matérielles.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Entitate temporală
- Comment: Această clasă cuprinde toate fenomenele, precum instanțele de E4_Perioadă și E5_Eveniment, care se produc pe o perioadă limitată. Această secvență de timp trebuie să fie contiguă, adică fără întreruperi. În cazul în care tipurile de fenomene definitorii pentru o instanță de entitate temporală încetează să se producă, iar apoi reapar mai târziu, într-un alt moment, se consideră că instanța anterioară de entitate temporală s-a încheiat și că a apărut o nouă instanță. În termeni mai intuitivi, același eveniment nu se poate petrece de două ori. În unele contexte, astfel de fenomene sunt de asemenea numite „perdurante” (i.e. persistente doar prin anumite elemente temporale). Această clasă este disjunctă de E77_Element_persistent, reprezentând o clasă abstractă care de regulă nu are instanțe directe. E2_Entitate_temporală se specializează în E4_Perioadă, care se aplică unei anumite zone geografice (definită cu un grad mai mare sau mai mic de precizie), și în E3_Stare_materială, care se aplică instanțelor de E18_Lucru_material.

---

## 7. `E30_Right` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E30_Right)

**English (official source)**
- Label: Right
- Comment: This class comprises legal privileges concerning material and immaterial things or their derivatives.
These include reproduction and property rights.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Droit
- Comment: Cette classe comprend les prérogatives juridiques portant sur des choses matérielles ou immatérielles, ou sur leurs dérivés. Elle inclut notamment les droits de reproduction et les droits de propriété.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Drept
- Comment: Această clasă cuprinde privilegii juridice privind lucruri materiale și imateriale sau derivatele lor. E30_Drept include drepturile de reproducere și drepturile de proprietate.

---

## 8. `E33_Linguistic_Object` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E33_Linguistic_Object)

**English (official source)**
- Label: Linguistic Object
- Comment: This class comprises identifiable expressions in natural language or languages.
Instances of E33 Linguistic Object can be expressed in many ways: e.g. as written texts, recorded speech, or sign language. However, the CIDOC CRM treats instances of E33 Linguistic Object independently from the medium or method by which they are expressed. Expressions in formal languages, such as computer code or mathematical formulae, are not treated as instances of E33 Linguistic Object by the CIDOC CRM. These should be modelled as instances of E73 Information Object.
In general, an instance of E33 Linguistic Object may also contain non-linguistic information, often of artistic or aesthetic value. Only in cases in which the content of an instance of E33 Linguistic Object can completely be expressed by a series of binary-encoded symbols, its content may be documented within a respective knowledge base by the property P190 has symbolic content: E62 String. Otherwise, it should be understood as an identifiable digital resource only available independently from the respective knowledge base.
In other cases, such as pages of an illuminated manuscript or recordings containing speech in a language supported by a writing system, the linguistic part of the content of an instance of E33 Linguistic Object may be documented within a respective knowledge base in a note by P3 has note: E62 String. Otherwise, it may be described using the property P165 incorporates (is incorporated in): E73 Information Object as a different object with its own identity.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Objet linguistique
- Comment: Cette classe comprend les expressions identifiables dans une ou plusieurs langues naturelles. Les instances d'Objet linguistique peuvent s'exprimer de nombreuses façons : par exemple sous forme de textes écrits, de discours enregistrés, ou de langue des signes. Le CIDOC CRM traite toutefois les instances d'Objet linguistique indépendamment du support ou de la méthode par lesquels elles s'expriment. Les expressions en langage formel, tel le code informatique ou les formules mathématiques, ne sont pas traitées par le CIDOC CRM comme des instances d'Objet linguistique. Elles doivent être modélisées comme des instances d'Objet d'information. De manière générale, une instance d'Objet linguistique peut également contenir des informations non linguistiques, souvent de valeur artistique ou esthétique. Ce n'est que dans les cas où le contenu d'une instance d'Objet linguistique peut être exprimé intégralement par une série de symboles encodés en binaire que son contenu peut être documenté, au sein d'une base de connaissances donnée, au moyen de la propriété a pour contenu symbolique : Chaîne de caractères. Dans le cas contraire, elle doit être comprise comme une ressource numérique identifiable, disponible uniquement indépendamment de la base de connaissances concernée. Dans d'autres cas, tels que les pages d'un manuscrit enluminé ou des enregistrements contenant un discours dans une langue dotée d'un système d'écriture, la partie linguistique du contenu d'une instance d'Objet linguistique peut être documentée, au sein d'une base de connaissances donnée, dans une note au moyen de la propriété a pour note : Chaîne de caractères. Dans le cas contraire, elle peut être décrite au moyen de la propriété incorpore (est incorporé dans) : Objet d'information, en tant qu'objet distinct doté de sa propre identité.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Obiect lingvistic
- Comment: Această clasă cuprinde expresii identificabile într-o limbă naturală sau în mai multe limbi naturale. Instanțele de E33_Obiect_lingvistic pot fi exprimate în multe moduri: de exemplu, ca texte scrise, vorbire înregistrată sau limbaj al semnelor. Totuși, CIDOC CRM tratează instanțele de E33_Obiect_lingvistic independent de mediul sau de metoda prin care sunt exprimate. Expresiile în limbaje formale, precum codul informatic sau formulele matematice, nu sunt tratate de CIDOC CRM ca instanțe de E33_Obiect_lingvistic. Acestea trebuie modelate ca instanțe de E73_Obiect_informatic. În general, o instanță de E33_Obiect_lingvistic poate conține de asemenea informații non-lingvistice, adesea cu valoare artistică sau estetică. Doar în cazurile în care conținutul unei instanțe de E33_Obiect_lingvistic poate fi exprimat integral printr-o serie de simboluri codificate binar, conținutul său poate fi documentat, în cadrul unei baze de cunoștințe date și cu ajutorul proprietății P190_are_conținut_simbolic, drept E62_Șir_de_caractere. În caz contrar, trebuie înțeles ca o resursă digitală identificabilă, disponibilă doar independent de baza de cunoștințe respectivă. În alte cazuri, precum paginile unui manuscris iluminat sau înregistrări care conțin vorbire într-o limbă care dispune de un sistem de scriere, partea lingvistică a conținutului unei instanțe de E33_Obiect_lingvistic poate fi documentată, în cadrul unei baze de cunoștințe date și prin intermediul proprietății P3_are_notă, drept E62_Șir_de_caractere. În caz contrar, poate fi descrisă cu ajutorul proprietății P165_încorporează (este încorporat în) drept E73_Obiect_informatic, așadar ca un obiect diferit, cu propria sa identitate.

---

## 9. `E35_Title` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E35_Title)

**English (official source)**
- Label: Title
- Comment: This class comprises the textual strings that within a cultural context can be clearly identified as titles due to their form. Being a subclass of E41 Appellation, E35 Title can only be used when such a string is actually used as a title of a work, such as a text, an artwork, or a piece of music.
Titles are proper noun phrases or verbal phrases, and should not be confused with generic object names such as “chair”, “painting”, or “book” (the latter are common nouns that stand for instances of E55 Type). Titles may be assigned by the creator of the work itself, or by a social group.
This class also comprises the translations of titles that are used as surrogates for the original titles in different social contexts.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Titre
- Comment: Cette classe comprend les chaînes textuelles qui, dans un contexte culturel donné, peuvent être clairement identifiées comme des titres en raison de leur forme. En tant que sous-classe d'Appellation, Titre ne peut être utilisée que lorsqu'une telle chaîne est effectivement employée comme titre d'une œuvre, tel un texte, une œuvre d'art ou une pièce musicale. Les titres sont des groupes nominaux propres ou des groupes verbaux, et ne doivent pas être confondus avec des noms d'objets génériques tels que « chaise », « peinture » ou « livre » (ces derniers étant des noms communs correspondant à des instances de Type). Les titres peuvent être attribués par le créateur de l'œuvre lui-même, ou par un groupe social. Cette classe comprend également les traductions de titres utilisées comme substituts des titres originaux dans différents contextes sociaux.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Titlu
- Comment: Această clasă cuprinde șirurile textuale care, într-un context cultural dat, pot fi identificate clar drept titluri datorită formei lor. Fiind o subclasă a lui E41_Denumire, E35_Titlu poate fi folosită doar atunci când un asemenea șir este folosit efectiv ca titlu al unei lucrări, precum un text, o operă de artă sau o piesă muzicală. Titlurile sunt sintagme nominale proprii sau sintagme verbale și nu trebuie confundate cu denumiri generice de obiecte, precum „scaun”, „pictură” sau „carte” (acestea din urmă fiind substantive comune care corespund unor instanțe de E55_Tip). Titlurile pot fi atribuite de însuși creatorul lucrării sau de un grup social. Această clasă cuprinde de asemenea traducerile titlurilor folosite ca substitute ale titlurilor originale în contexte sociale diferite.

---

## 10. `E39_Actor` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E39_Actor)

**English (official source)**
- Label: Actor
- Comment: This class comprises people, either individually or in groups, who have the potential to perform intentional actions of kinds for which they can be held responsible.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Actant
- Comment: Cette classe comprend les personnes, individuellement ou en groupes, qui ont la capacité d'accomplir des actions intentionnelles dont elles peuvent être tenues responsables.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Actant
- Comment: Această clasă, E39_Actant, cuprinde persoane, fie individual, fie în grupuri, care au potențialul de a îndeplini acțiuni intenționate pentru care pot fi făcute responsabile.

---

## 11. `E3_Condition_State` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E3_Condition_State)

**English (official source)**
- Label: Condition State
- Comment: This class comprises the states of objects characterised by a certain condition over a time-span.
An instance of this class describes the prevailing physical condition of any material object or feature during a specific instance of E52 Time-Span. In general, the time-span for which a certain condition can be asserted may be shorter than the real time-span, for which this condition held.
The nature of that condition can be described using P2 has type. For example, the instance of E3 Condition State “condition of the SS Great Britain between 22-nd September 1846 and 27-th August 1847” can be characterized as an instance “wrecked” of E55 Type.

**Français (reference) _(label: official, comment: working translation)_**
- Label: État matériel
- Comment: Cette classe comprend les états d'objets caractérisés par une certaine condition sur un intervalle de temps donné. Une instance de cette classe décrit l'état physique prévalant pour tout objet matériel ou toute caractéristique physique, au cours d'une instance donnée d'Intervalle temporel. En général, l'intervalle de temps pour lequel un certain état peut être affirmé peut être plus court que l'intervalle de temps réel durant lequel cet état a effectivement prévalu. La nature de cet état peut être décrite au moyen de la propriété a pour type. Par exemple, l'instance d'État matériel « état du SS Great Britain entre le 22 septembre 1846 et le 27 août 1847 » peut être caractérisée comme une instance « naufragé » de Type.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Stare materială
- Comment: Această clasă cuprinde stările obiectelor caracterizate printr-o anumită stare pe parcursul unui interval de timp. O instanță a E3_Stare_materială descrie starea materială predominantă a oricărui obiect material sau a oricărei trăsături fizice în cursul unei anumite instanțe de E52_Interval_temporal. În general, intervalul de timp pentru care poate fi afirmată o anumită stare poate fi mai scurt decât intervalul de timp real în care această stare a fost efectiv valabilă. Natura acestei stări poate fi descrisă prin intermediul proprietății P2_are_ca_tip. Un exemplu de instanță E3_Stare materială: „starea SS Great Britain între 22 septembrie 1846 și 27 august 1847” poate fi caracterizată ca o instanță „naufragiat” a E55_Tip.

---

## 12. `E41_Appellation` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E41_Appellation)

**English (official source)**
- Label: Appellation
- Comment: This class comprises all signs, either meaningful or not, or arrangements of signs following a specific syntax, that are used or can be used to refer to and identify a specific instance of some class within a certain context.
Instances of E41 Appellation do not identify things by their meaning, even if they happen to have one, but by convention, tradition, or agreement. Instances of E41 Appellation are cultural constructs; as such, they have a context, a history, and a use in time and space by some group of users. A given instance of E41 Appellation can have alternative forms, i.e. other instances of E41 Appellation that are regarded as equivalent, regardless of the thing it denotes.
Different languages may use different appellations for the same thing, such as the names of major cities. Some appellations may be formulated using a valid noun phrase of a particular language. In these cases, the respective instances of E41 Appellation should also be declared as instances of E33 Linguistic Object. Then the language using the appellation can be declared with the property P72 has language: E56 Language.
Instances of E41 Appellation may be used to identify any instance of E1 CRM Entity and sometimes are characteristic for instances of more specific subclasses of E1 CRM Entity, such as for instances of E52 Time-Span (for instance “dates”), E39 Actor, E53 Place or E28 Conceptual Object. Postal addresses and E-mail addresses are characteristic examples of identifiers used by services transporting things between clients.
Even numerically expressed identifiers for extents in space or time are also regarded as instances of E41 Appellation, such as Gregorian dates or spatial coordinates, even though they allow for determining some time or location by a known procedure starting from a reference point and by virtue of that fact play a double role as instances of E59 Primitive Value.
E41 Appellation should not be confused with the act of naming something. Cf. E15 Identifier Assignment.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Appellation
- Comment: Cette classe comprend tous les signes, significatifs ou non, ou les agencements de signes suivant une syntaxe spécifique, qui sont utilisés ou peuvent être utilisés pour désigner et identifier une instance spécifique d'une classe donnée dans un certain contexte. Les instances d'Appellation n'identifient pas les choses par leur signification, même si elles en possèdent une, mais par convention, tradition ou accord. Les instances d'Appellation sont des constructions culturelles ; à ce titre, elles ont un contexte, une histoire, et un usage dans le temps et dans l'espace propre à un groupe d'utilisateurs donné. Une instance d'Appellation donnée peut avoir des formes alternatives, c'est-à-dire d'autres instances d'Appellation considérées comme équivalentes, indépendamment de la chose qu'elle désigne. Des langues différentes peuvent utiliser des appellations différentes pour une même chose, comme les noms des grandes villes. Certaines appellations peuvent être formulées au moyen d'un groupe nominal valide dans une langue particulière. Dans ces cas, les instances d'Appellation correspondantes doivent également être déclarées comme des instances d'Objet linguistique. La langue utilisant l'appellation peut alors être déclarée au moyen de la propriété a pour langue : Langue. Les instances d'Appellation peuvent servir à identifier n'importe quelle instance d'Entité CRM, et sont parfois caractéristiques d'instances de sous-classes plus spécifiques d'Entité CRM, comme les instances d'Intervalle temporel (par exemple les « dates »), d'Actant, de Lieu ou d'Objet conceptuel. Les adresses postales et les adresses électroniques sont des exemples caractéristiques d'identifiants utilisés par les services chargés d'acheminer des choses entre des clients. Même les identifiants exprimés numériquement pour des étendues dans l'espace ou dans le temps sont également considérés comme des instances d'Appellation, tels que les dates du calendrier grégorien ou les coordonnées spatiales, bien qu'ils permettent de déterminer un moment ou un lieu au moyen d'une procédure connue à partir d'un point de référence, et jouent de ce fait un double rôle en tant qu'instances de Valeur primitive. Appellation ne doit pas être confondue avec l'acte de nommer quelque chose. Cf. E15 Attribution d'identifiant.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Denumire
- Comment: Această clasă cuprinde toate semnele, semnificative sau nu, sau aranjamentele de semne care urmează o sintaxă specifică, folosite sau care pot fi folosite pentru a se referi la și a identifica o anumită instanță a unei clase, într-un context dat. E41_Denumire nu identifică lucrurile prin semnificația lor, chiar dacă întâmplător au una, ci prin convenție, tradiție sau înțelegere. Instanțele de „denumire” sunt construcții culturale; ca atare, ele au un context, o istorie și o utilizare în timp și spațiu proprii unui anumit grup de utilizatori. O anumită instanță de „denumire” poate avea forme alternative, adică alte instanțe de E41_Denumire considerate echivalente, indiferent de lucrul pe care îl denotă. Limbi diferite pot folosi denumiri diferite pentru același lucru, precum numele marilor orașe. Unele denumiri pot fi formulate printr-o sintagmă nominală validă a unei anumite limbi. În aceste cazuri, aceste instanțe de denumire trebuie declarate de asemenea ca instanțe de E33_Obiect_lingvistic. Limba care folosește denumirea poate fi atunci declarată, folosind proprietatea P72_are_limbă, ca E56_Limbă. Instanțele E41_Denumire pot fi folosite pentru a identifica orice instanță de E1_Entitate_CRM și sunt uneori caracteristice pentru instanțe ale unor subclase mai specifice ale entității CRM, precum instanțele de E52_Interval_temporal” (de exemplu, datele unui congres), E39_Actant, E53_Loc sau E28_Obiect_conceptual. Adresele poștale și adresele de e-mail sunt exemple caracteristice de identificatori folosiți de serviciile care transportă lucruri între clienți. Chiar și identificatorii exprimați numeric pentru întinderi în spațiu sau timp sunt de asemenea considerați instanțe de denumiri, precum datele calendarului gregorian sau coordonatele spațiale, chiar dacă acestea permit determinarea unui moment sau a unui loc printr-o procedură cunoscută, pornind de la un punct de referință, jucând astfel un rol dublu, ca instanțe de E59_Valoare_primitivă. E41_Denumire (convențională) nu trebuie confundată cu actul de a atribui un nume/ identificator. Cf. E15_Atribuire_de_identificator.

---

## 13. `E42_Identifier` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E42_Identifier)

**English (official source)**
- Label: Identifier
- Comment: This class comprises strings or codes assigned to instances of E1 CRM Entity in order to identify them uniquely and permanently within the context of one or more organisations. Such codes are often known as inventory numbers, registration codes, etc. and are typically composed of alphanumeric sequences. Postal addresses, telephone numbers, URLs and e-mail addresses are characteristic examples of identifiers used by services transporting things between clients.
The class E42 Identifier is not normally used for machine-generated identifiers used for automated processing unless these are also used by human agents.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Identifiant
- Comment: Cette classe comprend les chaînes de caractères ou les codes attribués à des instances d'Entité CRM afin de les identifier de manière unique et permanente dans le contexte d'une ou plusieurs organisations. Ces codes sont souvent appelés numéros d'inventaire, codes d'enregistrement, etc., et se composent généralement de séquences alphanumériques. Les adresses postales, les numéros de téléphone, les URL et les adresses électroniques constituent des exemples caractéristiques d'identifiants utilisés par les services chargés d'acheminer des choses entre des clients. La classe Identifiant n'est normalement pas utilisée pour les identifiants générés automatiquement à des fins de traitement automatisé, sauf si ceux-ci sont également utilisés par des agents humains.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Identificator
- Comment: Această clasă, E42_Identificator, cuprinde șirurile de caractere sau codurile atribuite instanțelor de E1_Entitate_CRM pentru a le identifica în mod unic și permanent în contextul uneia sau mai multor organizații. Astfel de coduri sunt adesea numite numere de inventar, coduri de înregistrare etc. și sunt de regulă alcătuite din secvențe alfanumerice. Adresele poștale, numerele de telefon, URL-urile și adresele de e-mail sunt exemple caracteristice de identificatori folosiți de serviciile care transportă lucruri între clienți. Clasa E42_Identificator nu se folosește în mod normal pentru identificatori generați automat, utilizați pentru prelucrare automatizată, cu excepția cazului în care aceștia sunt folosiți și de agenți umani.

---

## 14. `E4_Period` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E4_Period)

**English (official source)**
- Label: Period
- Comment: This class comprises sets of coherent phenomena or cultural manifestations occurring in time and space.
It is the social or physical coherence of these phenomena that identify an instance of E4 Period and not the associated spatiotemporal extent. This extent is only the “ground” or space in an abstract physical sense that the actual process of growth, spread and retreat has covered. Consequently, different periods can overlap and coexist in time and space, such as when a nomadic culture exists in the same area and time as a sedentary culture. This also means that overlapping land use rights, common among first nations, amounts to overlapping periods.
Often, this class is used to describe prehistoric or historic periods such as the “Neolithic Period”, the “Ming Dynasty” or the “McCarthy Era”, but also geopolitical units and activities of settlements are regarded as special cases of E4 Period. However, there are no assumptions about the scale of the associated phenomena. In particular all events are seen as synthetic processes consisting of coherent phenomena. Therefore, E4 Period is a superclass of E5 Event. For example, a modern clinical birth, an instance of E67 Birth, can be seen as both a single event, i.e. an instance of E5 Event, and as an extended period, i.e. an instance of E4 Period, that consists of multiple physical processes and complementary activities performed by multiple instances of E39 Actor.
E4 Period is a subclass of E2 Temporal Entity and of E92 Spacetime Volume. The latter is intended as a phenomenal spacetime volume as defined in CIDOC CRMgeo (Doerr &amp; Hiebel, 2013). By virtue of this multiple inheritance, it is possible to discuss the physical extent of an instance of E4 Period without representing each instance of it together with an instance of its associated spacetime volume. This model combines two quite different kinds of substance: an instance of E4 Period is a phenomenon while an instance of E92 Spacetime Volume is an aggregation of points in spacetime. However, the real spatiotemporal extent of an instance of E4 Period is regarded to be unique to it due to all its details and fuzziness; its identity and existence depends uniquely on the identity of the instance of E4 Period. Therefore, this multiple inheritance is unambiguous and effective and furthermore corresponds to the intuitions of natural language.
Typical use of this class in cultural heritage documentation is for documenting cultural and artistic periods. There are two different conceptualisations of ‘artistic style’, defined either by physical features or by historical context. For example, “Impressionism” can be viewed as a period in the European sphere of influence lasting from approximately 1870 to 1905 during which paintings with particular characteristics were produced by a group of artists that included (among others) Monet, Renoir, Pissarro, Sisley and Degas. Alternatively, it can be regarded as a style applicable to all paintings sharing the characteristics of the works produced by the Impressionist painters, regardless of historical context. The first interpretation is an instance of E4 Period, and the second defines morphological object types that fall under E55 Type.
A geopolitical unit as a specific case of an instance of E4 Period is the set of activities and phenomena related to the claim of power, the consequences of belonging to a jurisdictional area and an administrative system that establishes a geopolitical unit. Examples from the modern period are countries or administrative areas of countries such as districts whose actions and structures define activities and phenomena in the area that they intend to govern. The borders of geopolitical units are often defined in contracts or treaties although they may deviate from the actual practice. The spatiotemporal properties of Geopolitical units can be modelled through the properties inherited from E92 Spacetime Volume.
Another specific case of an instance of E4 Period is the actual extent of the set of activities and phenomena as evidenced by their physical traces that define a settlement, such as the populated period of Nineveh.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Période
- Comment: Cette classe comprend des ensembles de phénomènes cohérents ou de manifestations culturelles se produisant dans le temps et dans l'espace. C'est la cohérence sociale ou physique de ces phénomènes qui identifie une période, et non l'étendue spatio-temporelle qui lui est associée. Cette étendue n'est que le « terrain » ou l'espace, au sens physique abstrait, que le processus effectif de croissance, d'expansion et de retrait a couvert. Par conséquent, des périodes différentes peuvent se chevaucher et coexister dans le temps et dans l'espace, comme lorsqu'une culture nomade existe dans la même zone et au même moment qu'une culture sédentaire. Cela signifie également que des droits d'usage du sol qui se chevauchent, courants chez les premières nations, équivalent à des périodes qui se chevauchent. L'usage typique de cette classe dans la documentation du patrimoine culturel consiste à documenter des périodes culturelles et artistiques. Il existe deux conceptualisations différentes du « style artistique », définies soit par des caractéristiques physiques, soit par un contexte historique. Par exemple, l'« impressionnisme » peut être considéré comme une période, dans la sphère d'influence européenne, s'étendant d'environ 1870 à 1905, durant laquelle des peintures présentant des caractéristiques particulières ont été produites par un groupe d'artistes comprenant, entre autres, Monet, Renoir, Pissarro, Sisley et Degas. Il peut aussi être considéré comme un style applicable à toutes les peintures partageant les caractéristiques des œuvres produites par les peintres impressionnistes, indépendamment du contexte historique. La première interprétation constitue une instance de Période, tandis que la seconde définit des types morphologiques d'objets relevant de Type. Période est une sous-classe à la fois d'Entité temporelle et de Volume spatio-temporel. Ce dernier est conçu comme un volume spatio-temporel phénoménal, tel que défini dans CIDOC CRMgeo (Doerr & Hiebel, 2013). Grâce à cet héritage multiple, il est possible de traiter de l'étendue physique d'une période sans devoir représenter chacune de ses instances avec une instance de son volume spatio-temporel associé. Ce modèle combine deux natures de substance assez différentes : une période est un phénomène, tandis qu'un volume spatio-temporel est une agrégation de points dans l'espace-temps. Cependant, l'étendue spatio-temporelle réelle d'une période est considérée comme lui étant propre, du fait de tous ses détails et de son imprécision ; son identité et son existence dépendent uniquement de l'identité de l'instance de Période. Cet héritage multiple est donc non ambigu et opérant, et correspond en outre aux intuitions du langage naturel. Une unité géopolitique, en tant que cas particulier d'une instance de Période, correspond à l'ensemble des activités et des phénomènes liés à la revendication du pouvoir, aux conséquences de l'appartenance à une zone de juridiction, et à un système administratif qui établit une unité géopolitique. Des exemples issus de la période moderne sont les pays ou les subdivisions administratives de pays, telles que les districts, dont les actions et les structures définissent les activités et les phénomènes dans la zone qu'ils entendent gouverner. Les frontières des unités géopolitiques sont souvent définies par des contrats ou des traités, bien qu'elles puissent s'écarter de la pratique effective. Les propriétés spatio-temporelles des unités géopolitiques peuvent être modélisées au moyen des propriétés héritées de Volume spatio-temporel. Un autre cas particulier d'une instance de Période est l'étendue réelle de l'ensemble des activités et des phénomènes, attestée par leurs traces matérielles, qui définit un établissement humain, comme la période de peuplement de Ninive.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Perioadă
- Comment: Această clasă, E4_Perioadă, cuprinde ansambluri de fenomene coerente sau de manifestări culturale care se produc în timp și spațiu. Coerența socială sau fizică a acestor fenomene este cea care identifică o instanță drept „Perioadă”, și nu cuprinderea sa spațio-temporală. Această cuprindere reprezintă doar „terenul” sau spațiul, în sens fizic abstract, pe care l-a acoperit procesul efectiv de creștere, extindere și retragere. În consecință, perioade diferite se pot suprapune și pot coexista în timp și spațiu, ca atunci când o cultură nomadă există în aceeași zonă și în același timp cu o cultură sedentară. Aceasta înseamnă de asemenea că drepturile de folosință a pământului care se suprapun, frecvente la primele națiuni, echivalează cu perioade care se suprapun. Adesea, această clasă este folosită pentru a descrie perioade preistorice sau istorice, precum „Perioada neolitică”, „Dinastia Ming” sau „Epoca McCarthy”, dar și unitățile geopolitice și activitățile așezărilor sunt considerate cazuri speciale de perioadă. Totuși, nu se fac presupuneri privind amploarea fenomenelor asociate. În special, toate evenimentele sunt văzute ca procese sintetice alcătuite din fenomene coerente. Prin urmare, perioada este o superclasă a „Evenimentului”. De exemplu, o naștere clinică modernă, o instanță de E67_Naștere, poate fi văzută atât ca un singur eveniment, adică o instanță de E5_Eveniment, cât și ca o perioadă extinsă, adică o instanță de E4_Perioadă, alcătuită din mai multe procese fizice și activități complementare desfășurate de mai mulți actanți. Perioada este o subclasă atât a E2_Entitate_temporală, cât și a E92_Volum_spațio-temporal. Acesta din urmă este conceput ca un volum spațio-temporal fenomenal, așa cum este definit în CIDOC CRMgeo (Doerr & Hiebel, 2013). În virtutea acestei moșteniri multiple, este posibil să se discute despre întinderea unei perioade fără a fi necesar ca fiecare instanță a acesteia să fie reprezentată împreună cu o instanță a volumului său spațio-temporal asociat. Acest model combină două tipuri destul de diferite de substanță: o perioadă este un fenomen, în timp ce un volum spațio-temporal este o agregare de puncte în spațiu-timp. Totuși, întinderea spațio-temporală reală a unei perioade este considerată unică pentru aceasta, datorită tuturor detaliilor și impreciziei sale; identitatea și existența ei depind exclusiv de identitatea E4_Perioadă. Prin urmare, această moștenire multiplă este lipsită de ambiguitate și eficace, și corespunde, în plus, intuițiilor limbajului natural. Utilizarea tipică a acestei clase în domeniul patrimoniului cultural este pentru documentarea perioadelor culturale și artistice. De pildă, există două moduri diferire de a conceptualiza „stilul artistic”: fie prin trăsături fizice, fie prin context istoric. Și mai precis, „Impresionismul” poate fi văzut ca o perioadă, în sfera de influență europeană, care durează de la aproximativ 1870 până la 1905, în cursul căreia picturi cu caracteristici particulare au fost produse de un grup de artiști care i-a inclus, printre alții, pe Monet, Renoir, Pissarro, Sisley și Degas. Alternativ, poate fi considerat un stil aplicabil tuturor picturilor care împărtășesc caracteristicile operelor produse de pictorii impresioniști, indiferent de contextul istoric. Prima interpretare este o instanță de E4_Perioadă, iar a doua definește tipuri morfologice de obiecte care se încadrează la E55_Tip. O unitate geopolitică, ca un caz particular al unei instanțe de E4_Perioadă, este ansamblul activităților și fenomenelor legate de revendicarea puterii, de consecințele apartenenței la o zonă jurisdicțională și de un sistem administrativ care instituie o unitate geopolitică. Exemple din perioada modernă sunt țările sau zonele administrative ale țărilor, precum districtele, ale căror acțiuni și structuri definesc activități și fenomene în zona pe care intenționează să o guverneze. Frontierele unităților geopolitice sunt adesea definite în contracte sau tratate, deși pot să difere de practica efectivă. Proprietățile spațio-temporale ale unităților geopolitice pot fi modelate prin proprietățile moștenite de la E92_Volumul_spațio-temporal. Un alt caz particular al unei instanțe de E4_Perioadă este întinderea reală a ansamblului de activități și fenomene, atestată de urmele lor materiale, care definește o așezare, precum perioada de locuire a Ninivei.

---

## 15. `E52_Time-Span` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E52_Time-Span)

**English (official source)**
- Label: Time-Span
- Comment: This class comprises abstract temporal extents, in the sense of Galilean physics, having a beginning, an end, and a duration.
Instances of E52 Time-Span have no semantic connotations about phenomena happening within the temporal extent they represent. They do not convey any meaning other than a positioning on the “time-line” of chronology. The actual extent of an instance of E52 Time-Span can be approximated by properties of E52 Time-Span giving inner and outer bounds in the form of dates (instances of E61 Time Primitive). Comparing knowledge about time-spans is fundamental for chronological reasoning.
Some instances of E52 Time-Span may be defined as the actual, in principle observable, temporal extent of instances of E2 Temporal Entity via the property P4 has time-span (is time-span of): E52 Time-Span. They constitute phenomenal time-spans as defined in CRMgeo (Doerr &amp; Hiebel 2013). Since our knowledge of history is imperfect and physical phenomena are fuzzy in nature, the extent of phenomenal time-spans can only be described in approximation. An extreme case of approximation, might, for example, define an instance of E52 Time-Span having unknown beginning, end and duration. It may, nevertheless, be associated with other descriptions by which people can infer knowledge about it, such as in relative chronologies.
Some instances of E52 may be defined precisely as representing a declaration of a temporal extent, as, for instance, done in a business contract. They constitute declarative time-spans as defined in CRMgeo (Doerr &amp; Hiebel 2013) and can be described via the property E61 Time Primitive P170 defines time (time is defined by): E52 Time-Span.
When used as a common E52 Time-Span for two events, it will nevertheless describe them as being simultaneous, even if nothing else is known.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Intervalle temporel
- Comment: Cette classe comprend des étendues temporelles abstraites, au sens de la physique galiléenne, dotées d'un début, d'une fin et d'une durée. Les instances d'Intervalle temporel ne comportent aucune connotation sémantique quant aux phénomènes se produisant au sein de l'étendue temporelle qu'elles représentent. Elles ne véhiculent aucune signification autre qu'un positionnement sur la « ligne du temps » de la chronologie. L'étendue effective d'une instance d'Intervalle temporel peut être approximée au moyen des propriétés d'Intervalle temporel fournissant des bornes intérieures et extérieures sous forme de dates (instances de Primitive temporelle). La comparaison des connaissances relatives aux intervalles temporels est fondamentale pour le raisonnement chronologique. Certaines instances d'Intervalle temporel peuvent être définies comme l'étendue temporelle réelle, en principe observable, d'instances d'Entité temporelle, au moyen de la propriété a pour intervalle temporel (est l'intervalle temporel de) : Intervalle temporel. Elles constituent des intervalles temporels phénoménaux, tels que définis dans CRMgeo (Doerr & Hiebel 2013). Notre connaissance de l'histoire étant imparfaite et les phénomènes physiques étant de nature floue, l'étendue des intervalles temporels phénoménaux ne peut être décrite que de façon approximative. Un cas extrême d'approximation pourrait, par exemple, définir une instance d'Intervalle temporel dont le début, la fin et la durée sont inconnus. Elle peut néanmoins être associée à d'autres descriptions permettant d'en déduire une connaissance, comme dans le cas des chronologies relatives. Certaines instances d'Intervalle temporel peuvent être définies avec précision comme représentant la déclaration d'une étendue temporelle, comme cela se fait par exemple dans un contrat commercial. Elles constituent des intervalles temporels déclaratifs, tels que définis dans CRMgeo (Doerr & Hiebel 2013), et peuvent être décrites au moyen de la propriété Primitive temporelle définit le temps (le temps est défini par) : Intervalle temporel. Lorsqu'il est utilisé comme Intervalle temporel commun à deux événements, il les décrit néanmoins comme étant simultanés, même si aucune autre information n'est connue.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Interval temporal
- Comment: Această clasă cuprinde secvențe temporale abstracte, în sensul fizicii galileene, având un început, un sfârșit și o durată. Instanțele de E52_Interval_temporal” nu au nicio conotație semantică privind fenomenele care se produc în cadrul întinderii temporale pe care o reprezintă. Ele nu transmit niciun sens în afara unei poziționări pe „linia timpului” a cronologiei. Întinderea efectivă a unei instanțe de E52_Interval_temporal poate fi aproximată prin proprietăți ale E52_Interval_temporal care oferă limite interioare și exterioare sub formă de date (instanțe de E61_Primitivă_temporală). Compararea cunoștințelor privind intervalele temporale este fundamentală pentru raționamentul cronologic. Unele instanțe de E52_Interval_temporal pot fi definite drept întinderea temporală reală, în principiu observabilă, a instanțelor de E2_Entitate_temporală, folosind proprietatea P4_are_interval_temporal (este intervalul temporal al). Acestea constituie intervale temporale fenomenale, așa cum sunt definite în CRMgeo (Doerr & Hiebel 2013). Deoarece cunoștințele noastre despre istorie sunt imperfecte, iar fenomenele fizice sunt neclare prin natura lor, întinderea intervalelor temporale fenomenale poate fi descrisă doar aproximativ. Un caz extrem de aproximare ar putea, de exemplu, defini o instanță de E52_Interval_temporal al cărei început, sfârșit și durată sunt necunoscute. Aceasta poate fi totuși asociată cu alte descrieri prin care se pot deduce cunoștințe despre ea, precum în cronologiile relative. Unele instanțe de E52 pot fi definite cu precizie ca reprezentând declararea unei întinderi temporale, așa cum se face, de exemplu, într-un contract comercial. Acestea constituie intervale temporale declarative, așa cum sunt definite în CRMgeo (Doerr & Hiebel 2013), și pot fi descrise prin proprietatea P170_definește_timpul (timpul este definit de)”. Atunci când este folosit ca interval temporal comun pentru două evenimente, acesta le va descrie totuși ca fiind simultane, chiar dacă nu se cunoaște nimic altceva.

---

## 16. `E53_Place` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E53_Place)

**English (official source)**
- Label: Place
- Comment: This class comprises extents in the natural space where people live, in particular on the surface of the Earth, in the pure sense of physics: independent from temporal phenomena and matter. They may serve describing the physical location of things or phenomena or other areas of interest. Geometrically, instances of E53 Place constitute single contiguous areas or a finite aggregation of disjoint areas in space which are each individually contiguous. They may have fuzzy boundaries.
The instances of E53 Place are usually determined by reference to the position of “immobile” objects such as buildings, cities, mountains, rivers, or dedicated geodetic marks, but may also be determined by reference to mobile objects. A Place can be determined by combining a frame of reference and a location with respect to this frame.
It is sometimes argued that instances of E53 Place are best identified by global coordinates or absolute reference systems. However, relative references are often more relevant in the context of cultural documentation and tend to be more precise. In particular, people are often interested in position in relation to large, mobile objects, such as ships. For example, the Place at which Nelson died is known with reference to a large mobile object, i.e. H.M.S Victory. A resolution of this Place in terms of absolute coordinates would require knowledge of the movements of the vessel and the precise time of death, either of which may be revised, and the result would lack historical and cultural relevance.
Any instance of E18 Physical Thing can serve as a frame of reference for an instance of E53 Place. This may be documented using the property P157 is at rest relative to (provides reference space for).

**Français (reference) _(label: official, comment: working translation)_**
- Label: Lieu
- Comment: Cette classe comprend des étendues dans l'espace naturel où vivent les êtres humains, en particulier à la surface de la Terre, au sens purement physique du terme : indépendamment des phénomènes temporels et de la matière. Elles peuvent servir à décrire la position physique de choses, de phénomènes, ou d'autres zones d'intérêt. Géométriquement, les instances de Lieu constituent des zones contiguës uniques, ou une agrégation finie de zones disjointes dans l'espace, chacune étant individuellement contiguë. Elles peuvent présenter des limites floues. Les instances de Lieu sont habituellement déterminées par référence à la position d'objets « immobiles », tels que des bâtiments, des villes, des montagnes, des rivières, ou des repères géodésiques dédiés, mais elles peuvent également être déterminées par référence à des objets mobiles. Un lieu peut être déterminé en combinant un cadre de référence et une position par rapport à ce cadre. Il est parfois avancé que les instances de Lieu s'identifient au mieux au moyen de coordonnées globales ou de systèmes de référence absolus. Cependant, les références relatives sont souvent plus pertinentes dans le contexte de la documentation culturelle et tendent à être plus précises. En particulier, on s'intéresse souvent à une position par rapport à de grands objets mobiles, tels que des navires. Par exemple, le lieu où Nelson est mort est connu par référence à un grand objet mobile, à savoir le H.M.S. Victory. Une résolution de ce lieu en termes de coordonnées absolues nécessiterait de connaître les mouvements du navire ainsi que l'heure précise du décès, deux éléments susceptibles d'être révisés, et le résultat obtenu manquerait de pertinence historique et culturelle. Toute instance de Chose matérielle peut servir de cadre de référence pour une instance de Lieu. Cela peut être documenté au moyen de la propriété est au repos par rapport à (fournit l'espace de référence de).

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Loc
- Comment: Această clasă, E53_Loc, cuprinde întinderi din spațiul natural în care trăiesc oamenii, în special pe suprafața Pământului, în sensul pur fizic al termenului: independent de fenomenele temporale și de materie. Ele pot servi la descrierea locației fizice a lucrurilor sau a fenomenelor, ori a altor zone de interes. Din punct de vedere geometric, instanțele de E53_Loc constituie zone contigue unice sau o agregare finită de zone disjuncte în spațiu, fiecare fiind, la rândul ei, contiguă. Ele pot avea limite neclare. Instanțele de E53_Loc sunt de regulă determinate prin raportare la poziția unor obiecte „imobile”, precum clădiri, orașe, munți, râuri sau repere geodezice dedicate, dar pot fi determinate și prin raportare la obiecte mobile. Un loc poate fi determinat prin combinarea unui cadru de referință și a unei poziții în raport cu acest cadru. Se susține uneori că instanțele de E53_Loc sunt cel mai bine identificate prin coordonate globale sau sisteme de referință absolute. Totuși, referințele relative sunt adesea mai relevante în contextul documentării culturale și tind să fie mai precise. În special, oamenii sunt adesea interesați de poziția în raport cu obiecte mari, mobile, precum navele. De exemplu, locul în care a murit Nelson este cunoscut prin raportare la un obiect mare, mobil, și anume H.M.S. Victory. O rezolvare a acestui loc în termeni de coordonate absolute ar necesita cunoașterea mișcărilor navei și a momentului precis al decesului, ambele putând fi revizuite, iar rezultatul ar fi lipsit de relevanță istorică și culturală. Orice instanță de E18_Lucru_material poate servi drept cadru de referință pentru o instanță de E53_Loc. Acest lucru poate fi documentat utilizând proprietatea P157_este_în repaus_relativ_față_de (oferă spațiul de referință pentru).

---

## 17. `E54_Dimension` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E54_Dimension)

**English (official source)**
- Label: Dimension
- Comment: This class comprises quantifiable properties that can be measured by some calibrated means and can be approximated by values, i.e. points or regions in a mathematical or conceptual space, such as natural or real numbers, RGB values, etc.
An instance of E54 Dimension represents the empirical or theoretically derived quantity, including the precision tolerances resulting from the particular method or calculation. The identity of an instance of E54 Dimension depends on the method of its determination because each method may produce different values even when determining comparable qualities. For instance, the wingspan of a bird alive or dead is a different dimension. Thermoluminescence dating and Rehydroxylation [RHX] dating are different dimensions of temporal distance from now, even if they aim at dating the same object. The method of determination should be expressed using the property P2 has type (is type of). Note that simple terms such as “diameter” or “length” are normally insufficient to unambiguously describe a respective dimension. In contrast, “maximum linear extent” may be sufficient.
The properties of the class E54 Dimension allow for expressing the numerical approximation of the values of instances of E54 Dimension adequate to the precision of the applied method of determination. If the respective quantity belongs to a non-discrete space according to the laws of physics, such as spatial distances, it is recommended to record them as approximations by intervals or regions of indeterminacy enclosing the assumed true values. For instance, a length of 5 cm may be recorded as 4.5-5.5 cm, according to the precision of the respective observation. Note, that comparability of values described in different units depends critically on the representation as value regions.
Numerical approximations in archaic instances of E58 Measurement Unit used in historical records should be preserved. Equivalents corresponding to current knowledge should be recorded as additional instances of E54 Dimension, as appropriate.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Dimension
- Comment: Cette classe comprend les propriétés quantifiables qui peuvent être mesurées au moyen d'un instrument étalonné et approximées par des valeurs, c'est-à-dire des points ou des régions dans un espace mathématique ou conceptuel, tels que des nombres entiers naturels ou réels, des valeurs RVB, etc. Une instance de Dimension représente la grandeur obtenue empiriquement ou de façon théorique, y compris les tolérances de précision résultant de la méthode ou du calcul particulier employé. L'identité d'une instance de Dimension dépend de sa méthode de détermination, car chaque méthode peut produire des valeurs différentes même en déterminant des grandeurs comparables. Par exemple, l'envergure d'un oiseau vivant ou mort constitue une dimension différente. La datation par thermoluminescence et la datation par réhydroxylation [RHX] constituent des dimensions différentes de la distance temporelle par rapport au présent, même si elles visent à dater le même objet. La méthode de détermination doit être exprimée au moyen de la propriété a pour type (est le type de). Notez que des termes simples tels que « diamètre » ou « longueur » sont normalement insuffisants pour décrire sans ambiguïté une dimension donnée. En revanche, « étendue linéaire maximale » peut s'avérer suffisant. Les propriétés de la classe Dimension permettent d'exprimer l'approximation numérique des valeurs des instances de Dimension, adaptée à la précision de la méthode de détermination appliquée. Si la grandeur concernée relève d'un espace non discret selon les lois de la physique, comme les distances spatiales, il est recommandé de les consigner comme des approximations, sous forme d'intervalles ou de régions d'indétermination englobant les valeurs vraies supposées. Par exemple, une longueur de 5 cm peut être consignée comme 4,5-5,5 cm, selon la précision de l'observation concernée. Notez que la comparabilité de valeurs exprimées dans des unités différentes dépend de façon critique de leur représentation sous forme de régions de valeurs. Les approximations numériques exprimées dans des instances archaïques d'Unité de mesure utilisées dans les archives historiques doivent être préservées. Les équivalents correspondant aux connaissances actuelles doivent être consignés comme des instances supplémentaires de Dimension, le cas échéant.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Dimensiune
- Comment: Această clasă, E54_Dimensiune, cuprinde proprietăți cuantificabile care pot fi măsurate prin anumite mijloace-etalon și pot fi aproximate prin valori, adică puncte sau regiuni într-un spațiu matematic sau conceptual, precum numere naturale sau reale, valori RGB etc. O instanță de E54_Dimensiune reprezintă mărimea obținută empiric sau derivată teoretic, incluzând toleranțele de precizie rezultate din metoda sau calculul particular folosite. Identitatea unei instanțe de dimensiune depinde de metoda determinării sale, deoarece fiecare metodă poate produce valori diferite chiar și atunci când se determină mărimi comparabile. De exemplu, anvergura aceleiași păsări vii sau moarte rezultă în dimensiuni diferite. Metodele de datare prin termoluminiscență sau prin rehidroxilare [RHX] produc dimensiuni diferite ale distanței temporale față de prezent, chiar dacă ambele urmăresc datarea aceluiași obiect. Metoda de determinare trebuie exprimată prin proprietatea P2_are_ca_tip (este tip de). Rețineți că termeni simpli precum „diametru” sau „lungime” sunt de regulă insuficienți pentru a descrie fără ambiguitate o anumită dimensiune. În schimb, „întinderea liniară maximă” poate fi suficientă. Proprietățile clasei E54_Dimensiune permit exprimarea aproximării numerice a valorilor instanțelor de dimensiune, adecvată preciziei metodei de determinare aplicate. Dacă mărimea respectivă aparține unui spațiu necontinuu conform legilor fizicii, precum distanțele spațiale, se recomandă înregistrarea lor ca aproximări prin intervale sau regiuni de nedeterminare care includ valorile adevărate presupuse. De exemplu, o lungime de 5 cm poate fi înregistrată ca 4,5-5,5 cm, în funcție de precizia observației respective. Rețineți că posibilitatea de a compara valori exprimate în unități diferite depinde în mod critic de reprezentarea lor ca regiuni de valori. Aproximările numerice aparținând sistemelor arhaice de E58_Unitate_de_măsură folosite în înregistrările istorice trebuie păstrate. Echivalentele corespunzătoare cunoștințelor actuale trebuie înregistrate ca instanțe suplimentare de dimensiune, după caz.

---

## 18. `E55_Type` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E55_Type)

**English (official source)**
- Label: Type
- Comment: This class comprises concepts denoted by terms from thesauri and controlled vocabularies used to characterize and classify instances of CIDOC CRM classes. Instances of E55 Type represent concepts, in contrast to instances of E41 Appellation which are used to name instances of CIDOC CRM classes.
E55 Type provides an interface to domain specific ontologies and thesauri. These can be represented in the CIDOC CRM as subclasses of E55 Type, forming hierarchies of terms, i.e. instances of E55 Type linked via P127 has broader term (has narrower term): E55 Type. Such hierarchies may be extended with additional properties.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Type
- Comment: Cette classe comprend les concepts désignés par des termes issus de thésaurus et de vocabulaires contrôlés, utilisés pour caractériser et classer les instances des classes du CIDOC CRM. Les instances de Type représentent des concepts, à la différence des instances d'Appellation, qui servent à nommer les instances des classes du CIDOC CRM. Type constitue une interface vers des ontologies et des thésaurus spécifiques à un domaine. Ceux-ci peuvent être représentés dans le CIDOC CRM comme des sous-classes de Type, formant des hiérarchies de termes, c'est-à-dire des instances de Type reliées entre elles par la propriété a pour terme générique (a pour terme spécifique) : Type. Ces hiérarchies peuvent être enrichies au moyen de propriétés supplémentaires.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Tip
- Comment: Această clasă, E55_Tip, cuprinde concepte desemnate prin termeni din tezaure și vocabulare controlate, folosite pentru a caracteriza și clasifica instanțele claselor CIDOC CRM. Instanțele de E55_Tip reprezintă concepte, spre deosebire de instanțele de E41_Denumire, care servesc la denumirea instanțelor claselor CIDOC CRM. E55_Tip oferă o interfață către ontologii și tezaure specifice unui domeniu. Ontologiile și tezaurele pot fi reprezentate în CIDOC CRM ca subclase ale E55_Tip, sub forma unor ierarhii de termeni, adică de instanțe E55_Tip legate prin proprietatea P127_are_drept_termen_generic (are termen specific). Astfel de ierarhii pot fi extinse cu proprietăți suplimentare.

---

## 19. `E56_Language` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E56_Language)

**English (official source)**
- Label: Language
- Comment: This class is a specialization of E55 Type and comprises the natural languages in the sense of concepts.
This type is used categorically in the model without reference to instances of it, i.e. the Model does not foresee the description of instances of instances of E56 Language, e.g. “instances of Mandarin Chinese”.
It is recommended that internationally or nationally agreed codes and terminology should be used to denote instances of E56 Language, such as those defined in ISO 639-3:2007 and later versions.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Langue
- Comment: Cette classe est une spécialisation de Type et comprend les langues naturelles envisagées comme des concepts. Ce type est utilisé de manière catégorielle dans le modèle, sans référence à ses propres instances : le modèle ne prévoit pas la description d'instances d'instances de Langue, telles que des « instances de mandarin ». Il est recommandé d'utiliser, pour désigner les instances de Langue, des codes et une terminologie reconnus au niveau international ou national, tels que ceux définis par la norme ISO 639-3:2007 et ses versions ultérieures.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Limbă
- Comment: Această clasă, E56_Limbă, este o specializare a E55_Tip și cuprinde limbile naturale, în sensul de concepte. Acest tip este folosit în mod categoric în model, fără referire la instanțe proprii, adică modelul nu prevede descrierea unor instanțe ale instanțelor de E56_Limbă, precum „instanțe de mandarină”. Pentru astfel de exemple (e.g. limba mandarină), se recomandă folosirea, pentru a desemna instanțele de E56_Limbă, a unor coduri și a unei terminologii recunoscute la nivel internațional sau național, precum cele definite în ISO 639-3:2007 și versiunile ulterioare.

---

## 20. `E57_Material` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E57_Material)

**English (official source)**
- Label: Material
- Comment: This class is a specialization of E55 Type and comprises the concepts of materials.
Instances of E57 Material may denote properties of matter before its use, during its use, and as incorporated in an object, such as ultramarine powder, tempera paste, reinforced concrete. Discrete pieces of raw-materials kept in museums, such as bricks, sheets of fabric, pieces of metal, should be modelled individually in the same way as other objects. Discrete used or processed pieces, such as the stones from Nefer Titi's temple, should be modelled as parts (cf. P46 is composed of (forms part of): E18 Physical Thing).
This type is used categorically in the model without reference to instances of it, i.e. the Model does not foresee the description of instances of instances of E57 Material, e.g. “instances of gold”.
It is recommended that internationally or nationally agreed codes and terminology should be used.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Matériau
- Comment: Cette classe est une spécialisation de Type et comprend les concepts de matériaux. Les instances de Matériau peuvent désigner des propriétés de la matière avant son usage, pendant son usage, et une fois incorporée à un objet, comme la poudre d'outremer, la pâte de détrempe, ou le béton armé. Les pièces discrètes de matières premières conservées dans les musées, telles que des briques, des morceaux de tissu ou des fragments de métal, doivent être modélisées individuellement de la même manière que les autres objets. Les fragments discrets utilisés ou transformés, comme les pierres du temple de Néfertiti, doivent être modélisés comme des parties (cf. est composé de (forme partie de) : Chose matérielle). Ce type est utilisé de manière catégorielle dans le modèle, sans référence à ses propres instances : le modèle ne prévoit pas la description d'instances d'instances de Matériau, telles que des « instances d'or ». Il est recommandé d'utiliser des codes et une terminologie reconnus au niveau international ou national.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Material
- Comment: Această clasă, E57_Material, este o specializare a E55_Tip și cuprinde conceptele de materiale. Instanțele de E57_Material pot desemna proprietăți ale materiei înainte de utilizarea sa, în timpul utilizării sale, și odată încorporată într-un obiect, precum pudra de ultramarin, pasta de tempera sau betonul armat. Piesele discrete de materii prime păstrate în muzee, precum cărămizi, bucăți de material textil sau fragmente de metal, trebuie modelate individual, în același mod ca și celelalte obiecte. Fragmentele discrete folosite sau prelucrate, precum pietrele din templul Nefertitei, trebuie modelate ca părți (cf. P46_este_compus_din (face parte din) E18_lucru_material). Acest tip este folosit în mod categoric în model, fără referire la instanțe proprii, adică modelul nu prevede descrierea unor instanțe ale instanțelor de E57_Material, precum „instanțe de aur”. Pentru un astfel de exemplu (e.g. „aur”), se recomandă folosirea unor coduri și a unei terminologii recunoscute la nivel internațional sau național.

---

## 21. `E58_Measurement_Unit` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E58_Measurement_Unit)

**English (official source)**
- Label: Measurement Unit
- Comment: This class is a specialization of E55 Type and comprises the types of measurement units: feet, inches, centimetres, litres, lumens, etc.
This type is used categorically in the model without reference to instances of it, i.e. the model does not foresee the description of instances of instances of E58 Measurement Unit, e.g. “instances of cm”.
Système International (SI) units or internationally recognized non-SI terms should be used whenever possible, such as those defined by ISO80000:2009. Archaic Measurement Units used in historical records should be preserved.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Unité de mesure
- Comment: Cette classe est une spécialisation de Type et comprend les types d'unités de mesure : pieds, pouces, centimètres, litres, lumens, etc. Ce type est utilisé de manière catégorielle dans le modèle, sans référence à ses propres instances : le modèle ne prévoit pas la description d'instances d'instances d'Unité de mesure, telles que des « instances de cm ». Il convient d'utiliser, chaque fois que possible, les unités du Système international (SI) ou des termes hors SI reconnus internationalement, tels que ceux définis par la norme ISO 80000:2009. Les unités de mesure archaïques utilisées dans les archives historiques doivent être préservées.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Unitate de măsură
- Comment: Această clasă, E58_Unitate_de_măsură, este o specializare a E55_Tip și cuprinde tipurile de unități de măsură: picioare, țoli, centimetri, litri, lumeni etc. Acest tip este folosit în mod categoric în model, fără referire la instanțe proprii, adică modelul nu prevede descrierea unor instanțe ale instanțelor de E58_Unitate_de_măsură, precum „instanțe de cm”. Ori de câte ori este posibil, trebuie folosite unități ale Sistemului Internațional (SI) sau termeni recunoscuți la nivel internațional din afara SI, precum cei definiți de ISO 80000:2009. Unitățile de măsură arhaice folosite în înregistrările istorice trebuie păstrate.

---

## 22. `E67_Birth` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E67_Birth)

**English (official source)**
- Label: Birth
- Comment: This class comprises the births of human beings. E67 Birth is a biological event focussing on the context of people coming into life. (E63 Beginning of Existence comprises the coming into life of any living being.)
Twins, triplets, etc. are brought into life by the same instance of E67 Birth. The introduction of the E67 Birth event as a documentation element allows the description of a range of family relationships in a simple model. Suitable extensions may describe more details and the complexity of motherhood since the advent of modern medicine. In this model, the biological father is not seen as a necessary participant in the E67 Birth.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Naissance
- Comment: Cette classe comprend les naissances d'êtres humains. Naissance est un événement biologique centré sur le contexte dans lequel des personnes viennent à la vie. (Début d'existence comprend, pour sa part, la venue à la vie de tout être vivant.) Les jumeaux, triplés, etc., sont amenés à la vie par une seule et même instance de Naissance. L'introduction de l'événement Naissance comme élément de documentation permet de décrire un ensemble de relations familiales au moyen d'un modèle simple. Des extensions appropriées peuvent décrire plus en détail la complexité de la maternité depuis l'avènement de la médecine moderne. Dans ce modèle, le père biologique n'est pas considéré comme un participant nécessaire à la Naissance.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Naștere
- Comment: Această clasă, E67_Naștere, cuprinde nașterile ființelor umane. E67_Naștere este un eveniment biologic centrat pe contextul în care oamenii vin pe lume (de comparat cu E63_Început_al_existenței, care vizează venirea pe lume a oricărei ființe vii). Venirea pe lume a gemenilor, tripleților etc. este descrisă prin aceeași instanță de E67_Naștere. Introducerea evenimentului E67_Naștere ca element de documentare permite descrierea unei game de relații de familie printr-un model simplu. Extensii adecvate pot descrie în detaliu complexitatea maternității de la apariția medicinei moderne. În acest model, tatăl biologic nu este considerat un participant necesar la E67_Naștere.

---

## 23. `E69_Death` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E69_Death)

**English (official source)**
- Label: Death
- Comment: This class comprises the deaths of human beings.
If a person is killed, their death should be instantiated as E69 Death and as E7 Activity. The death or perishing of other living beings should be documented as instances of E64 End of Existence.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Mort
- Comment: Cette classe comprend les décès d'êtres humains. Si une personne est tuée, son décès doit être instancié à la fois comme Mort et comme Activité. Le décès ou la disparition d'autres êtres vivants doit être documenté comme des instances de Fin d'existence.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Moarte
- Comment: Această clasă, E69_Moarte, cuprinde decesele ființelor umane. Dacă o persoană este ucisă, decesul acesteia trebuie instanțiat atât ca E69_Moarte, cât și ca E7_Activitate. Decesul sau dispariția altor ființe vii (altele decât ființele umane) trebuie documentate ca instanțe de E64_Sfârșit_al_existenței.

---

## 24. `E70_Thing` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E70_Thing)

**English (official source)**
- Label: Thing
- Comment: This general class comprises discrete, identifiable, instances of E77 Persistent Item that are documented as single units, that either consist of matter or depend on being carried by matter and are characterized by relative stability.
They may be intellectual products or physical things. They may, for instance, have a solid physical form, an electronic encoding, or they may be a logical concept or structure.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Chose
- Comment: Cette classe générale comprend les instances discrètes et identifiables d'Élément persistant, documentées comme des unités uniques, qui soit sont constituées de matière, soit dépendent d'être portées par de la matière, et se caractérisent par une stabilité relative. Elles peuvent être des produits intellectuels ou des choses matérielles. Elles peuvent, par exemple, avoir une forme physique solide, un encodage électronique, ou être un concept ou une structure logique.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Lucru
- Comment: Această clasă, E70_Lucru generală cuprinde instanțe discrete, identificabile, de E77_Element_persistent, care sunt documentate ca unități unice, care fie sunt constituite din materie, fie sunt purtate de materie, și care se caracterizează printr-o stabilitate relativă. E70_Lucru pot fi produse intelectuale sau obiecte materiale. Ele pot avea, de exemplu, o formă fizică solidă, o codificare electronică, sau pot fi un concept ori o structură logică.

---

## 25. `E72_Legal_Object` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E72_Legal_Object)

**English (official source)**
- Label: Legal Object
- Comment: This class comprises those material or immaterial items to which instances of E30 Right, such as the right of ownership or use, can be applied.
This is generally true for all instances of E18 Physical Thing. In the case of instances of E28 Conceptual Object, however, the identity of an instance of E28 Conceptual Object or the method of its use may be too ambiguous to reliably establish instances of E30 Right, as in the case of taxa and inspirations. Ownership of corporations is currently regarded as out of scope of the CIDOC CRM.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Objet juridique
- Comment: Cette classe comprend les éléments matériels ou immatériels auxquels peuvent s'appliquer des instances de Droit, tel le droit de propriété ou d'usage. Cela vaut généralement pour toutes les choses matérielles. Dans le cas des objets conceptuels, en revanche, l'identité d'un objet conceptuel ou la manière dont il est utilisé peut être trop ambiguë pour établir de façon fiable des instances de Droit, comme dans le cas des taxons ou des sources d'inspiration. La propriété des personnes morales est actuellement considérée comme hors du champ d'application du CIDOC CRM.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Obiect juridic
- Comment: Această clasă, E72_Obiect_juridic, cuprinde acele elemente materiale sau imateriale cărora li se pot aplica instanțe de E30_Drept, precum dreptul de proprietate sau de folosință. Acest lucru este valabil, în general, pentru toate instanțele de E18_Lucru_material. În cazul instanțelor de E28_Obiect_conceptual, însă, identitatea unei instanțe de obiect conceptual sau modul în care este utilizată poate fi prea ambiguă pentru a stabili în mod fiabil instanțe de E30_Drept, precum în cazul taxonilor și al surselor de inspirație. Proprietatea morală este considerată în prezent ca fiind în afara sferei de aplicare a CIDOC CRM.

---

## 26. `E7_Activity` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E7_Activity)

**English (official source)**
- Label: Activity
- Comment: This class comprises actions intentionally carried out by instances of E39 Actor that result in changes of state in the cultural, social, or physical systems documented.
This notion includes complex, composite, and long-lasting actions such as the building of a settlement or a war, as well as simple, short-lived actions such as the opening of a door.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Activité
- Comment: Cette classe comprend les actions menées intentionnellement par des actants et qui entraînent des changements d'état dans les systèmes culturels, sociaux ou physiques documentés. Cette notion englobe des actions complexes, composites et de longue durée, telles que la construction d'un établissement humain ou une guerre, ainsi que des actions simples et brèves, telles que l'ouverture d'une porte.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Activitate
- Comment: Această clasă, E7_Activitate, cuprinde acțiunile desfășurate în mod intenționat de instanțe de E39_Actant, care au ca rezultat schimbări de stare în sistemele culturale, sociale sau fizice documentate. Această noțiune include acțiuni complexe, compuse și de lungă durată, precum construirea unei așezări sau un război, precum și acțiuni simple, de scurtă durată, precum deschiderea unei uși.

---

## 27. `E89_Propositional_Object` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E89_Propositional_Object)

**English (official source)**
- Label: Propositional Object
- Comment: This class comprises immaterial items, including but not limited to stories, plots, procedural prescriptions, algorithms, laws of physics or images that are, or represent in some sense, sets of propositions about real or imaginary things and that are documented as single units or serve as topic of discourse.
This class also comprises items that are “about” something in the sense of a subject. In the wider sense, this class includes expressions of psychological value such as non-figural art and musical themes. However, conceptual items such as types and classes are not instances of E89 Propositional Object. This should not be confused with the definition of a type, which is indeed an instance of E89 Propositional Object.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Objet propositionnel
- Comment: Cette classe comprend les éléments immatériels, incluant notamment, sans s'y limiter, les récits, les intrigues, les prescriptions procédurales, les algorithmes, les lois de la physique ou les images qui sont, ou représentent en un certain sens, des ensembles de propositions relatives à des choses réelles ou imaginaires, et qui sont documentés comme des unités uniques ou servent de sujet de discours. Cette classe comprend également les éléments qui portent « sur » quelque chose, au sens d'un sujet. Au sens large, cette classe inclut des expressions de valeur psychologique telles que l'art non figuratif et les thèmes musicaux. Les éléments conceptuels tels que les types et les classes ne sont toutefois pas des instances d'Objet propositionnel. Cela ne doit pas être confondu avec la définition d'un type, qui constitue quant à elle bel et bien une instance d'Objet propositionnel.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Obiect propozițional
- Comment: Această clasă, E89_Obiect_propozițional, cuprinde elemente imateriale, incluzând, dar fără a se limita la, povești, intrigi, prescripții procedurale, algoritmi, legi ale fizicii sau imagini care sunt, sau reprezintă într-un anumit sens, ansambluri de propoziții despre lucruri reale sau imaginare și care sunt documentate ca unități unice sau servesc drept subiect de discurs. Această clasă cuprinde de asemenea elemente care sunt „despre” ceva, în sensul unui subiect. În sens larg, această clasă include expresii de valoare psihologică, precum arta non-figurativă și temele muzicale. Totuși, elementele conceptuale, precum tipurile și clasele, nu sunt instanțe de E89_Obiect_propozițional. Acest lucru nu trebuie confundat cu definiția unui tip, care este, într-adevăr, o instanță de E89 Obiect propozițional.

---

## 28. `E90_Symbolic_Object` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E90_Symbolic_Object)

**English (official source)**
- Label: Symbolic Object
- Comment: This class comprises identifiable symbols and any aggregation of symbols, such as characters, identifiers, traffic signs, emblems, texts, data sets, images, musical scores, multimedia objects, computer program code, or mathematical formulae that have an objectively recognizable structure and that are documented as single units.
It includes sets of signs of any nature, which may serve to designate something, or to communicate some propositional content. An instance of E90 Symbolic Object may or may not have a specific meaning, for example an arbitrary character string.
In some cases, the content of an instance of E90 Symbolic Object may completely be represented by a serialized digital content model, such as a sequence of ASCII-encoded characters, an XML or HTML document, or a TIFF image. The property P3 has note and its subproperty P190 has symbolic content allow for the description of this content model. In order to disambiguate which symbolic level is the carrier of the meaning, the property P3.1 has type can be used to specify the encoding (e.g. “bit”, “Latin character”, RGB pixel).

**Français (reference) _(label: official, comment: working translation)_**
- Label: Objet symbolique
- Comment: Cette classe comprend les symboles identifiables et toute agrégation de symboles, tels que des caractères, des identifiants, des panneaux de signalisation, des emblèmes, des textes, des jeux de données, des images, des partitions musicales, des objets multimédias, du code informatique, ou des formules mathématiques, dotés d'une structure objectivement reconnaissable et documentés comme des unités uniques. Elle inclut des ensembles de signes de toute nature, pouvant servir à désigner quelque chose ou à communiquer un contenu propositionnel. Une instance d'Objet symbolique peut avoir ou non une signification spécifique, comme dans le cas d'une chaîne de caractères arbitraire. Dans certains cas, le contenu d'une instance d'Objet symbolique peut être représenté intégralement par un modèle de contenu numérique sérialisé, tel qu'une séquence de caractères encodés en ASCII, un document XML ou HTML, ou une image TIFF. La propriété a pour note et sa sous-propriété a pour contenu symbolique permettent de décrire ce modèle de contenu. Afin de lever toute ambiguïté quant au niveau symbolique porteur de la signification, la propriété P3.1 a pour type peut être utilisée pour préciser l'encodage (par exemple « bit », « caractère latin », pixel RVB).

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Obiect simbolic
- Comment: Această clasă, E90_Obiect_simbolic, cuprinde simboluri identificabile și orice agregare de simboluri, precum caractere, identificatori, semne de circulație, embleme, texte, seturi de date, imagini, partituri muzicale, obiecte multimedia, cod de program informatic sau formule matematice, care au o structură recognoscibilă în mod obiectiv și care sunt documentate ca unități unice. Include ansambluri de semne de orice natură, care pot servi la desemnarea a ceva, sau la comunicarea unui anumit conținut propozițional. O instanță de E90_Obiect_simbolic poate avea sau nu o semnificație specifică, de exemplu un șir de caractere arbitrar. În unele cazuri, conținutul unei instanțe de E90_Obiect_simbolic poate fi reprezentat integral printr-un model de conținut digital serializat, precum o secvență de caractere codificate ASCII, un document XML sau HTML, sau o imagine TIFF. Proprietatea P3_are_drept_notă și subproprietatea sa P190_are_conținut_simbolic permit descrierea acestui model de conținut. Pentru a elimina ambiguitatea privind nivelul simbolic purtător al semnificației, proprietatea P3.1_are_ca_tip poate fi folosită pentru a preciza codificarea (de exemplu „bit”, „caracter latin”, pixel RGB).

---

## 29. `P3_has_note` — CIDOC-CRM (data_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P3_has_note)

**English (official source)**
- Label: has note
- Comment: This property is a container for all informal descriptions about an object that have not been expressed in terms of CIDOC CRM constructs.
In particular, it captures the characterisation of the item itself, its internal structures, appearance, etc.
Like property P2 has type (is type of), this property is a consequence of the restricted focus of the CIDOC CRM. The aim is not to capture, in a structured form, everything that can be said about an item; indeed, the CIDOC CRM formalism is not regarded as sufficient to express everything that can be said. Good practice requires use of distinct note fields for different aspects of a characterisation. The P3.1 has type property of P3 has note allows differentiation of specific notes, e.g. “construction”, “decoration”, etc.
An item may have many notes, but a note is attached to a specific item.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour note
- Comment: Cette propriété sert de conteneur pour toutes les descriptions informelles d'un objet qui n'ont pas été exprimées au moyen des constructions du CIDOC CRM. Elle saisit en particulier la caractérisation de l'élément lui-même, ses structures internes, son apparence, etc. Comme la propriété a pour type (est le type de), cette propriété découle du champ d'application volontairement restreint du CIDOC CRM. L'objectif n'est pas de saisir, sous une forme structurée, tout ce qui peut être dit d'un élément ; le formalisme du CIDOC CRM n'est en effet pas considéré comme suffisant pour exprimer tout ce qui peut être dit. Une bonne pratique consiste à utiliser des champs de note distincts pour différents aspects d'une caractérisation. La propriété P3.1 a pour type, rattachée à a pour note, permet de différencier des notes spécifiques, par exemple « construction », « décoration », etc. Un élément peut avoir de nombreuses notes, mais chaque note est rattachée à un élément spécifique.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are drept_notă
- Comment: Această proprietate, P3_are_drept_notă, este un container pentru toate descrierile informale despre un obiect care nu au fost exprimate în termenii construcțiilor CIDOC CRM. În particular, ea surprinde caracterizarea elementului însuși, structurile sale interne, aspectul etc. La fel ca proprietatea P2_are_ca_tip (este_tip_de), această proprietate este o consecință a domeniului de aplicare restrâns în mod deliberat al CIDOC CRM. Scopul nu este de a surprinde, într-o formă structurată, tot ce se poate spune despre un element; într-adevăr, formalismul CIDOC CRM nu este considerat suficient pentru a exprima tot ce se poate spune. O bună practică impune folosirea unor câmpuri distincte pentru „a nota” diferite aspecte ale unei caracterizări. Proprietatea P3.1_are_ca_tip, asociată proprietății P3_are_notă, permite diferențierea unor note specifice, de exemplu „construcție”, „decorație” etc. Un element poate avea multe note, dar o notă este atașată unui element specific.

---

## 30. `P82_at_some_time_within` — CIDOC-CRM (data_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P82_at_some_time_within)

**English (official source)**
- Label: at some time within
- Comment: This property describes the maximum period of time within which an E52 Time-Span falls. Since Time-Spans may not have precisely known temporal extents, the CIDOC CRM supports statements about the minimum and maximum temporal extents of Time-Spans. This property allows a Time-Span’s maximum temporal extent (i.e. its outer boundary) to be assigned an E61 Time Primitive value. Time Primitives are treated by the CIDOC CRM as application or system specific date intervals, and are not further analysed. If different sources of evidence justify different maximum extents without contradicting each other, the resulting intersection of all these extents will be the best estimate. This should be taken into account for information integration.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a eu lieu durant
- Comment: Cette propriété décrit la période maximale au sein de laquelle se situe un intervalle temporel. Les intervalles temporels pouvant ne pas avoir une étendue temporelle connue avec précision, le CIDOC CRM permet de formuler des affirmations sur les étendues temporelles minimale et maximale des intervalles temporels. Cette propriété permet d'attribuer à l'étendue temporelle maximale d'un intervalle temporel (c'est-à-dire sa limite extérieure) une valeur de Primitive temporelle. Les primitives temporelles sont traitées par le CIDOC CRM comme des intervalles de dates propres à une application ou à un système, et ne font l'objet d'aucune analyse plus poussée. Si différentes sources de preuves justifient des étendues maximales différentes sans se contredire, l'intersection résultante de toutes ces étendues constituera la meilleure estimation. Il convient d'en tenir compte lors de l'intégration d'informations.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: într-un timp determinat
- Comment: Această proprietate, P82_într-un_timp_determinat, descrie perioada maximă în interiorul căreia se situează un interval temporal E52_Interval_Temporal. Deoarece intervalele temporale pot să nu aibă o întindere temporală cunoscută cu precizie, CIDOC CRM permite formularea unor afirmații privind întinderile temporale minimă și maximă ale intervalelor temporale. Această proprietate permite atribuirea unei valori de E61_Primitivă_temporală întinderii temporale maxime a unui interval temporal (adică limita sa exterioară). Primitivele temporale sunt tratate de CIDOC CRM ca intervale de date specifice unei aplicații sau unui sistem și nu sunt analizate mai departe. Dacă sursele de dovezi justifică întinderi maxime diferite, fără a se contrazice între ele, intersecția rezultată a tuturor acestor întinderi va constitui cea mai bună estimare. Acest lucru trebuie luat în considerare la integrarea informațiilor.

---

## 31. `P82a_begin_of_the_begin` — CIDOC-CRM (data_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P82a_begin_of_the_begin)

**English (official source)**
- Label: begin of the begin
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: début du début
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: începutul începutului
- Comment: *(not applicable — no English source definition for this term)*

---

## 32. `P82b_end_of_the_end` — CIDOC-CRM (data_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P82b_end_of_the_end)

**English (official source)**
- Label: end of the end
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: fin de la fin
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: sfârșitul sfârșitului
- Comment: *(not applicable — no English source definition for this term)*

---

## 33. `P90_has_value` — CIDOC-CRM (data_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P90_has_value)

**English (official source)**
- Label: has value
- Comment: This property allows an instance of E54 Dimension to be approximated by an instance of E60 Number primitive.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour valeur
- Comment: Cette propriété permet d'approximer une instance de Dimension au moyen d'une instance de la primitive Nombre.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca valoare
- Comment: Această proprietate, P90_are_ca_valoare, permite ca o instanță de E54_Dimensiune să fie aproximată printr-o instanță de E60_Primitivă_numerică.

---

## 34. `P100_was_death_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P100_was_death_of)

**English (official source)**
- Label: was death of
- Comment: This property links an instance of E69 Death to the instance of E21 Person that died.
An instance of E69 Death may involve multiple people, for example in the case of a battle or disaster.
This is not intended for use with general natural history material, only people.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a été la mort de
- Comment: Cette propriété relie une instance de Mort à l'instance de Personne décédée. Une instance de Mort peut concerner plusieurs personnes, par exemple dans le cas d'une bataille ou d'une catastrophe. Cette propriété n'est pas destinée à être utilisée avec du matériel d'histoire naturelle en général, mais seulement avec des personnes.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a cauzat moartea lui
- Comment: Această proprietate, P100_a_cauzat_moartea_lui, leagă o instanță de E69_Moarte de instanța de E21_Persoană care a decedat. O instanță de E69_Moarte poate implica mai multe persoane, de exemplu în cazul unei bătălii sau al unui dezastru. Aceasta nu este destinată utilizării cu materiale generale de istorie naturală, ci doar cu persoane.

---

## 35. `P100i_died_in` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P100i_died_in)

**English (official source)**
- Label: died in
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est mort par
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a murit în
- Comment: *(not applicable — no English source definition for this term)*

---

## 36. `P104_is_subject_to` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P104_is_subject_to)

**English (official source)**
- Label: is subject to
- Comment: This property links a particular instance of E72 Legal Object to the instances of E30 Right to which it is subject.
The Right is held by an instance of E39 Actor as described by P75 possesses (is possessed by).

**Français (reference) _(label: official, comment: working translation)_**
- Label: est soumis à
- Comment: Cette propriété relie une instance particulière d'Objet juridique aux instances de Droit auxquelles elle est soumise. Le droit est détenu par une instance d'Actant, comme le décrit la propriété possède (est possédé par).

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este supus la
- Comment: Această proprietate, P104_este_supus_la, leagă o anumită instanță de E72_Obiect_juridic care se supune instanțelor de E30_Drept. Dreptul este deținut de o instanță de E39_Actant, așa cum este descris prin proprietatea P75_posedă_(este_posedat_de).

---

## 37. `P104i_applies_to` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P104i_applies_to)

**English (official source)**
- Label: applies to
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: s’applique à
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: se aplică la
- Comment: *(not applicable — no English source definition for this term)*

---

## 38. `P106_is_composed_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P106_is_composed_of)

**English (official source)**
- Label: is composed of
- Comment: This property associates an instance of E90 Symbolic Object with a part of it that is by itself an instance of E90 Symbolic Object, such as fragments of texts or clippings from an image.
This property is transitive asymmetric.

**Français (reference) _(label: official, comment: working translation)_**
- Label: est composé de
- Comment: Cette propriété associe une instance d'Objet symbolique à une partie de celle-ci qui est elle-même une instance d'Objet symbolique, comme des fragments de texte ou des extraits d'une image. Cette propriété est transitive et asymétrique.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este compus din
- Comment: Această proprietate, P106_este_compus_din, asociază o instanță de E90_Obiect_simbolic cu o parte a acesteia care este ea însăși o instanță de E90_Obiect_simbolic, precum fragmente de text sau decupaje dintr-o imagine. Această proprietate este tranzitivă și asimetrică.

---

## 39. `P106i_forms_part_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P106i_forms_part_of)

**English (official source)**
- Label: forms part of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: fait partie de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: face parte din
- Comment: *(not applicable — no English source definition for this term)*

---

## 40. `P108_has_produced` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P108_has_produced)

**English (official source)**
- Label: has produced
- Comment: This property identifies the instance of E24 Physical Human-Made Thing that came into existence as a result of the instance of E12 Production.
The identity of an instance of E24 Physical Human-Made Thing is not defined by its matter, but by its existence as a subject of documentation. An E12 Production can result in the creation of multiple instances of E24 Physical Human-Made Thing.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a produit
- Comment: Cette propriété identifie l'instance de Chose matérielle élaborée par l'humain qui est venue à l'existence à la suite de l'instance de Production. L'identité d'une instance de Chose matérielle élaborée par l'humain n'est pas définie par sa matière, mais par son existence en tant que sujet de documentation. Une Production peut aboutir à la création de plusieurs instances de Chose matérielle élaborée par l'humain.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a produs
- Comment: Această proprietate, P108_a_produs, identifică instanța de E24_Obiect_material creat de om care a ajuns să existe ca urmare a instanței de E12_Proces_de_producție. Identitatea unei instanțe de E24_Obiect_material creat de om nu este definită de materia sa, ci de existența sa ca subiect al documentării. O instanță de E12_Proces_de_producție poate avea ca rezultat crearea mai multor instanțe de E24_Obiect_material creat de om.

---

## 41. `P108i_was_produced_by` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P108i_was_produced_by)

**English (official source)**
- Label: was produced by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: a été produit par
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost produs de
- Comment: *(not applicable — no English source definition for this term)*

---

## 42. `P127_has_broader_term` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P127_has_broader_term)

**English (official source)**
- Label: has broader term
- Comment: This property associates an instance of E55 Type with another instance of E55 Type that has a broader meaning.
It allows instances of E55 Types to be organised into hierarchies. This is the sense of “broader term generic (BTG)” as defined in ISO 25964-2:2013 (International Organization for Standardization 2013).
This property is transitive. This property is asymmetric.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour terme général
- Comment: Cette propriété associe une instance de Type à une autre instance de Type ayant une signification plus large. Elle permet d'organiser les instances de Type en hiérarchies. Il s'agit du sens de « terme générique (BTG) » tel que défini par la norme ISO 25964-2:2013 (Organisation internationale de normalisation, 2013). Cette propriété est transitive. Cette propriété est asymétrique.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are drept termen generic
- Comment: Această proprietate, P127_are_drept_termen_generic, asociază o instanță de E55_Tip cu o altă instanță de E55_Tip care are o semnificație mai largă. Ea permite organizarea instanțelor de E55_Tip în ierarhii. Acesta este sensul de „termen generic (BTG)”, așa cum este definit în ISO 25964-2:2013 (Organizația Internațională de Standardizare, 2013). Această proprietate este tranzitivă. Această proprietate este asimetrică.

---

## 43. `P127i_has_narrower_term` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P127i_has_narrower_term)

**English (official source)**
- Label: has narrower term
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: a pour terme spécifique
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca termen specific
- Comment: *(not applicable — no English source definition for this term)*

---

## 44. `P14_carried_out_by` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_carried_out_by)

**English (official source)**
- Label: carried out by
- Comment: This property describes the active participation of an instance of E39 Actor in an instance of E7 Activity.
It implies causal or legal responsibility. The P14.1 in the role of property of the property specifies the nature of an Actor’s participation.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a été effectué par
- Comment: Cette propriété décrit la participation active d'une instance d'Actant à une instance d'Activité. Elle implique une responsabilité causale ou juridique. La propriété P14.1 en tant que rôle, rattachée à cette propriété, précise la nature de la participation d'un actant.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost efectuat de
- Comment: Această proprietate, P14_a_fost_efectuat_de, descrie participarea activă a unei instanțe de E39_Actant la o instanță de E7_Activitate. Ea implică o responsabilitate cauzală sau juridică. Proprietatea P14.1_în_calitate_de, asociată acestei proprietăți, precizează natura participării unui actor.

---

## 45. `P14_has_abridger` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_abridger)

**English (official source)**
- Label: has abridger
- Comment: Subproperty of P14_carried_out_by, restricted to the role of abridging a text (MARC Relator "abr" -- http://id.loc.gov/vocabulary/relators/abr). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). For example, the instance of F28_Expression_Creation that produces the abridged English version of "Murder on the Orient Express" (as published by HarperCollins, LRMoo's own official example) has abridger the person who produced that shortened version -- a role distinct from the original author of the full text.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour abréviateur
- Comment: Sous-propriété de P14_a_été_effectué_par, restreinte au rôle d'abréviation du texte (MARC Relator "abr" -- http://id.loc.gov/vocabulary/relators/abr). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Par exemple, l'instance de F28_Expression_Creation qui produit la version abrégée en anglais de "Murder on the Orient Express" (telle que publiée par HarperCollins, exemple officiel de LRMoo) a pour abréviateur la personne qui a réalisé cette version raccourcie -- un rôle distinct de celui de l'auteur original du texte complet.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are drept abreviator
- Comment: Subproprietate a P14_a_fost_efectuat_de, restrânsă la rolul de prescurtare a unui text (MARC Relator „abr” — http://id.loc.gov/vocabulary/relators/abr). Declarată urmând metoda oficială proprie a CIDOC-CRM pentru proprietățile „.1” (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). De exemplu, instanța de F28_Creare_a_expresiei care produce versiunea engleză prescurtată/ abreviată a romanului „Murder on the Orient Express” (așa cum a fost publicată de HarperCollins, exemplul oficial al propriului LRMoo) are ca abreviator persoana care a realizat acea versiune redusă, ceea ce reprezintă un rol distinct de cel al autorului original al textului integral.

---

## 46. `P14_has_original_author` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_original_author)

**English (official source)**
- Label: has original author
- Comment: Subproperty of P14_carried_out_by, restricted to the role of author of the original text (MARC Relator "aut" -- http://id.loc.gov/vocabulary/relators/aut). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). For example, the instance of F27_Work_Creation corresponding to the conception of the novel "Le Rouge et le Noir" has original author Stendhal -- a responsibility that remains unique and is not repeated for every later Expression or Manifestation of the work.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour auteur original
- Comment: Sous-propriété de P14_carried_out_by, restreinte au rôle d'auteur du texte original (MARC Relator "aut" -- http://id.loc.gov/vocabulary/relators/aut). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Par exemple, l'instance de F27_Work_Creation qui correspond à la conception du roman "Le Rouge et le Noir" a pour auteur original Stendhal -- une responsabilité qui reste unique et ne se répète pas à chaque Expression ou Manifestation ultérieure de l'œuvre.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca autor original
- Comment: Subproprietate a P14_a_fost_efectuat_de, restrânsă la rolul de autor al textului original (MARC Relator „aut” — http://id.loc.gov/vocabulary/relators/aut). Declarată urmând metoda oficială proprie a CIDOC-CRM pentru proprietățile „.1” (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). De exemplu, instanța de F27_Crearea_Operei corespunzătoare conceperii romanului „Le Rouge et le Noir” are ca autor original pe Stendhal — o responsabilitate care rămâne unică și nu se repetă pentru fiecare F2_Expresie sau F3_Manifestare ulterioare ale lucrării.

---

## 47. `P14_has_publisher` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_publisher)

**English (official source)**
- Label: has publisher
- Comment: Subproperty of P14_carried_out_by, restricted to the role of commercial publisher/printer responsible for publishing or producing a manifestation or item (MARC Relator "pbl" -- http://id.loc.gov/vocabulary/relators/pbl, verified July 8, 2026: "A person or organization responsible for publishing, releasing, or issuing a resource."). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Distinct from P14_has_scientific_editor: this property covers the commercial/material responsibility for publishing, the other the intellectual responsibility for the text's content. Applies to F30_Manifestation_Creation and F32_Item_Production_Event. For example, the instance of F30_Manifestation_Creation that establishes the 1927 critical edition of Stendhal's "Le Rouge et le Noir" has publisher Le Divan, the Paris publishing house responsible for publication and printing -- see decisions/fr/informe-activite-editoriale-scientifique.md.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour éditeur commercial
- Comment: Sous-propriété de P14_carried_out_by, restreinte au rôle d'éditeur/imprimeur commercial responsable de la publication ou de la production d'une manifestation ou d'un exemplaire (MARC Relator "pbl" -- http://id.loc.gov/vocabulary/relators/pbl, vérifié le 8 juillet 2026 : "A person or organization responsible for publishing, releasing, or issuing a resource."). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Distincte de P14_has_scientific_editor : cette propriété couvre la responsabilité commerciale/matérielle de publication, l'autre la responsabilité intellectuelle sur le contenu du texte. S'applique à F30_Manifestation_Creation et F32_Item_Production_Event. Par exemple, l'instance de F30_Manifestation_Creation qui établit l'édition critique de 1927 du "Rouge et le Noir" de Stendhal a pour éditeur commercial Le Divan, la maison d'édition parisienne responsable de la publication et de l'impression -- voir decisions/fr/informe-activite-editoriale-scientifique.md.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are drept editor comercial
- Comment: Subproprietate a P14_a_fost_efectuat_de, restrânsă la rolul de editor/tipograf comercial responsabil de publicarea sau producerea unei manifestări sau a unui exemplar (MARC Relator „pbl” — http://id.loc.gov/vocabulary/relators/pbl, verificat la 8 iulie 2026: „A person or organization responsible for publishing, releasing, or issuing a resource.”). Declarată urmând metoda oficială proprie a CIDOC-CRM pentru proprietățile „.1” (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Distinctă de P14_are_drept_editor_științific: această proprietate acoperă responsabilitatea comercială/materială a publicării, cealaltă responsabilitatea intelectuală asupra conținutului textului. Se aplică la F30_Manifestare_creație și F32_Eveniment_producător_de_item. De exemplu, instanța de F30_Manifestare_creație care stabilește ediția critică din 1927 a romanului „Le Rouge et le Noir” de Stendhal are ca editor comercial pe „Le Divan”, editura pariziană responsabilă de publicare și tipărire — a se vedea decisions/fr/informe-activite-editoriale-scientifique.md.

---

## 48. `P14_has_scientific_editor` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_scientific_editor)

**English (official source)**
- Label: has scientific editor
- Comment: Subproperty of P14_carried_out_by, restricted to the role of scientific responsibility in editorially establishing a version of a work (revising the text, writing a preface or critical apparatus) (MARC Relator "edt" -- http://id.loc.gov/vocabulary/relators/edt, verified July 8, 2026: "A person, family, or organization contributing to a resource by revising or elucidating the content, e.g., adding an introduction, notes, or other critical matter. An editor may also prepare a resource for production, publication, or distribution."). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Applies, by domain subsumption (E7_Activity), to F30_Manifestation_Creation and to any standalone E7_Activity linked to F5_Item/D1_Digital_Object via P16_used_specific_object. For example, the instance of F30_Manifestation_Creation that establishes the 1927 critical edition of Stendhal's "Le Rouge et le Noir" has scientific editor Henri Martineau, who revised the text and wrote the preface -- distinct from the publisher (see P14_has_publisher) who was commercially and materially responsible for the same manifestation -- see decisions/fr/informe-activite-editoriale-scientifique.md.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour éditeur scientifique
- Comment: Sous-propriété de P14_carried_out_by, restreinte au rôle de responsabilité scientifique dans l'établissement éditorial d'une version d'une œuvre (révision du texte, rédaction de préface ou d'apparat critique) (MARC Relator "edt" -- http://id.loc.gov/vocabulary/relators/edt, vérifié le 8 juillet 2026 : "A person, family, or organization contributing to a resource by revising or elucidating the content, e.g., adding an introduction, notes, or other critical matter. An editor may also prepare a resource for production, publication, or distribution."). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). S'applique, par subsomption de domaine (E7_Activity), à F30_Manifestation_Creation et à toute E7_Activity autonome liée à F5_Item/D1_Digital_Object via P16_used_specific_object. Par exemple, l'instance de F30_Manifestation_Creation qui établit l'édition critique de 1927 du "Rouge et le Noir" de Stendhal a pour éditeur scientifique Henri Martineau, qui a révisé le texte et rédigé la préface -- distinct de l'éditeur commercial (voir P14_has_publisher) responsable, commercialement et matériellement, de la même manifestation -- voir decisions/fr/informe-activite-editoriale-scientifique.md.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are drept editor științific
- Comment: Subproprietate a P14_a_fost_efectuat_de, restrânsă la rolul de responsabilitate științifică în stabilirea editorială a unei versiuni a unei lucrări (revizuirea textului, redactarea unei prefețe sau a unui aparat critic) (MARC Relator „edt” — http://id.loc.gov/vocabulary/relators/edt, verificat la 8 iulie 2026: „A person, family, or organization contributing to a resource by revising or elucidating the content, e.g., adding an introduction, notes, or other critical matter. An editor may also prepare a resource for production, publication, or distribution.”). Declarată urmând metoda oficială proprie a CIDOC-CRM pentru proprietățile „.1” (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Se aplică, prin subsumare de domeniu (E7_Activitate), la F30_Manifestare_creație și la orice E7_Activitate independentă legată de F5_Exemplar/D1_Object_Digital prin P16_a_utilizat_ca_object_specific. De exemplu, instanța de F30_Manifestare_creație care stabilește ediția critică din 1927 a romanului „Le Rouge et le Noir” de Stendhal are ca editor științific pe Henri Martineau, care a revizuit textul și a redactat prefața — distinct de editorul comercial (a se vedea P14_are_drept_editor_comercial), responsabil comercial și material al aceleiași manifestări — a se vedea decisions/fr/informe-activite-editoriale-scientifique.md.

---

## 49. `P14_has_translator` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_translator)

**English (official source)**
- Label: has translator
- Comment: Subproperty of P14_carried_out_by, restricted to the role of translation (MARC Relator "trl" -- http://id.loc.gov/vocabulary/relators/trl). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). For example, the instance of F28_Expression_Creation producing the German version "Mord im Orientexpress" of an Agatha Christie novel (LRMoo's own official example) has translator the person who carried out that translation -- distinct from the original author of the English text.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour traducteur
- Comment: Sous-propriété de P14_carried_out_by, restreinte au rôle de traduction (MARC Relator "trl" -- http://id.loc.gov/vocabulary/relators/trl). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Par exemple, l'instance de F28_Expression_Creation qui produit la version allemande "Mord im Orientexpress" d'un roman d'Agatha Christie (exemple officiel de LRMoo) a pour traducteur la personne qui a réalisé cette traduction -- distincte de l'auteure originale du texte anglais.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca traducător
- Comment: Subproprietate a P14_a_fost_efectuat_de, restrânsă la rolul de traducere (MARC Relator „trl” — http://id.loc.gov/vocabulary/relators/trl). Declarată urmând metoda oficială proprie a CIDOC-CRM pentru proprietățile „.1” (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). De exemplu, instanța de F28_Creare_a_ expresiei care produce versiunea germană „Mord im Orientexpress” a unui roman de Agatha Christie (exemplul oficial al propriului LRMoo) are ca traducător persoana care a realizat acea traducere — distinctă de autorul original al textului în limba engleză.

---

## 50. `P14i_performed` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14i_performed)

**English (official source)**
- Label: performed
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: a effectué
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a efectuat
- Comment: *(not applicable — no English source definition for this term)*

---

## 51. `P150_defines_typical_parts_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P150_defines_typical_parts_of)

**English (official source)**
- Label: defines typical parts of
- Comment: This property associates an instance of E55 Type “A” with an instance of E55 Type “B”, when items of type “A” typically form part of items of type “B”, such as “car motors” and “cars”.
It allows types to be organised into hierarchies based on one type describing a typical part of another. This property is equivalent to “broader term partitive (BTP)” as defined in ISO 2788 and “broaderPartitive” in SKOS.
This property is not transitive. This property is asymmetric.

**Français (reference) _(label: official, comment: working translation)_**
- Label: définit les éléments typiques de
- Comment: Cette propriété associe une instance de Type « A » à une instance de Type « B », lorsque les éléments de type « A » constituent typiquement une partie des éléments de type « B », comme « moteurs de voiture » et « voitures ». Elle permet d'organiser les types en hiérarchies fondées sur le fait qu'un type décrit une partie typique d'un autre. Cette propriété équivaut au « terme générique partitif (BTP) » tel que défini dans la norme ISO 2788, et à « broaderPartitive » dans SKOS. Cette propriété n'est pas transitive. Cette propriété est asymétrique.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: definește părți tipice din
- Comment: Această proprietate asociază o instanță de E55_Tip „A” cu o instanță de E55_Tip „B”, atunci când elementele de tip „A” formează de regulă o parte a elementelor de tip „B”, precum „motoare de mașină” și „mașini”. Ea permite organizarea tipurilor în ierarhii bazate pe faptul că un tip descrie o parte tipică a altuia. Această proprietate este echivalentă cu „termen generic partitiv (BTP)”, așa cum este definit în ISO 2788, și cu „broaderPartitive” în SKOS. Această proprietate nu este tranzitivă. Această proprietate este asimetrică.

---

## 52. `P150i_defines_typical_wholes_for` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P150i_defines_typical_wholes_for)

**English (official source)**
- Label: defines typical wholes for
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: définit l’ensemble typique pour
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: definește întregurile tipice pentru
- Comment: *(not applicable — no English source definition for this term)*

---

## 53. `P16_used_specific_object` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P16_used_specific_object)

**English (official source)**
- Label: used specific object
- Comment: This property describes the use of material or immaterial things in a way essential to the performance or the outcome of an instance of E7 Activity.
This property typically applies to tools, instruments, moulds, raw materials and items embedded in a product. It implies that the presence of the object in question was a necessary condition for the action. For example, the activity of writing this text required the use of a computer. An immaterial thing can be used if at least one of its carriers is present. For example, the software tools on a computer.
Another example is the use of a particular name by a particular group of people over some span to identify a thing, such as a settlement. In this case, the physical carriers of this name are at least the people understanding its use.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a mobilisé l’objet spécifique
- Comment: Cette propriété décrit l'utilisation de choses matérielles ou immatérielles d'une manière essentielle à l'exécution ou au résultat d'une instance d'Activité. Cette propriété s'applique généralement aux outils, instruments, moules, matières premières et éléments incorporés à un produit. Elle implique que la présence de l'objet en question constituait une condition nécessaire à l'action. Par exemple, la rédaction de ce texte a nécessité l'utilisation d'un ordinateur. Une chose immatérielle peut être utilisée si au moins l'un de ses supports est présent, par exemple les outils logiciels sur un ordinateur. Un autre exemple est l'utilisation d'un nom particulier par un groupe de personnes donné, sur une certaine durée, pour identifier une chose, telle qu'un établissement humain. Dans ce cas, les supports physiques de ce nom sont à tout le moins les personnes qui en comprennent l'usage.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a utilizat ca obiect specific
- Comment: Această proprietate descrie folosirea unor lucruri materiale sau imateriale într-un mod esențial pentru desfășurarea sau rezultatul unei instanțe de E7_Activitate. Această proprietate se aplică de regulă uneltelor, instrumentelor, matrițelor, materiilor prime și elementelor încorporate într-un produs. Ea implică faptul că prezența obiectului respectiv a fost o condiție necesară pentru acțiune. De exemplu, activitatea de redactare a acestui text a necesitat folosirea unui calculator. Un lucru imaterial poate fi folosit dacă cel puțin unul dintre suporturile sale este prezent. De exemplu, instrumentele software de pe un calculator. Un alt exemplu este folosirea unui anumit nume de către un anumit grup de persoane, pe parcursul unei anumite perioade, pentru a identifica un lucru, precum o așezare. În acest caz, suporturile fizice ale acestui nume sunt cel puțin persoanele care înțeleg folosirea lui.

---

## 54. `P16i_was_used_for` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P16i_was_used_for)

**English (official source)**
- Label: was used for
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: a été mobilisé pour
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost utilizat pentru
- Comment: *(not applicable — no English source definition for this term)*

---

## 55. `P1_is_identified_by` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P1_is_identified_by)

**English (official source)**
- Label: is identified by
- Comment: This property describes the naming or identification of any real-world item by a name or any other identifier.
This property is intended for identifiers in general use, which form part of the world the model intends to describe, and not merely for internal database identifiers which are specific to a technical system, unless these latter also have a more general use outside the technical context. This property includes in particular identification by mathematical expressions such as coordinate systems used for the identification of instances of E53 Place. The property does not reveal anything about when, where and by whom this identifier was used. A more detailed representation can be made using the fully developed (i.e. indirect) path through E15 Identifier Assignment.
This property is a shortcut for the path from E1 CRM Entity through P140i was attributed by, E15 Identifier Assignment, P37 assigned to E42 Identifier.
It is also a shortcut for the path from E1 CRM Entity through P1 is identified by, E41 Appellation, P139 has alternative form to E41 Appellation.

**Français (reference) _(label: official, comment: working translation)_**
- Label: est identifié par
- Comment: Cette propriété décrit le fait de nommer ou d'identifier tout élément du monde réel au moyen d'un nom ou de tout autre identifiant. Cette propriété est destinée aux identifiants d'usage général, qui font partie du monde que le modèle entend décrire, et non simplement aux identifiants internes de base de données propres à un système technique, sauf si ces derniers ont également un usage plus général en dehors du contexte technique. Cette propriété englobe en particulier l'identification au moyen d'expressions mathématiques, telles que les systèmes de coordonnées utilisés pour identifier des instances de Lieu. Cette propriété ne révèle rien quant au moment, au lieu, ni à la personne ayant utilisé cet identifiant. Une représentation plus détaillée peut être obtenue au moyen du chemin pleinement développé (c'est-à-dire indirect) passant par E15 Attribution d'identifiant. Cette propriété constitue un raccourci pour le chemin allant d'Entité CRM, via a été attribué par, E15 Attribution d'identifiant, a été attribué à, jusqu'à Identifiant. Elle constitue également un raccourci pour le chemin allant d'Entité CRM, via est identifié par, Appellation, a pour forme alternative, jusqu'à Appellation.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este identificat prin
- Comment: Această proprietate descrie denumirea sau identificarea oricărui element din lumea reală printr-un nume sau prin orice alt identificator. Această proprietate este destinată identificatorilor de uz general, care fac parte din lumea pe care modelul intenționează să o descrie, și nu doar identificatorilor interni de bază de date specifici unui sistem tehnic, cu excepția cazului în care aceștia din urmă au de asemenea o utilizare mai generală în afara contextului tehnic. Această proprietate include în special identificarea prin expresii matematice, precum sistemele de coordonate folosite pentru identificarea instanțelor de E53_Loc. Proprietatea nu dezvăluie nimic despre momentul, locul sau persoana care a folosit acest identificator. O reprezentare mai detaliată poate fi realizată folosind traseul complet dezvoltat (adică indirect) prin E15_Atribuire_de_identificator. Această proprietate este o prescurtare pentru traseul de la E1_Entitate_CRM, prin P140i_a_fost_atribuit_de, la E15_Atribuire_de_identificator, și prin P37_atribuit_la, la E42_Identificator. Este de asemenea o prescurtare pentru traseul de la E1_Entitate_CRM, prin P1_este_identificat_prin, la E41_Denumire, și prin P139_are_drept_formă_alternativă, la E41_Denumire.

---

## 56. `P1i_identifies` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P1i_identifies)

**English (official source)**
- Label: identifies
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: identifie
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: identifică
- Comment: *(not applicable — no English source definition for this term)*

---

## 57. `P21_had_general_purpose` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P21_had_general_purpose)

**English (official source)**
- Label: had general purpose
- Comment: This property describes an intentional relationship between an instance of E7 Activity and some general goal or purpose, described as an instance of E55 Type.
This may involve activities intended as preparation for some type of activity or event. P21 had general purpose (was purpose of) differs from P20 had specific purpose (was purpose of in that no specific event is implied as the purpose.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a eu pour finalité générale
- Comment: Cette propriété décrit une relation intentionnelle entre une instance d'Activité et un but ou une finalité générale, décrite comme une instance de Type. Cela peut concerner des activités conçues comme la préparation d'un certain type d'activité ou d'événement. A eu pour finalité générale (a été la finalité de) se distingue de a eu pour finalité spécifique (a été la finalité de) en ce qu'aucun événement spécifique n'est impliqué en tant que finalité.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a avut ca scop general
- Comment: Această proprietate descrie o relație intențională între o instanță de E7_Activitate și un anumit scop sau obiectiv general, descris ca o instanță de E55_Tip. Aceasta poate implica activități concepute ca pregătire pentru un anumit tip de activitate sau eveniment. P21_a_avut_ca_scop_general (a fost scopul lui) diferă de P20_a_avut_ca_scop_specific (a fost scopul lui) prin faptul că niciun eveniment specific nu este presupus drept scop.

---

## 58. `P21i_was_purpose_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P21i_was_purpose_of)

**English (official source)**
- Label: was purpose of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: a été la finalité de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost în scopul de
- Comment: *(not applicable — no English source definition for this term)*

---

## 59. `P2_has_type` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P2_has_type)

**English (official source)**
- Label: has type
- Comment: This property allows sub-typing of CIDOC CRM entities –a form of specialisation – through the use of a terminological hierarchy, or thesaurus.
The CIDOC CRM is intended to focus on the high-level entities and relationships needed to describe data structures. Consequently, it does not specialise entities any further than is required for this immediate purpose. However, entities in the isA hierarchy of the CIDOC CRM may by specialised into any number of sub-entities, which can be defined in the E55 Type hierarchy. E41 Appellation, for example, may be specialised into “e-mail address”, “telephone number”, “post office box”, “URL”, etc., none of which figures explicitly in the CIDOC CRM class hierarchy. A comprehensive explanation about refining CIDOC CRM concepts by E55 Type is given in the section “About Types” in the section on “Specific Modelling Constructs” of this document.
This property is a shortcut for the path from E1 CRM Entity through P41i was classified by, E17 Type Assignment, P42 assigned to E55 Type.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour type
- Comment: Cette propriété permet la sous-typisation des entités du CIDOC CRM — une forme de spécialisation — au moyen d'une hiérarchie terminologique, ou thésaurus. Le CIDOC CRM vise à se concentrer sur les entités et les relations de haut niveau nécessaires pour décrire des structures de données. Il ne spécialise donc pas davantage les entités que ce qui est requis à cette fin immédiate. Cependant, les entités de la hiérarchie isA du CIDOC CRM peuvent être spécialisées en un nombre quelconque de sous-entités, qui peuvent être définies dans la hiérarchie de Type. Appellation, par exemple, peut être spécialisée en « adresse électronique », « numéro de téléphone », « boîte postale », « URL », etc., dont aucune ne figure explicitement dans la hiérarchie de classes du CIDOC CRM. Une explication complète sur l'affinement des concepts du CIDOC CRM au moyen de Type est donnée dans la section « À propos des types » de la partie « Constructions de modélisation spécifiques » du présent document. Cette propriété constitue un raccourci pour le chemin allant d'Entité CRM, via a été classé par, E17 Attribution de type, a été attribué à, jusqu'à Type.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are drept tip
- Comment: Această proprietate permite sub-tipizarea entităților CIDOC CRM — o formă de specializare — prin folosirea unei ierarhii terminologice, sau a unui tezaur. CIDOC CRM își propune să se concentreze pe entitățile și relațiile de nivel înalt necesare pentru a descrie structuri de date. În consecință, nu specializează entitățile mai mult decât este necesar pentru acest scop imediat. Totuși, entitățile din ierarhia isA a CIDOC CRM pot fi specializate într-un număr oarecare de subentități, care pot fi definite în ierarhia de E55_Tip. E41_Denumire, de exemplu, poate fi specializat în „adresă de e-mail”, „număr de telefon”, „căsuță poștală”, „URL” etc., niciuna dintre acestea nefiind prezentă explicit în ierarhia de clase a CIDOC CRM. O explicație cuprinzătoare privind rafinarea conceptelor CIDOC CRM prin E55_Tip este oferită în secțiunea „Despre tipuri” din secțiunea „Construcții specifice de modelare” a acestui document. Această proprietate este o prescurtare pentru traseul de la E1_Entitate_CRM, prin P41i_a_fost_clasificat_de, la E17_Atribuire_de_tip, și prin P42_atribuit_la, la E55_Tip.

---

## 60. `P2i_is_type_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P2i_is_type_of)

**English (official source)**
- Label: is type of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est le type de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este tipul pentru
- Comment: *(not applicable — no English source definition for this term)*

---

## 61. `P43_has_dimension` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P43_has_dimension)

**English (official source)**
- Label: has dimension
- Comment: This property records an instance of E54 Dimension of some instance of E70 Thing.
In the case that the recorded property is a result of a measurement of an instance of E18 Physical Thing, this property is a shortcut of the more fully developed path from E18 Physical Thing through P39i was measured by, E16 Measurement, P40 observed dimension to E54 Dimension.
It offers no information about how and when an E54 Dimension was established, nor by whom. Knowledge about an instance of E54 Dimension need not be the result of a measurement; it may be the result of evaluating data or other information, which should be documented as an instance of E13 Attribute Assignment.
An instance of E54 Dimension is specific to an instance of E70 Thing.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour dimension
- Comment: Cette propriété enregistre une instance de Dimension d'une instance de Cosa. Lorsque la propriété enregistrée résulte d'une mesure d'une instance de Chose matérielle, cette propriété constitue un raccourci du chemin plus développé allant de Chose matérielle, via a été mesuré par, E16 Mesure, dimension observée, jusqu'à Dimension. Elle ne fournit aucune information sur la manière dont une instance de Dimension a été établie, ni sur le moment ni sur la personne qui l'a établie. La connaissance d'une instance de Dimension ne résulte pas nécessairement d'une mesure ; elle peut résulter de l'évaluation de données ou d'autres informations, ce qui doit être documenté comme une instance d'E13 Attribution d'attribut. Une instance de Dimension est spécifique à une instance de Cosa.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca dimensiune
- Comment: Această proprietate înregistrează o instanță de E54_Dimensiune a unei anumite instanțe de E70_Lucru. În cazul în care proprietatea înregistrată este rezultatul unei măsurători a unei instanțe de E18_Lucru_material, această proprietate este o prescurtare a traseului mai dezvoltat de la E18_Lucru_material, prin P39i_a_fost_măsurat_prin, la E16_Măsurătoare, și prin P40_dimensiune_observată, la E54_Dimensiune. Ea nu oferă nicio informație despre modul și momentul în care a fost stabilită o instanță de E54_Dimensiune, nici despre cine a stabilit-o. Cunoașterea unei instanțe de E54_Dimensiune nu trebuie neapărat să fie rezultatul unei măsurători; poate fi rezultatul evaluării unor date sau a altor informații, ceea ce trebuie documentat ca o instanță de E13_Atribuire_de_atribut. O instanță de E54_Dimensiune este specifică unei instanțe de E70_Lucru.

---

## 62. `P43i_is_dimension_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P43i_is_dimension_of)

**English (official source)**
- Label: is dimension of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est la dimension de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este dimensiune a
- Comment: *(not applicable — no English source definition for this term)*

---

## 63. `P44_has_condition` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P44_has_condition)

**English (official source)**
- Label: has condition
- Comment: This property records an E3 Condition State for some E18 Physical Thing.
This property is a shortcut of the more fully developed path from E18 Physical Thing through P34i was assessed by, E14 Condition Assessment, P35 has identified to E3 Condition State. It offers no information about how and when the E3 Condition State was established, nor by whom.
An instance of E3 Condition State is specific to an instance of E18 Physical Thing.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour état matériel
- Comment: Cette propriété enregistre un État matériel pour une Chose matérielle donnée. Cette propriété constitue un raccourci du chemin plus développé allant de Chose matérielle, via a été évalué par, E14 Évaluation d'état, a identifié, jusqu'à État matériel. Elle ne fournit aucune information sur la manière dont l'État matériel a été établi, ni sur le moment, ni sur la personne qui l'a établi. Une instance d'État matériel est spécifique à une instance de Chose matérielle.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca stare materială
- Comment: Această proprietate înregistrează o E3_Stare_materială pentru o anumită instanță de E18_Lucru_material. Această proprietate este o prescurtare a traseului mai dezvoltat de la E18_Lucru_material, prin P34i_a_fost_evaluat_prin, la E14_Evaluare_a_stării, sau prin P35_a_identificat_drept, la E3_Stare_materială. Ea nu oferă nicio informație despre modul și momentul în care a fost stabilită E3_Stare_materială, nici despre cine a stabilit-o. O instanță de E3_Stare_materială este specifică unei instanțe de E18_Lucru_material.

---

## 64. `P44i_is_condition_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P44i_is_condition_of)

**English (official source)**
- Label: is condition of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est l'état matériel de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are drept stare materială
- Comment: *(not applicable — no English source definition for this term)*

---

## 65. `P45_consists_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P45_consists_of)

**English (official source)**
- Label: consists of
- Comment: This property identifies the instances of E57 Materials of which an instance of E18 Physical Thing is composed.
All physical things consist of physical materials. P45 consists of (is incorporated in) allows the different materials to be recorded. P45 consists of (is incorporated in) refers here to observed material as opposed to the consumed raw material.
A material, such as a theoretical alloy, may not have any physical instances.

**Français (reference) _(label: official, comment: working translation)_**
- Label: comprend
- Comment: Cette propriété identifie les instances de Matériau dont est composée une instance de Chose matérielle. Toutes les choses matérielles sont constituées de matériaux physiques. Consiste en (est incorporé dans) permet d'enregistrer les différents matériaux. Consiste en (est incorporé dans) désigne ici le matériau observé, par opposition à la matière première consommée. Un matériau, tel un alliage théorique, peut ne posséder aucune instance physique.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: constă din
- Comment: Această proprietate identifică instanțele de E57_Material din care este alcătuită o instanță de E18_Lucru_material. Toate obiectele materiale sunt alcătuite din materiale fizice. P45_constă_din (este încorporat în) permite înregistrarea diferitelor materiale. P45_constă_din (este încorporat în) se referă aici la materialul observat, spre deosebire de materia primă consumată. Un material, precum un aliaj teoretic, poate să nu aibă nicio instanță fizică.

---

## 66. `P45i_is_incorporated_in` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P45i_is_incorporated_in)

**English (official source)**
- Label: is incorporated in
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est inclus dans
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este încorporat în
- Comment: *(not applicable — no English source definition for this term)*

---

## 67. `P46_is_composed_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P46_is_composed_of)

**English (official source)**
- Label: is composed of
- Comment: This property associates an instance of E18 Physical Thing with another instance of Physical Thing that forms part of it. The spatial extent of the composing part is included in the spatial extent of the whole.
Component elements, since they are themselves instances of E18 Physical Thing, may be further analysed into sub-components, thereby creating a hierarchy of part decomposition. An instance of E18 Physical Thing may be shared between multiple wholes, for example two buildings may share a common wall. This property does not specify when and for how long a component element resided in the respective whole. If a component is not part of a whole from the beginning of existence or until the end of existence of the whole, the classes E79 Part Addition and E90 Part Removal can be used to document when a component became part of a particular whole and/or when it stopped being a part of it. For the time-span of being part of the respective whole, the component is completely contained in the place the whole occupies.
This property is intended to describe specific components that are individually documented, rather than general aspects. Overall descriptions of the structure of an instance of E18 Physical Thing are captured by the P3 has note property.
The instances of E57 Material of which an instance of E18 Physical Thing is composed should be documented using P45 consists of (is incorporated in).
This property is transitive and asymmetric.

**Français (reference) _(label: official, comment: working translation)_**
- Label: est composé de
- Comment: Cette propriété associe une instance de Chose matérielle à une autre instance de Chose matérielle qui en fait partie. L'étendue spatiale de la partie composante est incluse dans l'étendue spatiale du tout. Les éléments constitutifs, étant eux-mêmes des instances de Chose matérielle, peuvent à leur tour être analysés en sous-composants, créant ainsi une hiérarchie de décomposition en parties. Une instance de Chose matérielle peut être partagée entre plusieurs touts : par exemple, deux bâtiments peuvent partager un mur commun. Cette propriété ne précise pas quand ni pendant combien de temps un élément composant a résidé dans le tout concerné. Si un composant ne fait pas partie d'un tout depuis le début de l'existence de ce dernier, ou jusqu'à sa fin, les classes E79 Ajout de partie et E90 Retrait de partie peuvent être utilisées pour documenter le moment où un composant est devenu partie d'un tout particulier et/ou celui où il a cessé d'en faire partie. Pendant l'intervalle de temps où il fait partie du tout concerné, le composant est entièrement contenu dans l'espace occupé par ce tout. Cette propriété est destinée à décrire des composants spécifiques documentés individuellement, plutôt que des aspects généraux. Les descriptions d'ensemble de la structure d'une instance de Chose matérielle sont saisies au moyen de la propriété a pour note. Les instances de Matériau dont est composée une instance de Chose matérielle doivent être documentées au moyen de la propriété consiste en (est incorporé dans). Cette propriété est transitive et asymétrique.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este compus din
- Comment: Această proprietate asociază o instanță de E18_Lucru_material cu o altă instanță de E18_Lucru_material care face parte din aceasta. Întinderea spațială a părții componente este inclusă în întinderea spațială a întregului. Elementele componente, fiind ele însele instanțe de E18_Lucru_material, pot fi la rândul lor analizate în subcomponente, creând astfel o ierarhie de descompunere în părți. O instanță de E18_Lucru_material poate fi împărțită între mai multe întreguri: de exemplu, două clădiri pot avea în comun un perete. Această proprietate nu precizează când și pentru cât timp un element component a făcut parte în întregul respectiv. Dacă o componentă nu face parte dintr-un întreg de la începutul existenței acestuia, sau până la sfârșitul ei, clasele E79_Adăugare_de_parte și E90_Îndepărtare_de_parte pot fi folosite pentru a documenta momentul în care o componentă a devenit parte a unui anumit întreg și/sau momentul în care a încetat să mai facă parte din acesta. Pe durata în care face parte din întregul respectiv, componenta este complet conținută în spațiul pe care îl ocupă întregul. Această proprietate este destinată să descrie componente specifice, documentate individual, mai degrabă decât aspecte generale. Descrierile de ansamblu ale structurii unei instanțe de E18_Lucru_material sunt surprinse prin proprietatea P3_are_drept_notă. Instanțele de E57_Material din care este alcătuită o instanță de E18_Lucru_material trebuie documentate prin proprietatea P45_constă_din (este încorporat în). Această proprietate este tranzitivă și asimetrică.

---

## 68. `P46i_forms_part_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P46i_forms_part_of)

**English (official source)**
- Label: forms part of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: fait partie de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: face parte din
- Comment: *(not applicable — no English source definition for this term)*

---

## 69. `P4_has_time-span` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P4_has_time-span)

**English (official source)**
- Label: has time-span
- Comment: This property associates an instance of E2 Temporal Entity with the instance of E52 Time-Span during which it was on-going. The associated instance of E52 Time-Span is understood as the real time-span during which the phenomena making up the temporal entity instance were active. More than one instance of E2 Temporal Entity may share a common instance of E52 Time-Span only if they come into being and end being due to identical declarations or events.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour intervalle temporel
- Comment: Cette propriété associe une instance d'Entité temporelle à l'instance d'Intervalle temporel pendant laquelle elle s'est déroulée. L'instance d'Intervalle temporel associée est comprise comme l'intervalle de temps réel durant lequel les phénomènes constituant l'instance d'entité temporelle étaient actifs. Plusieurs instances d'Entité temporelle ne peuvent partager une même instance d'Intervalle temporel que si elles commencent et cessent d'exister en raison de déclarations ou d'événements identiques.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca interval temporal
- Comment: Această proprietate asociază o instanță de E2_Entitate_temporală cu instanța de E52_Interval_temporal pe parcursul căreia aceasta s-a desfășurat. Instanța de E52_Interval_temporal asociată este înțeleasă ca intervalul de timp real în care fenomenele care alcătuiesc instanța de entitate temporală au fost active. Mai multe instanțe de E2_Entitate_temporală pot avea în comun aceeași instanță de E52_Interval_temporal doar dacă apar și încetează să existe din cauza unor declarații sau evenimente identice.

---

## 70. `P4i_is_time-span_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P4i_is_time-span_of)

**English (official source)**
- Label: is time-span of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est l’intervalle temporel de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este intervalul temporal al
- Comment: *(not applicable — no English source definition for this term)*

---

## 71. `P54_has_current_permanent_location` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P54_has_current_permanent_location)

**English (official source)**
- Label: has current permanent location
- Comment: This property records the foreseen permanent location of an instance of E19 Physical Object at the time of validity of the record or database containing the statement that uses this property.
P54 has current permanent location (is current permanent location of) is similar to P55 has current location (currently holds). However, it indicates the E53 Place currently reserved for an object, such as the permanent storage location or a permanent exhibit location. The object may be temporarily removed from the permanent location, for example when used in temporary exhibitions or loaned to another institution. The object may never actually be located at its permanent location.

**Français (reference) _(label: official, comment: official)_**
- Label: a actuellement pour localisation fixe
- Comment: Note CAO_CRM (2026-07-06) : le domaine officiel de cette propriete est E19_Physical_Object (absent de ce module) ; il a ete restreint ici a E22_Human-Made_Object, l'unique usage reel verifie dans CAO_CRM (voir decisions/fr/problemes-et-solutions.md, Probleme 3). Le commentaire officiel ci-dessus, herite du fichier vendorise, mentionne encore 'E19 Physical Object' par souci de fidelite au texte source -- c'est le rdfs:domain reel de cette declaration, pas ce commentaire, qui fait foi.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are în prezent ca locație permanentă
- Comment: Această proprietate înregistrează locația permanentă prevăzută a unei instanțe de E19_Obiect_fizic la momentul valabilității înregistrării sau bazei de date care conține afirmația ce folosește această proprietate. P54_are_în_prezent_ca_locație_permanentă (este locația permanentă actuală a) este similară cu P55_are_în_prezent_ca_locație (deține în prezent locația). Totuși, ea indică E53_Locul, rezervat în prezent pentru un obiect, precum locul de depozitare permanentă sau un loc de expunere permanentă. Obiectul poate fi retras temporar din locația permanentă, de exemplu atunci când este folosit în expoziții temporare sau împrumutat unei alte instituții. Este posibil ca obiectul să nu se afle niciodată efectiv la locația sa permanentă.

---

## 72. `P54i_is_current_permanent_location_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P54i_is_current_permanent_location_of)

**English (official source)**
- Label: is current permanent location of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est actuellement la location fixe de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este locația permanentă actuală a
- Comment: *(not applicable — no English source definition for this term)*

---

## 73. `P55_has_current_location` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P55_has_current_location)

**English (official source)**
- Label: has current location
- Comment: This property records the location of an instance of E19 Physical Object at the time of validity of the record or database containing the statement that uses this property.
This property is a specialisation of P53 has former or current location (is former or current location of). It indicates that the instance of E53 Place associated with the instance of E19 Physical Object is the current location of the object. The property does not allow any indication of how long the object has been at the current location.
This property is a shortcut. A more detailed representation can make use of the fully developed (i.e., indirect) path from E19 Physical Object, through, P25i moved by, E9 Move, P26 moved to to E53 Place if and only if this Move is the most recent.

**Français (reference) _(label: official, comment: official)_**
- Label: a actuellement pour localisation
- Comment: Note CAO_CRM (2026-07-06) : meme restriction de domaine que P54_has_current_permanent_location, pour la meme raison -- voir decisions/fr/problemes-et-solutions.md, Probleme 3.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are în prezent ca locație
- Comment: Această proprietate înregistrează locația unei instanțe de E19_Obiect_fizic la momentul în care sunt considerate valabile înregistrarea sau baza de date care conține afirmația ce folosește această proprietate. Această proprietate este o specializare a P53_a_avut_ca_locație anterioară_sau_actuală (a fost locația anterioară sau actuală a). Ea indică faptul că instanța de E53_Loc asociată instanței de E19_Obiect_fizic rezultă în locația actuală a obiectului. Proprietatea nu permite indicarea perioadei de timp în care obiectul s-a aflat la locația actuală. Această proprietate este o prescurtare. O reprezentare mai detaliată poate folosi traseul complet dezvoltat (adică indirect) de la E19_Obiect_fizic, utilizând proprietatea P25i_mutat_de, la E9_Mutare, sau trecând prin proprietatea P26_mutat_la, spre E53_Loc, dacă și numai dacă această E9_Mutare este cea mai recentă.

---

## 74. `P55i_currently_holds` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P55i_currently_holds)

**English (official source)**
- Label: currently holds
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est actuellement la localisation de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este în prezent localizarea a
- Comment: *(not applicable — no English source definition for this term)*

---

## 75. `P67_refers_to` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P67_refers_to)

**English (official source)**
- Label: refers to
- Comment: This property documents that an instance of E89 Propositional Object makes a statement about an instance of E1 CRM Entity. P67 refers to (is referred to by) has the P67.1 has type link to an instance of E55 Type. This is intended to allow a more detailed description of the type of reference. This differs from P129 is about (is subject of), which describes the primary subject or subjects of the instance of E89 Propositional Object.

**Français (reference) _(label: official, comment: working translation)_**
- Label: renvoie à
- Comment: Cette propriété documente le fait qu'une instance d'Objet propositionnel formule une affirmation à propos d'une instance d'Entité CRM. Renvoie à (fait l'objet d'un renvoi de) possède le lien P67.1 a pour type vers une instance de Type. Ce lien est destiné à permettre une description plus détaillée du type de renvoi. Cela diffère de a pour sujet (est le sujet de), qui décrit le ou les sujets principaux de l'instance d'Objet propositionnel.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: se referă la
- Comment: Această proprietate documentează faptul că o instanță de E89_Obiect_propozițional formulează o afirmație despre o instanță de E1_Entitate_CRM. P67_se_referă_la (este menționat de) face legătura cu P67.1_are_ca_tip către o instanță de E55 Tip. Aceasta este menită să permită o descriere mai detaliată a tipului de referință. Acest lucru diferă de P129_tratează_despre (este subiectul lui), care descrie subiectul sau subiectele principale ale instanței de E89_Obiect_propozițional.

---

## 76. `P67i_is_referred_to_by` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P67i_is_referred_to_by)

**English (official source)**
- Label: is referred to by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: fait l'objet d'un renvoi par
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este menționat de
- Comment: *(not applicable — no English source definition for this term)*

---

## 77. `P72_has_language` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P72_has_language)

**English (official source)**
- Label: has language
- Comment: This property associates an instance(s) of E33 Linguistic Object with an instance of E56 Language in which it is, at least partially, expressed.
Linguistic Objects are composed in one or more human languages. This property allows these languages to be documented.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour langue
- Comment: Cette propriété associe une ou plusieurs instances d'Objet linguistique à une instance de Langue dans laquelle elles sont, au moins partiellement, exprimées. Les objets linguistiques sont composés dans une ou plusieurs langues humaines. Cette propriété permet de documenter ces langues.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca limbă
- Comment: Această proprietate asociază una sau mai multe instanțe de E33_Obiect_lingvistic cu o instanță de E56_Limbă în care acestea sunt exprimate, cel puțin parțial. Obiectele lingvistice sunt alcătuite în una sau mai multe limbi umane. Această proprietate permite documentarea acestor limbi.

---

## 78. `P72i_is_language_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P72i_is_language_of)

**English (official source)**
- Label: is language of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est la langue de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este limba lui
- Comment: *(not applicable — no English source definition for this term)*

---

## 79. `P7_took_place_at` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P7_took_place_at)

**English (official source)**
- Label: took place at
- Comment: This property describes the spatial location of an instance of E4 Period.
The related instance of E53 Place should be seen as a wider approximation of the geometric area within which the phenomena that characterise the period in question occurred, see below. P7 took place at (witnessed) does not convey any meaning other than spatial positioning (frequently on the surface of the earth). For example, the period “Révolution française” can be said to have taken place in “France in 1789”; the “Victorian” period may be said to have taken place in “Britain from 1837-1901” and its colonies, as well as other parts of Europe and North America. An instance of E4 Period can take place at multiple non-contiguous, non-overlapping locations.
Any place where something happened includes the spatial projection of the happening given in the same geometric reference system. For instance, HMS Victory, as place of Lord Nelson's dying, includes the location of his body relative to the hull of HMS Victory at his time of death as the most precise location of his death. By the definition of P161 has spatial projection, an instance of E4 Period takes place on all its spatial projections to respective reference systems, that is, instances of E53 Place. Therefore, this property implies the more fully developed path from E4 Period through P161 has spatial projection, E53 Place, P89 falls within to E53 Place, where both places are defined in the same geometric reference system. The relation between an instance of E53 Place and its reference system can conveniently be documented via the property P157 is at rest relative to (provides reference space for).
Something that has happened at a given place can also be considered to have happened at a smaller place within it: for example, it is reasonable to say Caesar’s murder took place in Rome, but also on the Forum Romanum, and more precisely in the Curia. It is characteristic for different historical sources to use varying precision in such statements, without being in contradiction with each other. This may be due to lack of knowledge or to the relevance of the precision for the purpose of the statement. In information integration, the more precise statement improves the overall knowledge.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a eu lieu dans
- Comment: Cette propriété décrit la localisation spatiale d'une instance de Période. L'instance de Lieu associée doit être comprise comme une approximation plus large de la zone géométrique au sein de laquelle se sont produits les phénomènes caractérisant la période concernée, voir ci-dessous. A eu lieu dans (a été témoin de) ne véhicule aucune signification autre qu'un positionnement spatial (fréquemment à la surface de la terre). Par exemple, on peut dire que la période « Révolution française » a eu lieu en « France en 1789 » ; on peut dire que la période « victorienne » a eu lieu en « Grande-Bretagne de 1837 à 1901 » et dans ses colonies, ainsi que dans d'autres parties de l'Europe et de l'Amérique du Nord. Une instance de Période peut avoir eu lieu en plusieurs endroits non contigus et non chevauchants. Tout lieu où quelque chose s'est produit inclut la projection spatiale de cet événement donnée dans le même système de référence géométrique. Par exemple, le H.M.S. Victory, en tant que lieu de la mort de Lord Nelson, inclut la position de son corps par rapport à la coque du H.M.S. Victory au moment de sa mort, comme lieu le plus précis de son décès. Par définition de a pour projection spatiale, une instance de Période a lieu sur l'ensemble de ses projections spatiales vers les systèmes de référence respectifs, c'est-à-dire des instances de Lieu. Cette propriété implique donc le chemin plus développé allant de Période, via a pour projection spatiale, Lieu, s'insère dans, jusqu'à Lieu, où les deux lieux sont définis dans le même système de référence géométrique. La relation entre une instance de Lieu et son système de référence peut commodément être documentée au moyen de la propriété est au repos par rapport à (fournit l'espace de référence de). Ce qui s'est produit en un lieu donné peut également être considéré comme s'étant produit dans un lieu plus restreint inclus en son sein : par exemple, il est raisonnable de dire que le meurtre de César a eu lieu à Rome, mais aussi sur le Forum Romain, et plus précisément dans la Curie. Il est caractéristique que différentes sources historiques emploient des degrés de précision variables dans de telles affirmations, sans pour autant se contredire. Cela peut tenir à un manque de connaissance ou à la pertinence de la précision au regard de l'objet de l'affirmation. Dans l'intégration d'informations, l'affirmation la plus précise enrichit la connaissance d'ensemble.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: s-a petrecut la
- Comment: Această proprietate descrie locația spațială a unei instanțe de E4_Perioadă. Instanța de E53_Loc asociată trebuie înțeleasă ca o aproximare mai largă a zonei geometrice în interiorul căreia s-au produs fenomenele care caracterizează perioada respectivă, a se vedea mai jos. P7_s-a_petrecut_la (a fost martor al) nu vehiculează altceva decât poziționarea spațială (adesea pe suprafața pământului). De exemplu, se poate spune că perioada „Revoluția franceză” s-a petrecut în „Franța în 1789”; se poate spune că perioada „victoriană” s-a petrecut în „Marea Britanie între 1837 și 1901” și în coloniile sale, precum și în alte părți ale Europei și ale Americii de Nord. O instanță de E4_Perioadă se poate petrece în mai multe locuri necontigue și fără suprapunere. Orice loc în care s-a produs ceva include proiecția spațială a acelui eveniment, dată în același sistem de referință geometric. De exemplu, H.M.S. Victory, ca loc al morții lordului Nelson, include poziția corpului său față de coca vasului H.M.S. Victory la momentul morții sale, ca fiind cel mai precis loc al decesului său. Cu ajutorul proprietății P161_are_ca_proiecție_spațială, o instanță de E4_Perioadă se petrece în toate proiecțiile sale spațiale din sistemele de referință respective, adică instanțe de E53_Loc. Prin urmare, această proprietate implică traseul mai dezvoltat de la E4_Perioadă, prin proprietatea P161_are_proiecție_spațială, la E53_Loc, sau prin proprietatea P89_se_încadrează_în, la entitatea E53_Loc, unde ambele locuri sunt definite în același sistem de referință geometric. Relația dintre o instanță de E53_Loc și sistemul său de referință poate fi documentată convenabil prin proprietatea P157_este_în_repaus_relativ_la (oferă spațiul de referință pentru). Ceva ce s-a petrecut într-un anumit loc poate fi de asemenea considerat că s-a petrecut într-un loc mai mic aflat în interiorul acestuia: de exemplu, este rezonabil să se spună că asasinarea lui Cezar a avut loc la Roma, dar și în Forumul Roman, și, mai precis, în Curie. Este caracteristic ca surse istorice diferite să folosească precizii variabile în asemenea afirmații, fără a se contrazice reciproc. Acest lucru se poate datora lipsei de cunoștințe sau a relevanței preciziei în îndeplinirea scopului comunicării. În integrarea informațiilor, afirmația mai precisă îmbogățește cunoașterea de ansamblu.

---

## 80. `P7i_witnessed` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P7i_witnessed)

**English (official source)**
- Label: witnessed
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: a été témoin de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost martor al
- Comment: *(not applicable — no English source definition for this term)*

---

## 81. `P86_falls_within` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P86_falls_within)

**English (official source)**
- Label: falls within
- Comment: This property describes the inclusion relationship between two instances of E52 Time-Span.
This property supports the notion that the temporal extent of an instance of E52 Time-Span falls within the temporal extent of another instance of E52 Time-Span. It addresses temporal containment only, and no contextual link between the two instances of E52 Time-Span is implied. This property is transitive and reflexive.

**Français (reference) _(label: official, comment: working translation)_**
- Label: s’insère dans
- Comment: Cette propriété décrit la relation d'inclusion entre deux instances d'Intervalle temporel. Elle exprime l'idée que l'étendue temporelle d'une instance d'Intervalle temporel s'insère dans l'étendue temporelle d'une autre instance d'Intervalle temporel. Elle ne traite que de l'inclusion temporelle, sans impliquer aucun lien contextuel entre les deux instances d'Intervalle temporel. Cette propriété est transitive et réflexive.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: se încadrează în
- Comment: Această proprietate descrie relația de includere dintre două instanțe de E52_Interval_temporal. Ea susține ideea că întinderea temporală a unei instanțe de E52_Interval_temporal se încadrează în întinderea temporală a unei alte instanțe de E52_Interval_temporal. Se referă doar la conținerea temporală, fără a implica nicio legătură contextuală între cele două instanțe de E52_Interval_temporal. Proprietatea P86_se_încadrează_în este tranzitivă și reflexivă.

---

## 82. `P86i_contains` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P86i_contains)

**English (official source)**
- Label: contains
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: contient
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: conține
- Comment: *(not applicable — no English source definition for this term)*

---

## 83. `P91_has_unit` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P91_has_unit)

**English (official source)**
- Label: has unit
- Comment: This property shows the type of unit an instance of E54 Dimension was expressed in.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour unité de mesure
- Comment: Cette propriété indique le type d'unité dans lequel une instance de Dimension a été exprimée.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca unitate de măsură
- Comment: Această proprietate indică tipul de unitate în care a fost exprimată o instanță de E54_Dimensiune.

---

## 84. `P91i_is_unit_of` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P91i_is_unit_of)

**English (official source)**
- Label: is unit of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est l’unité de mesure de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este unitatea de măsură a
- Comment: *(not applicable — no English source definition for this term)*

---

## 85. `P98_brought_into_life` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P98_brought_into_life)

**English (official source)**
- Label: brought into life
- Comment: This property links an instance of E67 Birth event to an instance of E21 Person in the role of offspring.
Twins, triplets etc. are brought into life by the same instance of E67 Birth. This is not intended for use with general Natural History material, only people. There is no explicit method for modelling conception and gestation except by using extensions.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a donné vie à
- Comment: Cette propriété relie une instance d'événement de Naissance à une instance de Personne dans le rôle de descendant. Les jumeaux, triplés, etc., sont amenés à la vie par une seule et même instance de Naissance. Cette propriété n'est pas destinée à être utilisée avec du matériel général d'histoire naturelle, mais seulement avec des personnes. Il n'existe pas de méthode explicite pour modéliser la conception et la gestation, si ce n'est au moyen d'extensions.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a adus pe lume
- Comment: Această proprietate leagă o instanță a evenimentului E67_Naștere de o instanță de E21_Persoană, în rolul de urmaș. Gemenii, tripleții etc. sunt aduși pe lume de aceeași instanță de E67_Naștere. Această proprietate nu este destinată utilizării generale, pentru tot câmpul istoriei naturale, ci doar pentru persoane. Nu există o metodă explicită de a modela concepția și gestația, decât prin extensii.

---

## 86. `P98i_was_born` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P98i_was_born)

**English (official source)**
- Label: was born
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: est né
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: s-a născut
- Comment: *(not applicable — no English source definition for this term)*

---

## 87. `D13_Digital_Information_Carrier` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D13_Digital_Information_Carrier)

**English (official source)**
- Label: Digital Information Carrier
- Comment: This class comprises all instances of E84 Information Carrier that are explicitly designed to be used as persistent digital physical carriers of instances of D1 Digital Object. An instance of D13 Digital Information Carrier may or may not contain information, e.g., an empty diskette.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Support d'information numérique
- Comment: Cette classe comprend toutes les instances d'E84 Support d'information explicitement conçues pour servir de supports physiques numériques persistants d'objets numériques. Un support d'information numérique peut contenir de l'information ou non, par exemple une disquette vierge.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Suport de informație digitală
- Comment: Această clasă cuprinde toate instanțele de E84_Suport_de_informație concepute în mod explicit pentru a fi utilizate ca suporturi fizice digitale persistente pentru obiecte digitale. Un suport de informație digitală poate conține sau nu informație, de exemplu o dischetă goală.

---

## 88. `D1_Digital_Object` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D1_Digital_Object)

**English (official source)**
- Label: Digital Object
- Comment: This class comprises identifiable immaterial items that can be represented as sets of bit sequences, such as data sets, e-texts, images, audio or video items, software, etc., and are documented as single units. Any change in the bit sequence results in a new instance of D1 Digital Object. Any aggregation of instances of D1 Digital Object into a whole treated as a single unit is also regarded as an instance of D1 Digital Object. This means that for instance, the content of a DVD, an XML file on it, and an element of this file, are regarded as distinct instances of D1 Digital Object, mutually related by the P106 is composed of (forms part of) property. In the case of embedded metadata, the documentalist must take care to distinguish the identity of the object including the metadata from the identity of the included content described by the metadata. A D1 Digital Object does not depend on a specific physical carrier, and it can exist on one or more carriers simultaneously.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Objet numérique
- Comment: Cette classe comprend les éléments immatériels identifiables pouvant être représentés comme des ensembles de séquences de bits, tels que des jeux de données, des textes numériques, des images, des éléments audio ou vidéo, des logiciels, etc., et documentés comme des unités uniques. Tout changement dans la séquence de bits produit une nouvelle instance d'objet numérique. Toute agrégation d'objets numériques en un ensemble traité comme une unité unique est également considérée comme un objet numérique. Cela signifie, par exemple, que le contenu d'un DVD, un fichier XML qu'il contient, et un élément de ce fichier, sont considérés comme des objets numériques distincts, reliés entre eux par la propriété est composé de (forme partie de). Dans le cas de métadonnées incorporées, le documentaliste doit veiller à distinguer l'identité de l'objet incluant les métadonnées de l'identité du contenu inclus que ces métadonnées décrivent. Un objet numérique ne dépend d'aucun support physique particulier, et peut exister sur un ou plusieurs supports simultanément.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Obiect digital
- Comment: Această clasă, D1_Obiect_digital, cuprinde elemente imateriale identificabile care pot fi reprezentate ca ansambluri de secvențe de biți, precum seturi de date, texte electronice, imagini, elemente audio sau video, programe informatice etc., și care sunt documentate ca unități unice. Orice modificare a secvenței de biți produce o nouă instanță de D1_Obiect_digital. Orice agregare de obiecte digitale într-un ansamblu tratat ca o unitate unică este de asemenea considerată o nouă instanță de D1_Obiect_digital. Aceasta înseamnă că, de exemplu, conținutul unui DVD, un fișier XML aflat pe acesta și un element al acestui fișier sunt considerate obiecte digitale distincte, legate între ele prin proprietatea P46_este_compus_din (face parte din). În cazul metadatelor incluse, documentaristul trebuie să aibă grijă să distingă identitatea obiectului care include metadatele de identitatea conținutului inclus pe care aceste metadate îl descriu. Un obiect digital nu depinde de un anumit suport fizic și poate exista simultan pe unul sau mai multe suporturi.

---

## 89. `D2_Digitization_Process` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D2_Digitization_Process)

**English (official source)**
- Label: Digitization Process
- Comment: This class comprises events that result in the creation of instances of D9 Data Object that represent the appearance (for instance, light reflection properties), form or recorded inner structure of an instance of E18 Physical Thing such as paper documents, statues, buildings, paintings, biological objects etc. Such methods are typically called “imaging techniques”. A particular case is the analogue-to-digital conversion of audiovisual material. This class represents the transition from a material item to an immaterial representation of a relevant spatial distribution of local physical properties on the material item (in the case of audio material item, also along the respective sound track) Subsequent processing steps of the output of digitization processes that preserve or improve the relevant spatial correlations with the digitized object or a part of it are regarded as instances of D3 Formal Derivation.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Processus de numérisation
- Comment: Cette classe comprend les événements qui aboutissent à la création d'objets de données représentant l'apparence (par exemple, les propriétés de réflexion de la lumière), la forme ou la structure interne enregistrée d'une chose matérielle telle qu'un document papier, une statue, un bâtiment, une peinture, un objet biologique, etc. De telles méthodes sont généralement appelées « techniques d'imagerie ». La conversion analogique-numérique de matériel audiovisuel en constitue un cas particulier. Cette classe représente le passage d'un objet matériel à une représentation immatérielle d'une distribution spatiale pertinente des propriétés physiques locales de cet objet matériel (dans le cas d'un objet matériel sonore, également le long de la piste sonore correspondante). Les étapes de traitement ultérieures du résultat des processus de numérisation, qui préservent ou améliorent les corrélations spatiales pertinentes avec l'objet numérisé ou une partie de celui-ci, sont considérées comme des instances de D3 Dérivation formelle.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Proces de digitalizare
- Comment: Această clasă cuprinde evenimentele care au drept rezultat crearea unor obiecte de date ce reprezintă aspectul (de exemplu, proprietățile de reflexie a luminii), forma sau structura internă înregistrată a unei instanțe de E18_Lucru_material, precum un document pe hârtie, o statuie, o clădire, o pictură, un obiect biologic etc. Astfel de metode sunt denumite de regulă „tehnici de imagistică”. Un caz particular îl constituie conversia analog-digitală a materialului audiovizual. Această clasă reprezintă trecerea de la o instanță de E19_Obiect_material la o reprezentare imaterială a unei distribuții spațiale relevante a proprietăților fizice locale ale acelui obiect material (în cazul unui obiect material sonor, și de-a lungul benzii sonore corespunzătoare). Etapele ulterioare de prelucrare a rezultatului proceselor de digitalizare, care păstrează sau îmbunătățesc corelațiile spațiale relevante cu obiectul digitalizat sau cu o parte a acestuia, sunt considerate instanțe de D3_Derivare_formală.

---

## 90. `D7_Digital_Machine_Event` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D7_Digital_Machine_Event)

**English (official source)**
- Label: Digital Machine Event
- Comment: This class comprises events that happen on physical digital devices following a human activity that intentionally caused its immediate or delayed initiation and results in the creation of a new instance of D1 Digital Object on behalf of the human actor. The input of a D7 Digital Machine Event may be parameter settings and/or data to be processed. Some D7 Digital Machine Events may form part of a wider E65 Creation event. In this case, all machine output of the partial events is regarded as creation of the overall activity.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Événement de machine numérique
- Comment: Cette classe comprend les événements qui se produisent sur des dispositifs numériques physiques à la suite d'une activité humaine ayant intentionnellement provoqué leur déclenchement, immédiat ou différé, et qui aboutissent à la création d'un nouvel objet numérique pour le compte de l'actant humain. L'entrée d'un événement de machine numérique peut consister en des réglages de paramètres et/ou des données à traiter. Certains événements de machine numérique peuvent s'inscrire dans un événement de création plus large. Dans ce cas, l'ensemble des sorties machine des événements partiels est considéré comme relevant de la création de l'activité globale.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Eveniment de dispozitiv digital
- Comment: Această clasă cuprinde evenimentele care au loc pe dispozitive digitale fizice, în urma unei activități umane care i-a provocat în mod intenționat declanșarea, imediată sau amânată, și care au drept rezultat crearea unui nou obiect digital în numele actantului uman. Datele de intrare ale unui eveniment de dispozitiv digital pot fi reglaje de parametri și/sau date care urmează a fi prelucrate. Unele evenimente de dispozitiv digital pot face parte dintr-un eveniment de creare mai amplu. În acest caz, toate output-urile evenimentelor parțiale sunt considerate ca ținând de crearea activității de ansamblu.

---

## 91. `D9_Data_Object` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D9_Data_Object)

**English (official source)**
- Label: Data Object
- Comment: This class comprises instances of D1 Digital Object that are the result of measurements or other observations and / or their algorithmic evaluation in the form of structured data, such as encoded formal propositions, CSV files (“comma separated values”) or equivalent representations. If an instance of D1 Digital Object contains the value set of an instance of E54 Dimension, such as the primary data from an instance of S21 Measurement, this association can be documented with the property L61 contains value set of (has value set representation).

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Objet de données
- Comment: Cette classe comprend les objets numériques qui résultent de mesures ou d'autres observations et/ou de leur évaluation algorithmique sous forme de données structurées, telles que des propositions formelles codées, des fichiers CSV (« valeurs séparées par des virgules ») ou des représentations équivalentes. Si un objet numérique contient l'ensemble des valeurs d'une dimension, comme les données primaires issues d'une mesure, cette association peut être documentée au moyen de la propriété `L61_contains_value_set_of` (`L61i_has_value_set_representation`).

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Obiect de date
- Comment: Această clasă. D9_Obiect_de_date, cuprinde obiectele digitale care rezultă din măsurători sau din alte observații și/sau din evaluarea lor algoritmică sub forma unor date structurate, precum propoziții formale codificate, fișiere CSV („valori separate prin virgulă”) sau reprezentări echivalente. Dacă un obiect digital conține setul de valori al unei E54_Dimensiuni, precum datele primare provenite dintr-o S21_Măsurătoare, această asociere poate fi documentată prin proprietatea L61_conține_setul_de_valori_al (L61i_are_ca_reprezentare_a_setului_de_valori).

---

## 92. `L11_had_output` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L11_had_output)

**English (official source)**
- Label: had output
- Comment: This property associates an instance of D7 Digital Machine Event with an instance of D1 Digital Object which is the output of the activity.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a eu pour sortie
- Comment: Cette propriété associe un événement de machine numérique à l'objet numérique qui constitue le résultat de cette activité.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a avut ca output
- Comment: Această proprietate asociază o instanță D7_Eveniment_de_dispozitiv_digital cu instanța de D1_Obiect_digital care constituie rezultatul acestei activități.

---

## 93. `L11i_was_output_of` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L11i_was_output_of)

**English (official source)**
- Label: was output of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été la sortie de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost output-ul lui
- Comment: *(not applicable — no English source definition for this term)*

---

## 94. `L19_stores` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L19_stores)

**English (official source)**
- Label: stores
- Comment: This property associates an instance of a D13 Digital Information Carrier with the instance of Digital Object that is stored on it.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: stocke
- Comment: Cette propriété associe un support d'information numérique à l'objet numérique qui y est stocké.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: stochează
- Comment: Această proprietate asociază o instanță de D13_Suport_de_informație_digitală cu instanța de D1_Obiect_digital stocat pe acesta.

---

## 95. `L19i_is_stored_on` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L19i_is_stored_on)

**English (official source)**
- Label: is stored on
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: est stocké sur
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este stocat pe
- Comment: *(not applicable — no English source definition for this term)*

---

## 96. `L1_digitized` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L1_digitized)

**English (official source)**
- Label: digitized
- Comment: This property associates an instance of D2 Digitization Process with an instance of E18 Physical Thing which is a material thing.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a numérisé
- Comment: Cette propriété associe un processus de numérisation à la chose matérielle qui en fait l'objet.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a digitalizat
- Comment: Această proprietate asociază o instanță de D2_Proces_de_digitalizare cu E18_Lucrul_material care face obiectul acestuia.

---

## 97. `L1i_was_digitized_by` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L1i_was_digitized_by)

**English (official source)**
- Label: was digitized by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été numérisée par
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost digitalizat de
- Comment: *(not applicable — no English source definition for this term)*

---

## 98. `L61_contains_value_set_of` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L61_contains_value_set_of)

**English (official source)**
- Label: contains value set of
- Comment: This property associates an instance of D9 Data Object with an instance of E54 Dimension, in the case that the former contains the set of values of the respective dimension in a digital format.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: contient l'ensemble de valeurs de
- Comment: Cette propriété associe un objet de données à une dimension, lorsque le premier contient l'ensemble des valeurs de cette dimension sous forme numérique.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: conține setul de valori al
- Comment: Această proprietate asociază un D9_Obiect_de_date cu o instanță de E54_Dimensiune, atunci când obiectul de date conține setul de valori al acelei dimensiuni în format digital.

---

## 99. `L61i_has_value_set_representation` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L61i_has_value_set_representation)

**English (official source)**
- Label: has value set representation
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a pour représentation de l'ensemble de valeurs
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca reprezentare a setului de valori
- Comment: *(not applicable — no English source definition for this term)*

---

## 100. `F1_Work` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F1_Work)

**English (official source)**
- Label: Work
- Comment: This class comprises distinct intellectual ideas conveyed in artistic and intellectual creations, such a poems, stories or musical compositions. A Work is the outcome of an intellectual process of one or more persons. Inherent to the notion of work is the existence of recognisable realizations of the work in the form of one or more expressions. Works are often regarded as finished and discrete e.g. when declared as such by the creator of the work or based on the elaboration or logical coherence of its content. However, works may be recognized as existing but unfinished e.g. if the creators deliberately or accidentally never explicitly finished a particular Expression but have left behind partial expressions. In the absence of explicit information about the initial conception, which is rarely available, the first expression created constitutes witness of the beginning of existence of a Work. A Work can evolve over time, such as through revised editions. A Work may be elaborated by one or more Actors simultaneously, in parallel, or over time. Additional expressions of a Work can continue to be created over time. The boundaries of a Work have nothing to do with the value of the intellectual achievement but only with the dominance of a concept. The main purpose of this class is to enable bringing together intellectually equivalent Expressions in order to display to a user all available alternatives of the same intellectual or artistic content.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Œuvre
- Comment: Cette classe comprend les idées intellectuelles distinctes véhiculées par des créations artistiques et intellectuelles, telles que des poèmes, des récits ou des compositions musicales. Une œuvre est le résultat d'un processus intellectuel mené par une ou plusieurs personnes. La notion d'œuvre suppose intrinsèquement l'existence de réalisations reconnaissables de cette œuvre sous la forme d'une ou plusieurs expressions. Les œuvres sont souvent considérées comme achevées et distinctes, par exemple lorsqu'elles sont déclarées comme telles par leur créateur, ou en raison de l'élaboration ou de la cohérence logique de leur contenu. Toutefois, une œuvre peut être reconnue comme existante bien qu'inachevée, par exemple lorsque ses créateurs, délibérément ou accidentellement, n'ont jamais explicitement mené à terme une expression particulière, mais ont laissé des expressions partielles. En l'absence d'information explicite sur la conception initiale — rarement disponible —, la première expression créée constitue le témoin du commencement de l'existence d'une œuvre. Une œuvre peut évoluer dans le temps, par exemple à travers des éditions révisées. Une œuvre peut être élaborée par un ou plusieurs actants, simultanément, en parallèle, ou successivement dans le temps. De nouvelles expressions d'une même œuvre peuvent continuer à être créées au fil du temps. Les limites d'une œuvre n'ont aucun rapport avec la valeur de l'accomplissement intellectuel, mais seulement avec la prédominance d'un concept. L'objectif principal de cette classe est de permettre de rassembler des expressions intellectuellement équivalentes, afin de présenter à un utilisateur l'ensemble des variantes disponibles d'un même contenu intellectuel ou artistique.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Lucrare
- Comment: Această clasă, F1_Operă, cuprinde ideile intelectuale distincte transmise prin creații artistice și intelectuale, precum poeme, povestiri sau compoziții muzicale. O „operă” este rezultatul unui proces intelectual desfășurat de una sau mai multe persoane. Noțiunii de „operă” îi este inerentă existența unor realizări recognoscibile ale sale sub forma uneia sau mai multor expresii. Operele sunt adesea considerate încheiate și distincte, de exemplu atunci când sunt declarate ca atare de creatorul lucrării sau pe baza elaborării ori a coerenței logice a conținutului lor. Totuși, o operă poate fi recunoscută ca existentă chiar dacă este neterminată, de exemplu atunci când creatorii ei, deliberat sau accidental, nu au dus niciodată la capăt în mod explicit o anumită expresie, ci au lăsat în urmă expresii parțiale. În absența unor informații explicite despre concepția inițială — rareori disponibile —, prima expresie creată constituie mărturia începutului existenței unei opere. O operă poate evolua în timp, de exemplu prin ediții revizuite. O operă poate fi elaborată de unul sau mai mulți actanți, simultan, în paralel, sau succesiv în timp. Noi expresii ale aceleiași opere pot continua să fie create de-a lungul timpului. Limitele unei opere nu au nicio legătură cu valoarea realizării intelectuale, ci doar cu preeminența unui concept. Scopul principal al acestei clase este să permită reunirea unor expresii echivalente din punct de vedere intelectual, pentru a prezenta unui utilizator toate variantele disponibile ale aceluiași conținut intelectual sau artistic.

---

## 101. `F27_Work_Creation` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F27_Work_Creation)

**English (official source)**
- Label: Work Creation
- Comment: This class comprises activities by which instances of F1 Work come into existence. An instance of F27 Work Creation can serve to document the period a work was coming into existence and the circumstances of it, when these are known. An instance of F27 Work Creation marks the initial creation of an instance of F1 Work through expressions or other externalisations that are sufficiently elaborated so that the characteristic conceptual identity of the work could be recognized as existing. In many cases this will coincide with the first known complete externalisation of an expression of the work. In other cases, the initial creation of an instance of F1 Work may be inferred from multiple, or later, expressions or other forms of evidence. For instance, commissioning of a work may explicitly be agreed on after the presentation of an already complete and detailed elaboration of the work that was not made public. Performances may be prior to written expressions, as in the case of Shakespeare’s works. The work, as an intellectual construction, may evolve from its initial creation onwards, until the last known expression of it. An instance of E39 Actor with which a work is associated through the chain of properties F1 Work. R16i was created by: F27 Work Creation. P14 carried out by (performed): E39 Actor corresponds to the notion of the “creator” of the work. In the situation where an expression of one instance of F1 Work serves as source material for the creation of the first expression of a new instance of F1 Work, the direct relationship between the works is indicated using the property R2 is derivative of (has derivative) between the two instances of F1 Work. The link to the specific source expression is indicated with the property P16 used specific object (was used for) using the path: F1 Work(1). R3 is realised in: F2 Expression(1). P16i was used for: F27 Work Creation. R16 created : F1 Work(2).

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Création de l'œuvre
- Comment: Cette classe comprend les activités par lesquelles des œuvres viennent à exister. Une création d'œuvre peut servir à documenter la période durant laquelle une œuvre est venue à exister, ainsi que les circonstances de cette venue à l'existence, lorsqu'elles sont connues. Une création d'œuvre marque la création initiale d'une œuvre au moyen d'expressions ou d'autres extériorisations suffisamment élaborées pour que l'identité conceptuelle caractéristique de l'œuvre puisse être reconnue comme existante. Dans de nombreux cas, cela coïncidera avec la première extériorisation complète connue d'une expression de l'œuvre. Dans d'autres cas, la création initiale d'une œuvre peut être déduite d'expressions multiples ou postérieures, ou d'autres formes de témoignage. Par exemple, la commande d'une œuvre peut avoir été explicitement convenue après la présentation d'une élaboration déjà complète et détaillée de l'œuvre, mais qui n'a pas été rendue publique. Des représentations peuvent précéder des expressions écrites, comme dans le cas des œuvres de Shakespeare. L'œuvre, en tant que construction intellectuelle, peut évoluer depuis sa création initiale jusqu'à sa dernière expression connue. Un actant auquel une œuvre est associée par la chaîne de propriétés `F1_Work → R16i_was_created_by → F27_Work_Creation → P14_carried_out_by → E39_Actor` correspond à la notion de « créateur » de l'œuvre. Lorsqu'une expression d'une œuvre sert de matériau source pour la création de la première expression d'une nouvelle œuvre, la relation directe entre les deux œuvres est indiquée au moyen de la propriété `R2_is_derivative_of` (`R2i_has_derivative`) entre les deux œuvres. Le lien vers l'expression source spécifique est indiqué au moyen de la propriété `P16_used_specific_object` (`P16i_was_used_for`), selon le chemin : `F1_Work(1) → R3_is_realised_in → F2_Expression(1) → P16i_was_used_for → F27_Work_Creation → R16_created → F1_Work(2)`.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Crearea operei
- Comment: Această clasă, F27_Crearea_operei cuprinde activitățile prin care operele ajung să existe. O creare a operei poate servi la documentarea perioadei în care o lucrare era în curs de a ajunge să existe, precum și a circumstanțelor acesteia, atunci când sunt cunoscute. O creare a operei marchează crearea inițială a unei lucrări prin expresii sau alte exteriorizări suficient de elaborate încât identitatea conceptuală caracteristică a operei să poată fi recunoscută ca existentă. În multe cazuri, aceasta va coincide cu prima exteriorizare completă cunoscută a unei expresii a lucrării. În alte cazuri, crearea inițială a unei opere poate fi dedusă din expresii multiple sau ulterioare, sau din alte forme de mărturie. De exemplu, comandarea unei lucrări poate să fi fost convenită în mod explicit după prezentarea unei elaborări deja complete și detaliate a lucrării, care nu fusese făcută publică. Reprezentațiile pot preceda expresiile scrise, ca în cazul operelor lui Shakespeare. Opera, ca ansamblu intelectual, poate evolua de la crearea sa inițială până la ultima sa expresie cunoscută. Asocierea unui actant cu o operă se face prin următorul lanț de proprietăți: F1_Operă → R16i_a_fost_creată_de → F27_Crearea_Operei → P14_a_fost_efectuat_de → E39_Actant. E29 corespunde noțiunii de „creator” al lucrării. În situația în care o expresie a unei opere servește drept material sursă pentru crearea primei expresii a unei noi opere, relația directă dintre cele două opere este indicată prin proprietatea R2_este_derivată_din (R2i_are_derivate) stabilită între cele două lucrări. Legătura către expresia sursă specifică este indicată prin proprietatea P16_a_utilizat_ca_obiect_specific (P16i_a_fost_utilizat_pentru), pe traseul: F1_Operă(1) → R3_este_realizată_în → F2_Expresie (1) → P16i_a_fost_folosită_pentru → F27_Crearea_operei → R16_creată → F1_Operă(2).

---

## 102. `F28_Expression_Creation` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F28_Expression_Creation)

**English (official source)**
- Label: Expression Creation
- Comment: This class comprises activities that result in instances of F2 Expression coming into existence. An instance of F2 Expression is considered to be created when it is captured on a carrier other than the creator’s brain. Although F2 Expression is an abstract entity, a conceptual object, the creation of an expression inevitably also affects the physical world: when you scribble the first draft of a poem on a sheet of paper, you produce an instance of F3 Manifestation and an instance of F5 Item. F28 Expression Creation is a subclass of E12 Production because the recording of the expression causes a physical modification of the E18 Physical Thing that serves as the carrier. The creation of an instance of F2 Expression coincides with the creation of the first instance of F3 Manifestation that R4 embodies (is embodied in) this instance of F2 Expression. The P2 has type (is type of) property can be used to specify the type of the instance of F28 Expression Creation (i.e., activities such as translating, revising, or arranging music are types of creation process). The type of the process is distinct from the type of result even though the typology frequently used for instances of the resulting F2 Expressions may imply the category of the instance of the F28 Expression Creation. An instance of F28 Expression Creation may use as source material one or more specific instances of F2 Expression. When the source expression is documented this is also expressed by the property R76 is derivative of (has derivative) .

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Création de l'expression
- Comment: Cette classe comprend les activités qui ont pour résultat la venue à l'existence d'expressions. Une expression est considérée comme créée lorsqu'elle est fixée sur un support autre que le cerveau de son créateur. Bien qu'une expression soit une entité abstraite, un objet conceptuel, la création d'une expression affecte inévitablement aussi le monde physique : lorsqu'on griffonne le premier jet d'un poème sur une feuille de papier, on produit à la fois une manifestation et un exemplaire. La création d'expression est une sous-classe de production, car l'enregistrement de l'expression entraîne une modification physique de la chose matérielle qui sert de support. La création d'une expression coïncide avec la création de la première manifestation qui incarne (est incarnée dans) cette expression. La propriété a pour type (est le type de) peut être utilisée pour préciser le type de création d'expression concerné (par exemple, traduire, réviser ou arranger une œuvre musicale sont des types de processus de création). Le type du processus est distinct du type de son résultat, même si la typologie fréquemment utilisée pour les expressions résultantes peut suggérer la catégorie de la création d'expression correspondante. Une création d'expression peut utiliser comme matériau source une ou plusieurs expressions spécifiques. Lorsque l'expression source est documentée, cela s'exprime également au moyen de la propriété `R76_is_derivative_of` (`R76i_has_derivative`).

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Crearea expresiei
- Comment: Această clasă, F28_Crearea_Expresiei cuprinde activitățile care au drept rezultat apariția expresiilor. O expresie este considerată creată atunci când este fixată pe un suport, altul decât creierul creatorului. Deși o expresie este o entitate abstractă, un obiect conceptual, crearea unei expresii afectează inevitabil și lumea fizică: atunci când se mâzgălește prima ciornă a unui poem pe o foaie de hârtie, se produc totodată o F3_Manifestare și un F5_Exemplar. Crearea expresiei este o subclasă a E12_Proces_de_producție, deoarece înregistrarea expresiei provoacă o modificare fizică a E18_Lucrului_material care servește drept suport. Crearea unei F2_Expresie coincide cu crearea primei instanțe de F3_Manifestare care stabilește prin relația R4_încarnează (este încarnată în) acea instață de F2_Expresie. Proprietatea P2_are_ca_tip (este tip de) poate fi folosită pentru a preciza tipul de instanță F28_Crearea_expresiei (de exemplu, traducerea, revizuirea sau aranjarea unei piese muzicale sunt tipuri de proces de creare). Tipul procesului este distinct de tipul rezultatului său, deși tipologia frecvent utilizată pentru instanțele de F2_Expresie rezultate poate sugera și categoria corespunzătoare de F28_Crearea_expresiei. O instanță de F28_Crearea_expresiei poate folosi drept material sursă una sau mai multe instanțe specifice de F2. Atunci când expresia sursă este documentată, aceasta se exprimă de asemenea prin proprietatea R76_este_derivată_din (R76i_are_derivat).

---

## 103. `F2_Expression` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F2_Expression)

**English (official source)**
- Label: Expression
- Comment: This class comprises the intellectual or artistic realisations of Works in the form of identifiable immaterial objects, such as texts, poems, jokes, musical or choreographic notations, movement pattern, sound pattern, images, multimedia objects, or any combination of such forms. The substance of F2 Expression is signs. An Expression is the outcome of the intellectual or creative process of realizing a Work. Subsequent expressions conveying the same work may be created over time. Expressions do not depend on a specific physical carrier and can exist on one or more carriers simultaneously. As far as bibliographic practice is concerned, only instances of F2 Expression that are externalised on physical carriers other than both the creator’s brain and an auditor’s brain are taken into account. The form of F2 Expression is an inherent characteristic of the F2 Expression. Differences in form imply different Expressions (e.g., from text to spoken word, a transcript of a recording). Similarly, differences in language or means of performance imply different Expressions (e.g., translations or arrangements for different instruments). Thus, if a text is revised or modified, the result is considered to be a new F2 Expression. While theoretically any change in signs will result in a new Expression, conventionally the context and use will determine the rules for distinguishing among expressions. An instance of F2 Expression which includes spoken or written text may be multiply instantiated as an instance of E33 Linguistic Object. This allows for the association of the E56 Language of the text with the instance of F2 Expression by using the property P72 has language (is language of) .

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Expression
- Comment: Cette classe comprend les réalisations intellectuelles ou artistiques d'œuvres sous la forme d'objets immatériels identifiables, tels que des textes, des poèmes, des plaisanteries, des notations musicales ou chorégraphiques, des motifs de mouvement, des motifs sonores, des images, des objets multimédias, ou toute combinaison de ces formes. La substance d'une expression est constituée de signes. Une expression est le résultat du processus intellectuel ou créatif de réalisation d'une œuvre. Des expressions ultérieures véhiculant la même œuvre peuvent être créées au fil du temps. Les expressions ne dépendent d'aucun support physique particulier et peuvent exister sur un ou plusieurs supports simultanément. Du point de vue de la pratique bibliographique, seules sont prises en compte les expressions extériorisées sur un support physique autre que le cerveau du créateur ou celui d'un auditeur. La forme d'une expression est une caractéristique qui lui est inhérente. Des différences de forme impliquent des expressions différentes (par exemple, passer du texte à la parole, ou la transcription d'un enregistrement). De même, des différences de langue ou de moyen d'exécution impliquent des expressions différentes (par exemple, des traductions ou des arrangements pour des instruments différents). Ainsi, si un texte est révisé ou modifié, le résultat est considéré comme une nouvelle expression. Bien que, en théorie, tout changement dans les signes produise une nouvelle expression, ce sont conventionnellement le contexte et l'usage qui déterminent les règles permettant de distinguer les expressions entre elles. Une expression qui comporte un texte parlé ou écrit peut être instanciée conjointement comme un objet linguistique. Cela permet d'associer la langue du texte à l'expression au moyen de la propriété `P72_has_language` (`P72i_is_language_of`).

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Expresie
- Comment: Această clasă, F2_Expresie, cuprinde realizările intelectuale sau artistice ale lucrărilor sub forma unor obiecte imateriale identificabile, precum texte, poeme, glume, notații muzicale sau coregrafice, tipare de mișcare, tipare sonore, imagini, obiecte multimedia, sau orice combinație a acestor forme. Substanța unei expresii este alcătuită din semne. O expresie este rezultatul procesului intelectual sau creativ de realizare a unei opere. De-a lungul timpului pot fi create instanțe ulterioare ale F2_Expresie care transmit aceeași operă. Expresiile nu depind de un anumit suport fizic și pot exista simultan pe unul sau mai multe suporturi. În ceea ce privește practica biblioteconomică, sunt luate în considerare doar acele expresii exteriorizate pe suporturi fizice, altele decât creierul creatorului sau al unui auditor. Forma unei expresii este o caracteristică inerentă acesteia. Diferențele de formă implică expresii diferite (de exemplu, trecerea de la text la cuvântul rostit, sau transcrierea unei înregistrări). În mod similar, diferențele de limbă sau de mijloc de interpretare implică expresii diferite (de exemplu, traduceri sau aranjamente pentru instrumente diferite). Astfel, dacă un text este revizuit sau modificat, rezultatul este considerat o nouă instanță de F2_Expresie. Deși, teoretic, orice modificare a semnelor ar produce o nouă expresie, contextul și uzul sunt cele care stabilesc, convențional, regulile de distingere între expresii. O expresie care include text vorbit sau scris poate fi instanțiată totodată și ca E33_Obiect_lingvistic. Aceasta permite asocierea clasei E54_Limba, limba textului, cu F2_Expresie prin intermediul proprietății P72_este_exprimată_în_limbă (P72i_limba_exprimă).

---

## 104. `F30_Manifestation_Creation` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F30_Manifestation_Creation)

**English (official source)**
- Label: Manifestation Creation
- Comment: This class comprises the activities of selecting, arranging and presenting one or more instances of F2 Expression on a carrier or other persistent presentation means with the purpose of communicating it to some public. It includes the specification of the presentation as to sensory impression (such as visual appearance or audio rendition).

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Création de la manifestation
- Comment: Cette classe comprend les activités consistant à sélectionner, organiser et présenter une ou plusieurs expressions sur un support ou tout autre moyen de présentation durable, dans le but de les communiquer à un public. Elle inclut la spécification de la présentation du point de vue de l'impression sensorielle (telle que l'apparence visuelle ou le rendu sonore).

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Crearea manifestării
- Comment: Această clasă cuprinde activitățile de selectare, organizare și prezentare a uneia sau mai multor expresii pe un suport sau pe alt mijloc de prezentare durabil, cu scopul de a le comunica unui public. Include specificarea prezentării din punctul de vedere al impresiei senzoriale (precum aspectul vizual sau redarea sonoră).

---

## 105. `F32_Item_Production_Event` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F32_Item_Production_Event)

**English (official source)**
- Label: Item Production Event
- Comment: This class comprises activities that result in one or more instances of F5 Item coming into existence. The production of a series of physical objects (printed books, scores, CDs, DVDs, CD-ROMs, etc.), producing a unique item (writing a manuscript on parchment, painting a watercolour, etc.), and the creation of a new copy of a file on an electronic carrier are all regarded as instances of F32 Item Production Event. For mass-produced items, the production process (no matter whether it is a book, a sound recording, a DVD, a cartographic resource, etc.) strives to produce items all as similar as possible to a prototype that displays all the features that all the copies of the publication should also display, which is reflected in the property R27 materialized: F3 Manifestation.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Événement de production de l'exemplaire
- Comment: Cette classe comprend les activités qui ont pour résultat la venue à l'existence d'un ou plusieurs exemplaires. La production d'une série d'objets physiques (livres imprimés, partitions, CD, DVD, CD-ROM, etc.), la production d'un exemplaire unique (rédaction d'un manuscrit sur parchemin, réalisation d'une aquarelle, etc.), ainsi que la création d'une nouvelle copie d'un fichier sur un support électronique, sont toutes considérées comme des événements de production d'exemplaire. Pour les exemplaires produits en série, le processus de production (qu'il s'agisse d'un livre, d'un enregistrement sonore, d'un DVD, d'une ressource cartographique, etc.) vise à produire des exemplaires aussi semblables que possible à un prototype présentant l'ensemble des caractéristiques que toutes les copies de la publication doivent également présenter, ce que reflète la propriété `R27_materialized: F3_Manifestation`.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Eveniment de producere a exemplarului
- Comment: Această clasă, F32_Eveniment_de_producere_a_exemplarului, cuprinde activitățile care au drept rezultat apariția unuia sau mai multor instanțe de F5_Exemplar. Producerea unei serii de obiecte fizice (cărți tipărite, partituri, CD-uri, DVD-uri, CD-ROM-uri etc.), producerea unui exemplar unic (redactarea unui manuscris pe pergament, realizarea unei acuarele etc.), precum și crearea unei noi copii a unui fișier pe un suport electronic sunt toate considerate evenimente de producere a exemplarului. Pentru exemplarele produse în serie, procesul de producție (fie că este vorba de o carte, o înregistrare sonoră, un DVD, o resursă cartografică etc.) urmărește să producă exemplare cât mai asemănătoare posibil cu un prototip care prezintă toate trăsăturile pe care trebuie să le prezinte și toate copiile publicației, ceea ce se reflectă în proprietatea R27_Materializat în F3_Manifestare.

---

## 106. `F3_Manifestation` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F3_Manifestation)

**English (official source)**
- Label: Manifestation
- Comment: This class comprises products rendering one or more Expressions. A Manifestation is defined by both the overall content and the form of its presentation. The substance of F3 Manifestation is not only signs, but also the manner in which they are presented to be consumed by users, including the kind of media adopted. An F3 Manifestation is the outcome of a publication process where one or more F2 Expressions are prepared for public dissemination, but it may also be a unique form created directly on some material carrier without the intent of being formally published. An instance of F3 Manifestation typically incorporates one or more instances of F2 Expression representing a distinct logical content and all additional input by a publisher such as text layout and cover design. Additionally an F3 Manifestation can be identified by the physical features for the medium of distribution, if applicable. For example, publications in the form of hard-cover and paperback editions would be two distinct instances of F3 Manifestation, even though authorial and editorial content are otherwise identical in both publications. In the case of industrial products such as printed books or music CDs, but also digital material, an instance of F3 Manifestation can be regarded as the prototype for all copies of it. In these cases, an instance of F3 Manifestation specifies all of the features or traits that instances of F5 Item display in order to be copies of a particular publication. In the case of industrial products, instances of F3 Manifestation are also instances of E99 Product Type, normally nowadays identified by characteristic identifiers such as ISBN numbers.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Manifestation
- Comment: Cette classe comprend les produits qui rendent une ou plusieurs expressions. Une manifestation se définit à la fois par le contenu global et par la forme de sa présentation. La substance d'une manifestation n'est pas seulement constituée de signes, mais aussi de la manière dont ceux-ci sont présentés pour être perçus par les usagers, y compris le type de média adopté. Une manifestation est le résultat d'un processus de publication au cours duquel une ou plusieurs expressions sont préparées en vue d'une diffusion publique, mais elle peut aussi consister en une forme unique créée directement sur un support matériel, sans intention de publication formelle. Une manifestation incorpore généralement une ou plusieurs expressions représentant un contenu logique distinct, ainsi que tout apport supplémentaire de l'éditeur, comme la mise en page du texte ou la conception de la couverture. Une manifestation peut en outre être identifiée par les caractéristiques physiques propres à son support de diffusion, le cas échéant. Par exemple, des publications sous forme d'éditions reliées et d'éditions brochées constitueraient deux manifestations distinctes, même si le contenu rédactionnel et éditorial est par ailleurs identique dans les deux publications. Dans le cas de produits industriels tels que des livres imprimés ou des CD musicaux, mais aussi de matériel numérique, une manifestation peut être considérée comme le prototype de tous ses exemplaires. Dans ces cas, une manifestation spécifie l'ensemble des caractéristiques ou traits que les exemplaires doivent présenter pour être considérés comme des copies d'une publication donnée. Dans le cas de produits industriels, les manifestations sont également des instances d'E99 Type de produit, aujourd'hui généralement identifiées par des identifiants caractéristiques tels que les numéros ISBN.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Manifestare
- Comment: Această clasă, F3_Manifestare, cuprinde produsele care redau una sau mai multe expresii. O instanță de F3_Manifestare este definită atât prin conținutul global, cât și prin forma prezentării sale. Substanța unei manifestări nu este alcătuită doar din semne, ci și din modul în care acestea sunt prezentate pentru a fi receptate de utilizatori, inclusiv tipul de suport adoptat. O manifestare este rezultatul unui proces de publicare în cadrul căruia una sau mai multe expresii sunt pregătite pentru difuzare publică, dar poate fi și o formă unică creată direct pe un suport material, fără intenția unei publicări formale. O manifestare încorporează de regulă una sau mai multe expresii care reprezintă un conținut logic distinct, precum și orice alt aport al editorului, cum ar fi machetarea textului sau designul copertei. În plus, o manifestare poate fi identificată prin trăsăturile fizice proprii mediului său de distribuție, atunci când este cazul. De exemplu, publicațiile în ediții cartonate și în ediții broșate ar constitui două manifestări distincte, chiar dacă conținutul de autor și cel editorial rămân altfel identice în ambele publicații. În cazul produselor industriale, precum cărțile tipărite sau CD-urile muzicale, dar și al materialelor digitale, o manifestare poate fi considerată prototipul tuturor exemplarelor sale. În aceste cazuri, o manifestare specifică toate trăsăturile sau caracteristicile pe care exemplarele trebuie să le prezinte pentru a fi copii ale unei anumite publicații. În cazul produselor industriale, manifestările sunt de asemenea instanțe ale E99_Tip_de_produs, în prezent identificate de regulă prin identificatori caracteristici precum numerele ISBN.

---

## 107. `F5_Item` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F5_Item)

**English (official source)**
- Label: Item
- Comment: This class comprises physical objects (printed books, scores, CDs, DVDs, CD-ROMS, etc.) that were produced by (P186i) an industrial process involving a given instance of F3 Manifestation. As a result, all the instances of F5 Item associated with a given instance of F3 Manifestation are expected to carry the content defined in that instance of F3 Manifestation, although some or even all of them may happen to carry a content that significantly differs from it, due to either an accident in the course of industrial production, or subsequent physical modification or degradation. An instance of F5 Item that consists of a physical object or set of objects with clear physical boundaries is also an instance of E22 Human-Made Object. An instance of F5 Item that is stored on a part of a larger physical support (such as an electronic file among others on a disc) can also be considered to be an instance of E25 Human-Made Feature. The notion of F5 Item is only relevant with regard to the production process, from a bibliographic point of view. The physical units managed by cultural heritage institutions in their holdings are a distinct notion: a unit of holdings certainly can be equal to an instance of F5 Item, but it also can be either “bigger” than one (e.g., when two instances of F5 Item are bound together (in the case of printed books)), or “smaller” than one (e.g., for incomplete holdings, such as when only one CD from a two-CD set is held). From an operational point of view, cultural heritage institutions typically do not manage instances of F5 Item, but physical holdings units, instances of E19 Physical Object, although for libraries in most cases this is not significant because each item corresponds with a single unit. When this is not the case, the linkage between items and the units relevant for collection management can be recorded through the P46 is composed of (forms part of) property between instances of F5 Item and instances of E19 Physical Object. If needed, an instance of E19 Physical Object can be typed as a unit through the P2 has type (is type of) property.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Exemplaire
- Comment: Cette classe comprend les objets physiques (livres imprimés, partitions, CD, DVD, CD-ROM, etc.) qui ont été produits par (P186i) un processus industriel impliquant une manifestation donnée. De ce fait, tous les exemplaires associés à une manifestation donnée sont censés porter le contenu défini par cette manifestation, bien qu'il puisse arriver que certains, voire tous, portent un contenu significativement différent, en raison soit d'un accident survenu au cours de la production industrielle, soit d'une modification ou d'une dégradation physique ultérieure. Un exemplaire constitué d'un objet physique ou d'un ensemble d'objets aux limites physiques clairement définies est également un objet élaboré par l'humain. Un exemplaire conservé sur une partie d'un support physique plus vaste (comme un fichier électronique parmi d'autres sur un disque) peut également être considéré comme une caractéristique élaborée par l'humain. La notion d'exemplaire n'est pertinente qu'au regard du processus de production, d'un point de vue bibliographique. Les unités physiques gérées par les institutions patrimoniales dans leurs fonds relèvent d'une notion distincte : une unité de fonds peut certes être égale à un exemplaire, mais elle peut aussi être « plus grande » qu'un exemplaire (par exemple lorsque deux exemplaires sont reliés ensemble, dans le cas de livres imprimés), ou « plus petite » qu'un exemplaire (par exemple pour des fonds incomplets, lorsque seul un CD d'un coffret de deux CD est conservé). D'un point de vue opérationnel, les institutions patrimoniales ne gèrent généralement pas des exemplaires, mais des unités physiques de fonds, des objets physiques, bien que pour les bibliothèques cela ne pose le plus souvent pas de difficulté, chaque exemplaire correspondant à une unité unique. Lorsque ce n'est pas le cas, le lien entre les exemplaires et les unités pertinentes pour la gestion des collections peut être enregistré au moyen de la propriété est composé de (forme partie de) entre un exemplaire et un objet physique. Si nécessaire, un objet physique peut être typé comme unité au moyen de la propriété a pour type (est le type de).

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: Exemplar
- Comment: Această clasă, F5_Exemplar, cuprinde obiectele fizice (cărți tipărite, partituri, CD-uri, DVD-uri, CD-ROM-uri etc.) care au fost produse prin (P186i) un proces industrial ce implică o anumită F3_Manifestare. Ca urmare, se așteaptă ca toate exemplarele asociate unei anumite manifestări să poarte conținutul definit de acea manifestare, deși unele, sau chiar toate, pot să poarte un conținut care diferă semnificativ de acesta, fie din cauza unui accident survenit în cursul producției industriale, fie din cauza unei modificări sau degradări fizice ulterioare. o instanță de F5_Exemplar alcătuit dintr-un obiect fizic sau un ansamblu de obiecte cu limite fizice clare este de asemenea un E22_Obiect_creat_de_om. Un exemplar păstrat pe o parte a unui suport fizic mai amplu (precum un fișier electronic printre altele de pe un disc) poate fi considerat de asemenea o instanță de E25_Trăsătură_creată_de_om. Noțiunea de exemplar este relevantă doar în raport cu procesul de producție, dintr-un punct de vedere biblioteconomic. Unitățile fizice gestionate de instituțiile de patrimoniu cultural în cadrul fondurilor lor reprezintă o noțiune distinctă: o unitate de fond poate, desigur, să fie egală cu un exemplar, dar poate fi și „mai mare” decât unul (de exemplu, atunci când două exemplare sunt legate împreună, în cazul cărților tipărite), sau „mai mică” decât unul (de exemplu, în cazul fondurilor incomplete, atunci când se păstrează un singur CD dintr-un set de două). Din punct de vedere operațional, instituțiile de patrimoniu cultural nu gestionează de regulă exemplare, ci unități fizice de fond, instanțe de E19_Obiect_material, deși pentru biblioteci acest lucru nu este de obicei semnificativ, întrucât fiecare exemplar corespunde unei singure unități. Atunci când nu este așa, legătura dintre exemplare și unitățile relevante pentru gestionarea colecției poate fi înregistrată prin proprietatea P46_este_compus_din (face parte din) între un exemplar și un E19_Obiect_material. Dacă este necesar, un E19 poate fi tipizat ca unitate prin proprietatea P2_are_ca_tip (este tip de).

---

## 108. `R16_created` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R16_created)

**English (official source)**
- Label: created
- Comment: This property associates the initial creation of a work and the instance of F1 Work that was created.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a créé
- Comment: Cette propriété associe la création initiale d'une œuvre à l'œuvre ainsi créée.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a creat
- Comment: Această proprietate asociază crearea inițială a unei lucrări cu instanța de F1_Operă astfel creată.

---

## 109. `R16i_was_created_by` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R16i_was_created_by)

**English (official source)**
- Label: was created by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été créée par
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost creată de
- Comment: *(not applicable — no English source definition for this term)*

---

## 110. `R17_created` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R17_created)

**English (official source)**
- Label: created
- Comment: This property associates an instance of F2 Expression that was externalised during a particular instance of F28 Expression Creation event with that particular creation event. An instance of expression creation creates an instance of expression and also creates any expressions that are parts of that expression.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a créé
- Comment: Cette propriété associe une expression extériorisée au cours d'une création d'expression donnée à cet événement de création particulier. Une création d'expression crée une expression, ainsi que toute expression qui en constitue une partie.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a creat
- Comment: Această proprietate, R17_a_creat, asociază o instanță de F2_Expresie exteriorizată în cursul unei anumite instanțe de F28_Crearea_expresiei cu acel eveniment de creare concret. O creare a expresiei creează o instanță de F2_Expresie, precum și orice expresie care face parte din aceasta.

---

## 111. `R17i_was_created_by` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R17i_was_created_by)

**English (official source)**
- Label: was created by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été créée par
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost creată de
- Comment: *(not applicable — no English source definition for this term)*

---

## 112. `R24_created` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R24_created)

**English (official source)**
- Label: created
- Comment: This property associates the instance of F3 Manifestation that was created during a particular instance of F30 Manifestation Creation with that instance of F30 Manifestation Creation event.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a créé
- Comment: Cette propriété associe la manifestation créée au cours d'une création de manifestation donnée à cet événement de création de manifestation.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a creat
- Comment: Această proprietate asociază o instanță de F3_Manifestare apărută pe parcursul unei instanțe de F30_Manifestarea_creației.

---

## 113. `R24i_was_created_through` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R24i_was_created_through)

**English (official source)**
- Label: was created through
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été créée à travers
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost creată prin
- Comment: *(not applicable — no English source definition for this term)*

---

## 114. `R27_materialized` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R27_materialized)

**English (official source)**
- Label: materialized
- Comment: This property associates an instance of F32 Item Production Event with the set of signs provided by the publisher to be carried by all of the produced items (i.e., the instances of F5 Item) and any other physical features foreseen as integral to the instance of F3 Manifestation that is materialised.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a matérialisé
- Comment: Cette propriété associe un événement de production d'exemplaire à l'ensemble des signes fournis par l'éditeur pour être portés par tous les exemplaires produits, ainsi qu'à toute autre caractéristique physique prévue comme faisant partie intégrante de la manifestation ainsi matérialisée.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a materializat
- Comment: Această proprietate asociază un F32_Eveniment_de_producere_a_exemplarului cu ansamblul de semne furnizate de editor pentru a fi purtate de toate exemplarele produse, precum și cu orice altă trăsătură fizică prevăzută ca parte integrantă a manifestării (instanță de F3_Materializare) astfel materializate.

---

## 115. `R27i_was_materialized_by` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R27i_was_materialized_by)

**English (official source)**
- Label: was materialized by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été matérialisée par
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost materializată de
- Comment: *(not applicable — no English source definition for this term)*

---

## 116. `R28_produced` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R28_produced)

**English (official source)**
- Label: produced
- Comment: This property associates an instance of F32 Item Production Event with any one of the produced items (i.e., the instances of F5 Item).

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a produit
- Comment: Cette propriété associe un événement de production d'exemplaire à l'un quelconque des exemplaires produits.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a produs
- Comment: Această proprietate asociază o instanță de F32_Eveniment_de_producere_a_exemplarului cu oricare dintre exemplarele produse.

---

## 117. `R28i_was_produced_by` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R28i_was_produced_by)

**English (official source)**
- Label: was produced by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été produit par
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: a fost produs de
- Comment: *(not applicable — no English source definition for this term)*

---

## 118. `R2_is_derivative_of` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R2_is_derivative_of)

**English (official source)**
- Label: is derivative of
- Comment: This property associates an instance of F1 Work which modifies the content of another instance of F1 Work with the latter. This property is transitive, asymmetric and irreflexive. This property is equivalent to the path: F1 Work(1). R3 is realised in: F2 Expression(1). R17i was created by: F28 Expression Creation. P16 used specific object : F2 Expression(2). R3i realises : F1 Work(2). That is, F1 Work(1). R2 is derivative of: F1 Work (2), without needing to specify the specific expressions involved in the derivation.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: est dérivée de
- Comment: Cette propriété associe une œuvre qui modifie le contenu d'une autre œuvre à cette dernière. Cette propriété est transitive, asymétrique et irréflexive. Elle est équivalente au chemin : `F1_Work(1) → R3_is_realised_in → F2_Expression(1) → R17i_was_created_by → F28_Expression_Creation → P16_used_specific_object → F2_Expression(2) → R3i_realises → F1_Work(2)`. C'est-à-dire `F1_Work(1) → R2_is_derivative_of → F1_Work(2)`, sans qu'il soit nécessaire de préciser les expressions particulières impliquées dans la dérivation.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este derivată din
- Comment: Această proprietate asociază o lucrare care modifică conținutul unei alte lucrări cu aceasta din urmă. Această proprietate este tranzitivă, asimetrică și nereflexivă. Este echivalentă cu traseul: F1_Operă(1) → R3_este_realizată_în → F2_Expresie(1) → R17i_a_fost_creată_de → F28_Crearea_Expresiei → P16_a_utilizat_ca_obiect_specific → F2_Expresie(2) → R3i_realizeză → F1_Operă(2). Adică F1_Operă(1) → R2_este_derivată_din → F1_Operă(2), fără a fi necesar să se precizeze expresiile concrete implicate în derivare.

---

## 119. `R2i_has_derivative` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R2i_has_derivative)

**English (official source)**
- Label: has derivative
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a pour dérivée
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca derivat
- Comment: *(not applicable — no English source definition for this term)*

---

## 120. `R3_is_realised_in` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R3_is_realised_in)

**English (official source)**
- Label: is realised in
- Comment: This property associates an instance of F2 Expression with an instance of F1 Work. This property expresses the association that exists between an expression and the work that this expression conveys. Our factual knowledge of how a given work is historically realised into expressions is often limited. Therefore, this property makes it possible to express the association between an instance of F2 Expression and the instance of F1 Work it conveys without identifying the particular instances of F2 Expression that were part of a chain of derivation from the source.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: se réalise dans
- Comment: Cette propriété associe une expression à une œuvre. Elle exprime l'association qui existe entre une expression et l'œuvre que cette expression véhicule. Notre connaissance factuelle de la manière dont une œuvre donnée s'est historiquement réalisée en expressions est souvent limitée. Cette propriété permet donc d'exprimer l'association entre une expression et l'œuvre qu'elle véhicule, sans avoir à identifier les expressions particulières qui ont fait partie d'une chaîne de dérivation depuis la source.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: se realizează în
- Comment: Această proprietate, R3_se_realizează_în, asociază o instanță de F2_Expresie cu o instanță de F1_Operă. Ea exprimă asocierea existentă între o expresie și opera pe care această expresie o transmite. Cunoștințele noastre factuale despre modul în care o anumită operă s-a realizat istoric în expresii sunt adesea limitate. Prin urmare, această proprietate permite exprimarea asocierii dintre o expresie și opera pe care aceasta o transmite, fără a fi necesară identificarea expresiilor particulare care au făcut parte dintr-un lanț de derivare de la sursă.

---

## 121. `R3i_realises` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R3i_realises)

**English (official source)**
- Label: realises
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: réalise
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: realizează
- Comment: *(not applicable — no English source definition for this term)*

---

## 122. `R4_embodies` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R4_embodies)

**English (official source)**
- Label: embodies
- Comment: This property associates an instance of F3 Manifestation with one or more instances of F2 Expression which are rendered by this instance of F3 Manifestation. The manifestation formats the expression(s) in the way they are to be presented to some public, including specifying the intended sensory impression (such as visual appearance or audio rendition).

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: incarne
- Comment: Cette propriété associe une manifestation à une ou plusieurs expressions qu'elle rend effectives. La manifestation met en forme la ou les expressions selon la manière dont elles doivent être présentées à un public, y compris en spécifiant l'impression sensorielle recherchée (telle que l'apparence visuelle ou le rendu sonore).

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: încarnează
- Comment: Această proprietate asociază o instanță de F3_Manifestare cu una sau mai multe instanțe de F2_Expresie pe care această manifestare le redă. Manifestarea dă formă expresiei sau expresiilor în modul în care acestea trebuie prezentate unui public, inclusiv prin specificarea impresiei senzoriale urmărite (precum aspectul vizual sau redarea sonoră).

---

## 123. `R4i_is_embodied_in` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R4i_is_embodied_in)

**English (official source)**
- Label: is embodied in
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: est incarnée dans
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este încarnată în
- Comment: *(not applicable — no English source definition for this term)*

---

## 124. `R71_has_part` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R71_has_part)

**English (official source)**
- Label: has part
- Comment: This property associates an instance of F3 Manifestation with a structural part of it that is itself an instance of F3 Manifestation. This property is transitive, asymmetric and irreflexive.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a pour partie
- Comment: Cette propriété associe une manifestation à une partie structurelle de celle-ci qui est elle-même une manifestation. Cette propriété est transitive, asymétrique et irréflexive.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca parte
- Comment: Această proprietate asociază o instanță de F3_Manifestare cu o parte structurală a acesteia, care este ea însăși o F3_Manifestare. Această proprietate este tranzitivă, asimetrică și nereflexivă.

---

## 125. `R71i_is_part_of` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R71i_is_part_of)

**English (official source)**
- Label: is part of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: fait partie de
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: face parte din
- Comment: *(not applicable — no English source definition for this term)*

---

## 126. `R75_incorporates` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R75_incorporates)

**English (official source)**
- Label: incorporates
- Comment: This property associates an instance of F2 Expression with an instance of F2 Expression that is an integral part of the first, but where the latter realises a different instance of F1 Work from the first. This property is transitive, asymmetric and irreflexive.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: incorpore
- Comment: Cette propriété associe une expression à une autre expression qui en fait partie intégrante, mais où cette dernière réalise une œuvre différente de la première. Cette propriété est transitive, asymétrique et irréflexive.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: încorporează
- Comment: Această proprietate asociază o instanță de F2_Expresie cu o altă instanță de F2_Expresie care face parte integrantă din prima, dar în care aceasta din urmă realizează o operă (instanță de F1_Operă) diferită de prima. Această proprietate este tranzitivă, asimetrică și nereflexivă.

---

## 127. `R75i_is_incorporated_in` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R75i_is_incorporated_in)

**English (official source)**
- Label: is incorporated in
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: est incorporée dans
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este încorporată în
- Comment: *(not applicable — no English source definition for this term)*

---

## 128. `R76_is_derivative_of` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R76_is_derivative_of)

**English (official source)**
- Label: is derivative of
- Comment: This property associates an instance of F2 Expression with another instance of F2 Expression which was its source or one of its sources. This property is not transitive. It is asymmetric and irreflexive. This property is also a shortcut of the fully developed path: F2 Expression (1). P16i was used for : F28 Expression Creation. R17 created : F2 Expression (2).

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: est dérivée de
- Comment: Cette propriété associe une expression à une autre expression qui lui a servi de source, ou de l'une de ses sources. Cette propriété n'est pas transitive. Elle est asymétrique et irréflexive. Elle constitue également un raccourci du chemin complet : `F2_Expression(1) → P16i_was_used_for → F28_Expression_Creation → R17_created → F2_Expression(2)`.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: este derivată din
- Comment: Această proprietate asociază o instanță de F2_Expresie cu o altă instanță de F2_Expresie care i-a servit drept sursă sau a constituit una dintre sursele sale. Această proprietate nu este tranzitivă. Este asimetrică și nereflexivă. Constituie de asemenea o prescurtare a traseului complet: F2_Expresie(1) → P16i_a_fost_folosit_pentru → F28_Crearea_Expresiei → R17_creat → F2_Expresie(2).

---

## 129. `R76i_has_derivative` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R76i_has_derivative)

**English (official source)**
- Label: has derivative
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a pour dérivée
- Comment: *(no French definition/reference available)*

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca derivat
- Comment: *(not applicable — no English source definition for this term)*

---

## 130. `R78_has_alternate` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R78_has_alternate)

**English (official source)**
- Label: has alternate
- Comment: This property associates one instance of F3 Manifestation with another instance of F3 Manifestation that exemplifies the same instance of F2 Expression, when the two instances of F3 Manifestation can be used as alternatives for each other in particular use cases. This property is transitive and symmetric. It is irreflexive. The alternative manifestations may be in the same physical form, for example, simultaneous publications in different markets. More frequently, the alternative relationship is established when the alternative manifestations are in different physical forms, designed to enable use of the same content with different playback equipment (such as a DVD and Blu-ray disc version of the same videorecording). This property is a shortcut for the path from one instance of F3 Manifestation to another instance of F3 Manifestation that are linked through R4 embodies (is embodied by) and its inverse, to the same instance of F2 Expression.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a pour alternative
- Comment: Cette propriété associe une manifestation à une autre manifestation qui illustre la même expression, lorsque les deux manifestations peuvent être utilisées l'une pour l'autre comme alternatives dans certains cas d'usage. Cette propriété est transitive et symétrique. Elle est irréflexive. Les manifestations alternatives peuvent revêtir la même forme physique, par exemple des publications simultanées sur des marchés différents. Le plus souvent, cependant, la relation d'alternative s'établit lorsque les manifestations alternatives revêtent des formes physiques différentes, conçues pour permettre l'usage d'un même contenu avec des équipements de lecture différents (comme une version DVD et une version Blu-ray du même enregistrement vidéo). Cette propriété constitue un raccourci pour le chemin reliant une manifestation à une autre manifestation, toutes deux liées, par la propriété incarne (est incarnée dans) et son inverse, à la même expression.

**Romanian — PLEASE REVIEW / CORRECT BELOW**
- Label: are ca alternativă
- Comment: Această proprietate asociază o instanță de F3_Manifestare cu o altă instanță F3_Manifestare care exemplifică aceeași F2_Expresie, atunci când cele două manifestări pot fi folosite una în locul celeilalte drept alternative în anumite cazuri de utilizare. Această proprietate este tranzitivă și simetrică. Este nereflexivă. Manifestările alternative pot avea aceeași formă fizică, de exemplu publicații simultane pe piețe diferite. Mai frecvent, însă, relația de alternativă se stabilește atunci când manifestările alternative au forme fizice diferite, concepute pentru a permite utilizarea aceluiași conținut cu echipamente de redare diferite (precum o versiune pe DVD și o versiune pe Blu-ray a aceleiași înregistrări video). Această proprietate constituie o prescurtare pentru traseul care leagă o manifestare de o altă manifestare, ambele legate, prin proprietatea R4_încarnează (este încarnată în) și inversa sa, de aceeași expresie.

---
