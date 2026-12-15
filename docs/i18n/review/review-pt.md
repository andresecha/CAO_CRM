# CAO_CRM — Portuguese translation review

For each term below: the **official English source** (with a link to the live published English documentation, in case anything looks wrong or unclear), the **French reference** (official where CIDOC-CRM/LRMoo/CRMdig provide one, a working translation otherwise), and the **Portuguese working translation** to review and correct in place. Edit directly in this file; anything you change will be carried back into the project's translation files.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
> O grupo de trabalho «Metadados» do Consórcio Huma-Num ARIANE deseja agradecer sinceramente a Andrés Echavarría Peláez e a Mélanie Bouland pelo seu notável envolvimento na conceção, no acompanhamento e no desenvolvimento desta ontologia.
> Agradece também à infraestrutura de investigação IR* Huma-Num pelo seu apoio, e em particular a Fatiha Idmhand, Ioana Galleron e Sabine Loudcher, pelo seu empenho como coordenadoras do Consórcio ARIANE de 2023 a 2026, bem como pelo seu papel de responsáveis e membros ativas do grupo de trabalho.
> Dirige ainda os seus sinceros agradecimentos a todas as pessoas envolvidas no projeto AMIS (Advanced Metadata Intelligent System), Ala Eddine Laouir, Ameni Guizani, Roxana Patras, Amelia Sanz e Simone Rebora, cuja leitura atenta, comentários e discussões contribuíram para enriquecer este trabalho, situado na interseção entre a modelação do conhecimento, as tecnologias da Web Semântica, as humanidades digitais e os estudos literários comparados.
> O grupo de trabalho deseja também agradecer aos membros do consórcio Huma-Num MASAPlus, e em particular a Florian Hivert e Olivier Marlet, pelos seus conselhos, recomendações e discussões ao longo da elaboração desta ontologia.

---

## B. Introduction (docs/intro-*.html, "Status of this document")

**English (source)**
> This document describes **CAO_CRM** (Corpus Author Ontology CRM), an ontology module developed within the Huma-Num ARIANE Consortium (Analyses, Research, Artificial Intelligence and New Digital Editions) to describe the metadata of textual corpora and, more specifically, literary objects.

**Français (reference)**
> Ce document décrit **CAO_CRM** (Corpus Author Ontology CRM), un module ontologique développé au sein du Consortium Huma-Num ARIANE (Analyses, Recherches, Intelligence Artificielle et Nouvelles Éditions numériques) pour décrire les métadonnées des corpus textuels et, plus particulièrement, des objets littéraires.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
> Este documento descreve **CAO_CRM** (Corpus Author Ontology CRM), um módulo ontológico desenvolvido no âmbito do Consórcio Huma-Num ARIANE (Analyses, Recherches, Intelligence Artificielle et Nouvelles Éditions numériques) para descrever os metadados dos corpora textuais e, mais especificamente, dos objetos literários.

---

## C. Ontology abstract & description (docs/config-*.properties)

**English (source) — abstract**
> This version (1.0, published July 8, 2026) of CAO_CRM is a complete re-encoding, in RDF/OWL, of the conceptual model originally discussed and diagrammed by Mélanie Bouland within the Consortium Huma-Num ARIANE. The encoding was produced independently by Andrés Echavarría Peláez, for the AMIS project, using a reproducible method: the exact set of classes and properties needed was extracted from the official CIDOC CRM 7.1.3, LRMoo 1.1.1 and CRMdig 5.0 releases with the ROBOT ontology toolkit, in a single combined pass to preserve cross-ontology relationships within the chosen scope. The result was reasoned over with the HermiT OWL reasoner to confirm logical consistency, validated against SHACL constraints, and visually checked in Protégé, then re-verified by a chain of three independent, successive audits.

**Français (reference) — abstract**
> Cette version (1.0, publiée le 8 juillet 2026) de CAO_CRM est un réencodage complet, en RDF/OWL, du modèle conceptuel discuté et schématisé à l'origine par Mélanie Bouland au sein du Consortium Huma-Num ARIANE. L'encodage a été réalisé de façon indépendante par Andrés Echavarría Peláez, pour le projet AMIS, selon une méthode reproductible : l'ensemble exact des classes et propriétés nécessaires a été extrait des versions officielles de CIDOC CRM 7.1.3, LRMoo 1.1.1 et CRMdig 5.0 avec l'outil ROBOT, en une seule passe combinée afin de préserver les relations traversant les trois ontologies dans le périmètre choisi. Le résultat a été soumis au raisonneur OWL HermiT pour en confirmer la cohérence logique, validé contre des contraintes SHACL, et vérifié visuellement dans Protégé, puis revérifié par une chaîne de trois audits indépendants et successifs.

**Portuguese — PLEASE REVIEW / CORRECT BELOW — abstract**
> Esta versão (1.0, publicada a 8 de julho de 2026) de CAO_CRM é uma recodificação completa, em RDF/OWL, do modelo concetual discutido e esquematizado originalmente por Mélanie Bouland no Consórcio Huma-Num ARIANE. A codificação foi realizada de forma independente por Andrés Echavarría Peláez, para o projeto AMIS, seguindo um método reprodutível: o conjunto exato de classes e propriedades necessárias foi extraído das versões oficiais de CIDOC CRM 7.1.3, LRMoo 1.1.1 e CRMdig 5.0 com a ferramenta ROBOT, numa única operação combinada para preservar as relações que atravessam as três ontologias no âmbito delimitado. O resultado foi submetido ao motor de inferência OWL HermiT para confirmar a sua consistência lógica, validado com base em restrições SHACL, e verificado visualmente no Protégé, sendo depois reverificado por meio de uma cadeia de três auditorias independentes e sucessivas.

**English (source) — description**
> This ontological model formalizes and improves the description of metadata around corpora. Named CAO_CRM, it implements -- as a bounded, composed subset of CIDOC CRM and its extensions LRMoo and CRMdig -- the conceptual model discussed and diagrammed by Mélanie Bouland within the Consortium Huma-Num ARIANE. This particular RDF/OWL encoding is a new, independent implementation, distinct from the file originally delivered by Ms. Bouland: it was built with the ROBOT ontology toolkit (module extraction, http://robot.obolibrary.org/), reasoned over with the HermiT OWL reasoner (http://www.hermit-reasoner.com/), checked against SHACL constraints, and visually validated in Protégé (https://protege.stanford.edu/), then re-verified by a chain of three independent, successive audits.

**Français (reference) — description**
> Ce modèle ontologique formalise et améliore la description des métadonnées autour de corpus. Nommé CAO_CRM, il met en œuvre -- comme sous-ensemble borné et composé de CIDOC CRM et de ses extensions LRMoo et CRMdig -- le modèle conceptuel discuté et schématisé par Mélanie Bouland au sein du Consortium Huma-Num ARIANE. Cet encodage RDF/OWL précis est une implémentation nouvelle et indépendante, distincte du fichier initialement livré par Mme Bouland : il a été construit avec l'outil ROBOT (extraction de module, http://robot.obolibrary.org/), soumis au raisonneur OWL HermiT (http://www.hermit-reasoner.com/), vérifié contre des contraintes SHACL, et validé visuellement dans Protégé (https://protege.stanford.edu/), puis revérifié par une chaîne de trois audits indépendants et successifs.

**Portuguese — PLEASE REVIEW / CORRECT BELOW — description**
> Este modelo ontológico formaliza e melhora a descrição de metadados em torno de corpora. Designado CAO_CRM, implementa -- como um subconjunto delimitado e composto de CIDOC CRM e das suas extensões LRMoo e CRMdig -- o modelo concetual discutido e esquematizado por Mélanie Bouland no Consórcio Huma-Num ARIANE. Esta codificação RDF/OWL é uma implementação nova e independente, distinta do ficheiro originalmente entregue por Mélanie Bouland: foi construída com a ferramenta ROBOT (extração modular, http://robot.obolibrary.org/), submetida ao motor de inferência OWL HermiT (http://www.hermit-reasoner.com/), verificada com base em restrições SHACL, e validada visualmente no Protégé (https://protege.stanford.edu/), sendo depois reverificada por meio de uma cadeia de três auditorias independentes e sucessivas.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende atividades concebidas para criar, e que efetivamente criam, um ou mais itens novos.

Especializa a noção de modificação em produção. A decisão sobre se um objeto é ou não considerado novo é sensível ao contexto. Normalmente, os itens são considerados «novos» se não houver uma semelhança global evidente entre eles e os itens consumidos e o material usado na sua produção. Noutros casos, um item é considerado «novo» porque se torna relevante para a documentação através de uma modificação. Por exemplo, rabiscar um nome num caco de cerâmica pode transformá-lo numa ficha de voto. O caco original pode não justificar documentação, ao contrário do caco inscrito.

Esta entidade pode ser coletiva: a impressão de mil livros, por exemplo, seria normalmente considerada um único evento.

Um evento deve também ser documentado por meio de uma instância de E81 Transformação se resultar na destruição de um ou mais objetos e na produção simultânea de outros, usando partes ou material dos originais. Neste caso, os novos itens têm identidades separadas e a matéria é preservada, mas a identidade não.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende todos os itens físicos persistentes com uma forma relativamente estável, elaborados pelo ser humano ou naturais. Consoante a existência de limites naturais de tais coisas, o CIDOC CRM distingue as instâncias de E19 Objeto Físico das instâncias de E26 Característica Física, tais como buracos, rios, parcelas de terreno, etc. A maioria das instâncias de E19 Objeto Físico pode ser deslocada (se não for demasiado pesada), ao passo que as características são parte integrante da matéria envolvente. Uma instância de E18 Coisa Física ocupa não só um espaço geométrico particular em cada instante da sua existência, mas também forma, ao longo da sua existência, uma trajetória através do espaço-tempo, que ocupa um volume real, isto é, fenomenal, no espaço-tempo. Inclui-se no espaço ocupado o espaço preenchido pela matéria da coisa física e todos os seus espaços interiores, como o interior de uma caixa. Para efeitos de descrições mais detalhadas da presença de uma instância de E18 Coisa Física no espaço e no tempo, esta pode ser associada à sua instância específica de E92 Volume Espácio-Temporal por meio da propriedade P196 define (é definido por). O CIDOC CRM não se ocupa, em geral, de quantidades de matéria em estados fluido ou gasoso, enquanto não estiverem confinadas de forma identificável durante um período de tempo mínimo identificável.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende todas as coisas no universo de discurso do Modelo Concetual de Referência do CIDOC. É um conceito abstrato que fornece três propriedades gerais: identificação por nome ou designação, e em particular por um identificador preferencial; classificação por tipo, permitindo um refinamento adicional da subclasse específica a que uma instância pertence; anexação de texto livre e outros dados não estruturados para exprimir tudo o que não seja captado por propriedades formais. Todas as demais classes do CIDOC CRM são, direta ou indiretamente, especializações de E1 Entidade CRM.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende pessoas reais que vivem ou se presume que viveram. Figuras lendárias que possam ter existido, como Ulisses e o rei Artur, enquadram-se nesta classe se a documentação se lhes referir como figuras históricas. Nos casos em que existam dúvidas sobre se várias pessoas são de facto a mesma, podem criar-se múltiplas instâncias ligadas entre si para indicar essa relação. O CIDOC CRM não propõe uma forma específica para apoiar o raciocínio sobre uma possível identidade. Num contexto bibliográfico, presume-se que um nome apresentado segundo as convenções habitualmente usadas para nomes pessoais corresponde a uma pessoa real (uma instância de E21 Pessoa), salvo se houver evidência de que não é o caso. O facto de uma persona poder ser erradamente classificada como uma instância de E21 Pessoa não implica que o conceito compreenda personas.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Objeto Elaborado pelo Ser Humano
- Comment: Esta classe compreende todos os objetos físicos persistentes, de qualquer dimensão, que são criados propositadamente por atividade humana e que têm limites físicos que os separam completamente de outros objetos, de forma objetiva. A classe inclui também todos os agregados de objetos elaborados para fins funcionais de qualquer tipo, independentemente da coerência física, como um conjunto de peças de xadrez.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende todos os fenómenos, tais como as instâncias de E4 Período e E5 Evento, que ocorrem numa extensão limitada no tempo. Esta extensão temporal deve ser contígua, isto é, sem lacunas. Caso os tipos de fenómenos que definem uma instância de E2 Entidade Temporal deixem de ocorrer, e voltem a ocorrer mais tarde noutro momento, considera-se que a instância anterior de E2 Entidade Temporal terminou e que surgiu uma nova instância. Em termos mais intuitivos, o mesmo evento não pode acontecer duas vezes. Nalguns contextos, estes fenómenos são também designados «perdurantes» (perdurants). Esta classe é disjunta de E77 Item Persistente e é uma classe abstrata que tipicamente não tem instâncias diretas. E2 Entidade Temporal especializa-se em E4 Período, que se aplica a uma área geográfica particular (definida com maior ou menor precisão), e em E3 Estado Material, que se aplica a instâncias de E18 Coisa Física.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende privilégios legais relativos a coisas materiais e imateriais ou aos seus derivados.

Incluem-se aqui os direitos de reprodução e de propriedade.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende expressões identificáveis em língua ou línguas naturais.

As instâncias de E33 Objeto Linguístico podem ser expressas de muitas formas: por exemplo, como textos escritos, discurso gravado ou língua gestual. No entanto, o CIDOC CRM trata as instâncias de E33 Objeto Linguístico independentemente do meio ou método pelo qual são expressas. As expressões em línguas formais, como código informático ou fórmulas matemáticas, não são tratadas pelo CIDOC CRM como instâncias de E33 Objeto Linguístico. Estas devem ser modeladas como instâncias de E73 Objeto de Informação.

Em geral, uma instância de E33 Objeto Linguístico pode também conter informação não linguística, frequentemente de valor artístico ou estético. Apenas nos casos em que o conteúdo de uma instância de E33 Objeto Linguístico pode ser inteiramente expresso por uma série de símbolos codificados binariamente, o seu conteúdo pode ser documentado numa base de conhecimento respetiva por meio da propriedade P190 tem conteúdo simbólico: E62 Cadeia de Caracteres. Caso contrário, deve ser entendida apenas como um recurso digital identificável, disponível independentemente da respetiva base de conhecimento.

Noutros casos, como páginas de um manuscrito iluminado ou gravações que contenham discurso numa língua suportada por um sistema de escrita, a parte linguística do conteúdo de uma instância de E33 Objeto Linguístico pode ser documentada numa base de conhecimento respetiva numa nota através de P3 tem nota: E62 Cadeia de Caracteres. Caso contrário, pode ser descrita por meio da propriedade P165 incorpora (está incorporado em): E73 Objeto de Informação, como um objeto diferente com identidade própria.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende as cadeias de texto que, num contexto cultural, podem ser claramente identificadas como títulos devido à sua forma. Sendo uma subclasse de E41 Designação, E35 Título só pode ser usada quando essa cadeia é efetivamente usada como título de uma obra, como um texto, uma obra de arte ou uma peça musical.

Os títulos são sintagmas nominais ou verbais próprios, e não devem ser confundidos com nomes genéricos de objetos, como «cadeira», «pintura» ou «livro» (estes últimos são substantivos comuns que representam instâncias de E55 Tipo). Os títulos podem ser atribuídos pelo próprio criador da obra, ou por um grupo social.

Esta classe compreende também as traduções de títulos usadas como substitutos dos títulos originais em contextos sociais diferentes.

---

## 10. `E39_Actor` — CIDOC-CRM (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/E39_Actor)

**English (official source)**
- Label: Actor
- Comment: This class comprises people, either individually or in groups, who have the potential to perform intentional actions of kinds for which they can be held responsible.

**Français (reference) _(label: official, comment: working translation)_**
- Label: Actant
- Comment: Cette classe comprend les personnes, individuellement ou en groupes, qui ont la capacité d'accomplir des actions intentionnelles dont elles peuvent être tenues responsables.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende pessoas, individualmente ou em grupo, que têm o potencial de realizar ações intencionais de tipos pelos quais podem ser responsabilizadas.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende os estados de objetos caracterizados por uma determinada condição ao longo de um intervalo temporal.

Uma instância desta classe descreve a condição física predominante de qualquer objeto ou característica material durante uma instância específica de E52 Período de Tempo. Em geral, o período de tempo durante o qual se pode afirmar uma determinada condição pode ser mais curto do que o período de tempo real em que essa condição se verificou.

A natureza dessa condição pode ser descrita através de P2 tem tipo. Por exemplo, a instância de E3 Estado Material «condição do SS Great Britain entre 22 de setembro de 1846 e 27 de agosto de 1847» pode ser caracterizada como uma instância «naufragado» de E55 Tipo.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende todos os signos, com ou sem significado, ou arranjos de signos segundo uma sintaxe específica, que são ou podem ser usados para referir e identificar uma instância específica de alguma classe num determinado contexto. As instâncias de E41 Designação não identificam as coisas pelo seu significado, mesmo que por acaso tenham um, mas por convenção, tradição ou acordo. As instâncias de E41 Designação são construções culturais; como tal, têm um contexto, uma história e um uso no tempo e no espaço por parte de um determinado grupo de utilizadores. Uma dada instância de E41 Designação pode ter formas alternativas, isto é, outras instâncias de E41 Designação consideradas equivalentes, independentemente da coisa que denotam.

Línguas diferentes podem usar designações diferentes para a mesma coisa, como os nomes das grandes cidades. Algumas designações podem ser formuladas usando um sintagma nominal válido de uma língua particular. Nestes casos, as respetivas instâncias de E41 Designação devem também ser declaradas como instâncias de E33 Objeto Linguístico. Pode então declarar-se a língua que usa a designação por meio da propriedade P72 tem língua: E56 Língua.

As instâncias de E41 Designação podem ser usadas para identificar qualquer instância de E1 Entidade CRM, e são por vezes características de instâncias de subclasses mais específicas de E1 Entidade CRM, como instâncias de E52 Período de Tempo (por exemplo, «datas»), E39 Agente, E53 Local ou E28 Objeto Concetual. Os endereços postais e os endereços de correio eletrónico são exemplos característicos de identificadores usados por serviços que transportam coisas entre clientes.

Mesmo identificadores expressos numericamente para extensões no espaço ou no tempo são também considerados instâncias de E41 Designação, tais como datas gregorianas ou coordenadas espaciais, ainda que estas permitam determinar um momento ou um local através de um procedimento conhecido a partir de um ponto de referência, desempenhando por essa razão um duplo papel como instâncias de E59 Valor Primitivo.

E41 Designação não deve ser confundida com o ato de dar nome a algo. Cf. E15 Atribuição de Identificador.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende cadeias de caracteres ou códigos atribuídos a instâncias de E1 Entidade CRM com o objetivo de as identificar de forma única e permanente no contexto de uma ou várias organizações. Estes códigos são frequentemente conhecidos como números de inventário, códigos de registo, etc., e são tipicamente compostos por sequências alfanuméricas. Endereços postais, números de telefone, URLs e endereços de correio eletrónico são exemplos característicos de identificadores usados por serviços que transportam coisas entre clientes.

A classe E42 Identificador de Objeto não é normalmente usada para identificadores gerados automaticamente por máquina para processamento automatizado, a menos que também sejam usados por agentes humanos.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende conjuntos de fenómenos coerentes ou manifestações culturais que ocorrem no tempo e no espaço. É a coerência social ou física destes fenómenos que identifica uma instância de E4 Período, e não a extensão espácio-temporal associada. Esta extensão é apenas o «terreno» ou espaço, num sentido físico abstrato, que o processo real de crescimento, difusão e recuo cobriu. Consequentemente, diferentes períodos podem sobrepor-se e coexistir no tempo e no espaço, como quando uma cultura nómada existe na mesma área e no mesmo tempo que uma cultura sedentária. Isto significa também que direitos de uso da terra sobrepostos, comuns entre povos indígenas, equivalem a períodos sobrepostos.

Frequentemente, esta classe é usada para descrever períodos pré-históricos ou históricos, como o «Período Neolítico», a «Dinastia Ming» ou a «Era McCarthy», mas também unidades geopolíticas e atividades de povoamentos são consideradas casos especiais de E4 Período. No entanto, não há pressupostos sobre a escala dos fenómenos associados. Em particular, todos os eventos são vistos como processos sintéticos constituídos por fenómenos coerentes. Por isso, E4 Período é uma superclasse de E5 Evento. Por exemplo, um nascimento clínico moderno, uma instância de E67 Nascimento, pode ser visto tanto como um evento único, isto é, uma instância de E5 Evento, quanto como um período alargado, isto é, uma instância de E4 Período, constituído por múltiplos processos físicos e atividades complementares realizadas por várias instâncias de E39 Agente.

E4 Período é uma subclasse de E2 Entidade Temporal e de E92 Volume Espácio-Temporal. Este último entende-se como um volume espácio-temporal fenomenal, tal como definido em CIDOC CRMgeo (Doerr & Hiebel, 2013). Em virtude desta herança múltipla, é possível discutir a extensão física de uma instância de E4 Período sem ter de representar cada instância dela em conjunto com uma instância do seu volume espácio-temporal associado. Este modelo combina dois tipos de substância bastante diferentes: uma instância de E4 Período é um fenómeno, enquanto uma instância de E92 Volume Espácio-Temporal é uma agregação de pontos no espaço-tempo. No entanto, considera-se que a extensão espácio-temporal real de uma instância de E4 Período lhe é própria, devido a todos os seus pormenores e à sua imprecisão; a sua identidade e existência dependem unicamente da identidade da instância de E4 Período. Por isso, esta herança múltipla não é ambígua e é eficaz, correspondendo além disso às intuições da linguagem natural.

O uso típico desta classe na documentação do património cultural é para documentar períodos culturais e artísticos. Existem duas conceptualizações diferentes de «estilo artístico», definidas quer por características físicas, quer por contexto histórico. Por exemplo, o «Impressionismo» pode ser visto como um período na esfera de influência europeia que durou aproximadamente de 1870 a 1905, durante o qual foram produzidas pinturas com características particulares por um grupo de artistas que incluía (entre outros) Monet, Renoir, Pissarro, Sisley e Degas. Alternativamente, pode ser considerado um estilo aplicável a todas as pinturas que partilham as características das obras produzidas pelos pintores impressionistas, independentemente do contexto histórico. A primeira interpretação é uma instância de E4 Período, e a segunda define tipos de objeto morfológicos que se enquadram em E55 Tipo.

Uma unidade geopolítica, como caso específico de uma instância de E4 Período, é o conjunto de atividades e fenómenos relacionados com a reivindicação de poder, as consequências de pertencer a uma área jurisdicional e um sistema administrativo que estabelece uma unidade geopolítica. Exemplos do período moderno são países ou áreas administrativas de países, como distritos, cujas ações e estruturas definem atividades e fenómenos na área que pretendem governar. As fronteiras das unidades geopolíticas são frequentemente definidas em contratos ou tratados, ainda que possam divergir da prática real. As propriedades espácio-temporais das unidades geopolíticas podem ser modeladas através das propriedades herdadas de E92 Volume Espácio-Temporal.

Outro caso específico de uma instância de E4 Período é a extensão real do conjunto de atividades e fenómenos, tal como evidenciado pelos seus vestígios físicos, que define um povoamento, como o período de ocupação de Nínive.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende extensões temporais abstratas, no sentido da física galileana, com um início, um fim e uma duração.

As instâncias de E52 Período de Tempo não têm conotações semânticas sobre fenómenos que ocorram dentro da extensão temporal que representam. Não transmitem nenhum significado além de um posicionamento na «linha do tempo» cronológica. A extensão real de uma instância de E52 Período de Tempo pode ser aproximada por propriedades de E52 Período de Tempo que indicam limites interiores e exteriores sob a forma de datas (instâncias de E61 Primitivo Temporal). Comparar o conhecimento sobre períodos de tempo é fundamental para o raciocínio cronológico.

Algumas instâncias de E52 Período de Tempo podem ser definidas como a extensão temporal real, em princípio observável, de instâncias de E2 Entidade Temporal, por meio da propriedade P4 tem período de tempo (é período de tempo de): E52 Período de Tempo. Estas constituem períodos de tempo fenomenais, tal como definidos em CRMgeo (Doerr & Hiebel 2013). Uma vez que o nosso conhecimento da história é imperfeito e os fenómenos físicos são, por natureza, imprecisos, a extensão dos períodos de tempo fenomenais só pode ser descrita por aproximação. Um caso extremo de aproximação poderia, por exemplo, definir uma instância de E52 Período de Tempo com início, fim e duração desconhecidos. Ainda assim, pode ser associada a outras descrições através das quais se pode inferir conhecimento sobre ela, como em cronologias relativas.

Algumas instâncias de E52 podem ser definidas com precisão como representando a declaração de uma extensão temporal, como, por exemplo, num contrato comercial. Estas constituem períodos de tempo declarativos, tal como definidos em CRMgeo (Doerr & Hiebel 2013), e podem ser descritas por meio da propriedade E61 Primitivo Temporal P170 define o tempo (o tempo é definido por): E52 Período de Tempo.

Quando usado como um E52 Período de Tempo comum para dois eventos, este descrevê-los-á, ainda assim, como simultâneos, mesmo que nada mais seja conhecido.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende extensões no espaço natural onde as pessoas vivem, em particular na superfície da Terra, no sentido puramente físico: independentemente de fenómenos temporais e de matéria. Podem servir para descrever a localização física de coisas ou fenómenos, ou outras áreas de interesse. Geometricamente, as instâncias de E53 Local constituem áreas contíguas únicas ou uma agregação finita de áreas disjuntas no espaço, cada uma delas individualmente contígua. Podem ter limites imprecisos.

As instâncias de E53 Local são geralmente determinadas por referência à posição de objetos «imóveis», como edifícios, cidades, montanhas, rios, ou marcos geodésicos dedicados, mas também podem ser determinadas por referência a objetos móveis. Um Local pode ser determinado combinando um sistema de referência e uma localização em relação a esse sistema.

Argumenta-se por vezes que as instâncias de E53 Local se identificam melhor através de coordenadas globais ou sistemas de referência absolutos. Contudo, as referências relativas são frequentemente mais relevantes no contexto da documentação cultural e tendem a ser mais precisas. Em particular, as pessoas estão frequentemente interessadas na posição em relação a objetos grandes e móveis, como navios. Por exemplo, o Local onde Nelson morreu é conhecido por referência a um grande objeto móvel, isto é, o H.M.S. Victory. Determinar esse Local em termos de coordenadas absolutas exigiria conhecer os movimentos do navio e a hora precisa da morte, ambos passíveis de revisão, e o resultado careceria de relevância histórica e cultural.

Qualquer instância de E18 Coisa Física pode servir de sistema de referência para uma instância de E53 Local. Isto pode ser documentado por meio da propriedade P157 está em repouso relativamente a (fornece espaço de referência para).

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende propriedades quantificáveis que podem ser medidas por algum meio calibrado e que podem ser aproximadas por valores, isto é, pontos ou regiões num espaço matemático ou concetual, tais como números naturais ou reais, valores RGB, etc.

Uma instância de E54 Dimensão representa a grandeza empírica ou teoricamente derivada, incluindo as tolerâncias de precisão resultantes do método ou cálculo específico. A identidade de uma instância de E54 Dimensão depende do método da sua determinação, porque cada método pode produzir valores diferentes mesmo quando determina qualidades comparáveis. Por exemplo, a envergadura de um pássaro vivo ou morto é uma dimensão diferente. A datação por termoluminescência e a datação por reidroxilação [RHX] são dimensões diferentes de distância temporal em relação ao presente, mesmo que ambas visem datar o mesmo objeto. O método de determinação deve ser expresso por meio da propriedade P2 tem tipo (é tipo de). Note-se que termos simples como «diâmetro» ou «comprimento» são normalmente insuficientes para descrever inequivocamente uma dada dimensão. Em contrapartida, «extensão linear máxima» pode ser suficiente.

As propriedades da classe E54 Dimensão permitem exprimir a aproximação numérica dos valores das instâncias de E54 Dimensão, adequada à precisão do método de determinação aplicado. Se a respetiva grandeza pertencer a um espaço não discreto segundo as leis da física, como as distâncias espaciais, recomenda-se registá-las como aproximações por intervalos ou regiões de indeterminação que englobem os valores verdadeiros presumidos. Por exemplo, um comprimento de 5 cm pode ser registado como 4,5-5,5 cm, de acordo com a precisão da respetiva observação. Note-se que a comparabilidade de valores descritos em unidades diferentes depende de forma crítica da representação como regiões de valores.

As aproximações numéricas em instâncias arcaicas de E58 Unidade de Medida usadas em registos históricos devem ser preservadas. Os equivalentes correspondentes ao conhecimento atual devem ser registados como instâncias adicionais de E54 Dimensão, conforme apropriado.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende conceitos denotados por termos de tesauros e vocabulários controlados usados para caracterizar e classificar instâncias das classes do CIDOC CRM. As instâncias de E55 Tipo representam conceitos, em contraste com as instâncias de E41 Designação, que são usadas para dar nome a instâncias das classes do CIDOC CRM.

E55 Tipo fornece uma interface para ontologias e tesauros específicos de domínio. Estes podem ser representados no CIDOC CRM como subclasses de E55 Tipo, formando hierarquias de termos, isto é, instâncias de E55 Tipo ligadas através de P127 tem termo mais genérico (tem termo mais específico): E55 Tipo. Tais hierarquias podem ser alargadas com propriedades adicionais.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe é uma especialização de E55 Tipo e compreende as línguas naturais no sentido de conceitos.

Este tipo é usado categoricamente no modelo sem referência a instâncias dele, isto é, o modelo não prevê a descrição de instâncias de instâncias de E56 Língua, por exemplo, «instâncias de mandarim».

Recomenda-se o uso de códigos e terminologia acordados internacional ou nacionalmente para denotar instâncias de E56 Língua, tais como os definidos na ISO 639-3:2007 e versões posteriores.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe é uma especialização de E55 Tipo e compreende os conceitos de materiais.

As instâncias de E57 Material podem denotar propriedades da matéria antes da sua utilização, durante a sua utilização, e enquanto incorporada num objeto, tais como pó de ultramarino, pasta de têmpera, betão armado. Peças discretas de matérias-primas conservadas em museus, como tijolos, folhas de tecido, pedaços de metal, devem ser modeladas individualmente da mesma forma que outros objetos. Peças discretas usadas ou processadas, como as pedras do templo de Nefertiti, devem ser modeladas como partes (cf. P46 é composto de (forma parte de): E18 Coisa Física).

Este tipo é usado categoricamente no modelo sem referência a instâncias dele, isto é, o modelo não prevê a descrição de instâncias de instâncias de E57 Material, por exemplo, «instâncias de ouro».

Recomenda-se o uso de códigos e terminologia acordados internacional ou nacionalmente.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe é uma especialização de E55 Tipo e compreende os tipos de unidades de medida: pés, polegadas, centímetros, litros, lúmenes, etc.

Este tipo é usado categoricamente no modelo, sem referência a instâncias dele, isto é, o modelo não prevê a descrição de instâncias de instâncias de E58 Unidade de Medida, por exemplo, «instâncias de cm».

Devem usar-se, sempre que possível, as unidades do Sistema Internacional (SI) ou termos não-SI internacionalmente reconhecidos, tais como os definidos pela ISO80000:2009. As unidades de medida arcaicas usadas em registos históricos devem ser preservadas.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende os nascimentos de seres humanos. E67 Nascimento é um evento biológico centrado no contexto em que as pessoas vêm à vida. (E63 Início da Existência compreende a vinda à vida de qualquer ser vivo.)

Gémeos, trigémeos, etc., são trazidos à vida pela mesma instância de E67 Nascimento. A introdução do evento E67 Nascimento como elemento de documentação permite descrever uma variedade de relações familiares num modelo simples. Extensões adequadas podem descrever mais pormenores e a complexidade da maternidade desde o advento da medicina moderna. Neste modelo, o pai biológico não é visto como um participante necessário no E67 Nascimento.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende as mortes de seres humanos.

Se uma pessoa for morta, a sua morte deve ser instanciada tanto como E69 Morte quanto como E7 Atividade. A morte ou o perecimento de outros seres vivos deve ser documentado como instâncias de E64 Fim da Existência.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe geral compreende instâncias discretas e identificáveis de E77 Item Persistente que são documentadas como unidades únicas, que consistem em matéria ou dependem de ser suportadas por matéria, e que se caracterizam por uma estabilidade relativa. Podem ser produtos intelectuais ou coisas físicas. Podem, por exemplo, ter uma forma física sólida, uma codificação eletrónica, ou podem ser um conceito ou estrutura lógica.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende os itens materiais ou imateriais aos quais se podem aplicar instâncias de E30 Direito, como o direito de propriedade ou de uso. Isto é geralmente válido para todas as instâncias de E18 Coisa Física. No caso das instâncias de E28 Objeto Concetual, contudo, a identidade de uma instância de E28 Objeto Concetual ou o modo do seu uso pode ser demasiado ambígua para estabelecer com fiabilidade instâncias de E30 Direito, como no caso dos táxones e das inspirações. A propriedade de sociedades é atualmente considerada fora do âmbito do CIDOC CRM.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta classe compreende ações realizadas intencionalmente por instâncias de E39 Agente que resultam em mudanças de estado nos sistemas culturais, sociais ou físicos documentados. Esta noção inclui ações complexas, compostas e de longa duração, como a construção de um povoamento ou uma guerra, bem como ações simples e breves, como a abertura de uma porta.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Objeto Proposicional
- Comment: Esta classe compreende itens imateriais, incluindo, entre outros, histórias, enredos, prescrições processuais, algoritmos, leis da física ou imagens que são, ou representam nalgum sentido, conjuntos de proposições sobre coisas reais ou imaginárias, e que são documentados como unidades únicas ou servem de tema de discurso.

Esta classe compreende também itens que são «sobre» algo no sentido de um assunto. Em sentido mais amplo, esta classe inclui expressões de valor psicológico, como arte não figurativa e temas musicais. No entanto, itens concetuais como tipos e classes não são instâncias de E89 Objeto Proposicional. Isto não deve ser confundido com a definição de um tipo, que é, de facto, uma instância de E89 Objeto Proposicional.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Objeto Simbólico
- Comment: Esta classe compreende símbolos identificáveis e qualquer agregação de símbolos, tais como caracteres, identificadores, sinais de trânsito, emblemas, textos, conjuntos de dados, imagens, partituras musicais, objetos multimédia, código de programas informáticos ou fórmulas matemáticas, que tenham uma estrutura objetivamente reconhecível e que sejam documentados como unidades únicas.

Inclui conjuntos de signos de qualquer natureza, que podem servir para designar algo ou para comunicar algum conteúdo proposicional. Uma instância de E90 Objeto Simbólico pode ou não ter um significado específico — por exemplo, uma cadeia de caracteres arbitrária.

Nalguns casos, o conteúdo de uma instância de E90 Objeto Simbólico pode ser inteiramente representado por um modelo de conteúdo digital serializado, tal como uma sequência de caracteres codificados em ASCII, um documento XML ou HTML, ou uma imagem TIFF. A propriedade P3 tem nota e a sua subpropriedade P190 tem conteúdo simbólico permitem descrever esse modelo de conteúdo. Para desambiguar qual o nível simbólico que é o suporte do significado, pode usar-se a propriedade P3.1 tem tipo para especificar a codificação (por exemplo, «bit», «carácter latino», pixel RGB).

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade é um contentor para todas as descrições informais sobre um objeto que não tenham sido expressas em termos de construções do CIDOC CRM.

Em particular, capta a caracterização do próprio item, as suas estruturas internas, aparência, etc.

Tal como a propriedade P2 tem tipo (é tipo de), esta propriedade é consequência do foco restrito do CIDOC CRM. O objetivo não é captar, de forma estruturada, tudo o que se pode dizer sobre um item; de facto, o formalismo do CIDOC CRM não é considerado suficiente para exprimir tudo o que se pode dizer. A boa prática exige o uso de campos de nota distintos para diferentes aspetos de uma caracterização. A propriedade P3.1 tem tipo, de P3 tem nota, permite diferenciar notas específicas, por exemplo, «construção», «decoração», etc.

Um item pode ter muitas notas, mas cada nota está associada a um item específico.

---

## 30. `P82_at_some_time_within` — CIDOC-CRM (data_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P82_at_some_time_within)

**English (official source)**
- Label: at some time within
- Comment: This property describes the maximum period of time within which an E52 Time-Span falls. Since Time-Spans may not have precisely known temporal extents, the CIDOC CRM supports statements about the minimum and maximum temporal extents of Time-Spans. This property allows a Time-Span’s maximum temporal extent (i.e. its outer boundary) to be assigned an E61 Time Primitive value. Time Primitives are treated by the CIDOC CRM as application or system specific date intervals, and are not further analysed. If different sources of evidence justify different maximum extents without contradicting each other, the resulting intersection of all these extents will be the best estimate. This should be taken into account for information integration.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a eu lieu durant
- Comment: Cette propriété décrit la période maximale au sein de laquelle se situe un intervalle temporel. Les intervalles temporels pouvant ne pas avoir une étendue temporelle connue avec précision, le CIDOC CRM permet de formuler des affirmations sur les étendues temporelles minimale et maximale des intervalles temporels. Cette propriété permet d'attribuer à l'étendue temporelle maximale d'un intervalle temporel (c'est-à-dire sa limite extérieure) une valeur de Primitive temporelle. Les primitives temporelles sont traitées par le CIDOC CRM comme des intervalles de dates propres à une application ou à un système, et ne font l'objet d'aucune analyse plus poussée. Si différentes sources de preuves justifient des étendues maximales différentes sans se contredire, l'intersection résultante de toutes ces étendues constituera la meilleure estimation. Il convient d'en tenir compte lors de l'intégration d'informations.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade descreve o período de tempo máximo dentro do qual se enquadra um E52 Período de Tempo. Uma vez que os Períodos de Tempo podem não ter extensões temporais precisamente conhecidas, o CIDOC CRM permite afirmações sobre as extensões temporais mínima e máxima dos Períodos de Tempo. Esta propriedade permite atribuir à extensão temporal máxima de um Período de Tempo (isto é, o seu limite exterior) um valor de E61 Primitivo Temporal. Os Primitivos Temporais são tratados pelo CIDOC CRM como intervalos de datas específicos de uma aplicação ou sistema, e não são analisados mais aprofundadamente. Se fontes de evidência diferentes justificarem extensões máximas diferentes sem se contradizerem entre si, a interseção resultante de todas essas extensões será a melhor estimativa. Isto deve ser tido em conta na integração de informação.

---

## 33. `P90_has_value` — CIDOC-CRM (data_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P90_has_value)

**English (official source)**
- Label: has value
- Comment: This property allows an instance of E54 Dimension to be approximated by an instance of E60 Number primitive.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour valeur
- Comment: Cette propriété permet d'approximer une instance de Dimension au moyen d'une instance de la primitive Nombre.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade permite que uma instância de E54 Dimensão seja aproximada por uma instância de E60 Primitivo Numérico.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade liga uma instância de E69 Morte à instância de E21 Pessoa que morreu.

Uma instância de E69 Morte pode envolver várias pessoas, por exemplo no caso de uma batalha ou de um desastre.

Não se destina a ser usada com material geral de história natural, apenas com pessoas.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade liga uma instância particular de E72 Objeto Jurídico às instâncias de E30 Direito a que está sujeita.

O Direito é detido por uma instância de E39 Agente, conforme descrito por P75 possui (é possuído por).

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade associa uma instância de E90 Objeto Simbólico a uma parte sua que é, ela própria, uma instância de E90 Objeto Simbólico, como fragmentos de textos ou recortes de uma imagem.

Esta propriedade é transitiva e assimétrica.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade identifica a instância de E24 Coisa Física Elaborada pelo Ser Humano que veio a existir como resultado da instância de E12 Produção.

A identidade de uma instância de E24 Coisa Física Elaborada pelo Ser Humano não é definida pela sua matéria, mas pela sua existência como sujeito de documentação. Uma E12 Produção pode resultar na criação de várias instâncias de E24 Coisa Física Elaborada pelo Ser Humano.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade associa uma instância de E55 Tipo a outra instância de E55 Tipo com um significado mais genérico.

Permite organizar as instâncias de E55 Tipo em hierarquias. Corresponde ao sentido de «termo mais genérico genérico (broader term generic, BTG)», tal como definido na ISO 25964-2:2013 (International Organization for Standardization 2013).

Esta propriedade é transitiva. Esta propriedade é assimétrica.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade descreve a participação ativa de uma instância de E39 Agente numa instância de E7 Atividade.

Implica responsabilidade causal ou legal. A propriedade P14.1 no papel de, da propriedade, especifica a natureza da participação de um Agente.

---

## 45. `P14_has_abridger` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_abridger)

**English (official source)**
- Label: has abridger
- Comment: Subproperty of P14_carried_out_by, restricted to the role of abridging a text (MARC Relator "abr" -- http://id.loc.gov/vocabulary/relators/abr). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). For example, the instance of F28_Expression_Creation that produces the abridged English version of "Murder on the Orient Express" (as published by HarperCollins, LRMoo's own official example) has abridger the person who produced that shortened version -- a role distinct from the original author of the full text.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour abréviateur
- Comment: Sous-propriété de P14_carried_out_by, restreinte au rôle d'abréviation du texte (MARC Relator "abr" -- http://id.loc.gov/vocabulary/relators/abr). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Par exemple, l'instance de F28_Expression_Creation qui produit la version abrégée en anglais de "Murder on the Orient Express" (telle que publiée par HarperCollins, exemple officiel de LRMoo) a pour abréviateur la personne qui a réalisé cette version raccourcie -- un rôle distinct de celui de l'auteur original du texte complet.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como abreviador
- Comment: Subpropriedade de P14_carried_out_by, restrita ao papel de abreviar um texto (MARC Relator «abr» — http://id.loc.gov/vocabulary/relators/abr). Declarada seguindo o próprio método oficial de CIDOC-CRM para as propriedades «.1» (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Por exemplo, a instância de F28_Expression_Creation que produz a versão abreviada em inglês de «Murder on the Orient Express» (tal como publicada pela HarperCollins, exemplo oficial do próprio LRMoo) tem como abreviador a pessoa que produziu essa versão reduzida — um papel distinto do autor original do texto completo.

---

## 46. `P14_has_original_author` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_original_author)

**English (official source)**
- Label: has original author
- Comment: Subproperty of P14_carried_out_by, restricted to the role of author of the original text (MARC Relator "aut" -- http://id.loc.gov/vocabulary/relators/aut). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). For example, the instance of F27_Work_Creation corresponding to the conception of the novel "Le Rouge et le Noir" has original author Stendhal -- a responsibility that remains unique and is not repeated for every later Expression or Manifestation of the work.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour auteur original
- Comment: Sous-propriété de P14_carried_out_by, restreinte au rôle d'auteur du texte original (MARC Relator "aut" -- http://id.loc.gov/vocabulary/relators/aut). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Par exemple, l'instance de F27_Work_Creation qui correspond à la conception du roman "Le Rouge et le Noir" a pour auteur original Stendhal -- une responsabilité qui reste unique et ne se répète pas à chaque Expression ou Manifestation ultérieure de l'œuvre.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como autor original
- Comment: Subpropriedade de P14_carried_out_by, restrita ao papel de autor do texto original (MARC Relator «aut» — http://id.loc.gov/vocabulary/relators/aut). Declarada seguindo o próprio método oficial de CIDOC-CRM para as propriedades «.1» (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Por exemplo, a instância de F27_Work_Creation correspondente à conceção do romance «Le Rouge et le Noir» tem como autor original Stendhal — uma responsabilidade que permanece única e não se repete para cada Expressão ou Manifestação posterior da obra.

---

## 47. `P14_has_publisher` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_publisher)

**English (official source)**
- Label: has publisher
- Comment: Subproperty of P14_carried_out_by, restricted to the role of commercial publisher/printer responsible for publishing or producing a manifestation or item (MARC Relator "pbl" -- http://id.loc.gov/vocabulary/relators/pbl, verified July 8, 2026: "A person or organization responsible for publishing, releasing, or issuing a resource."). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Distinct from P14_has_scientific_editor: this property covers the commercial/material responsibility for publishing, the other the intellectual responsibility for the text's content. Applies to F30_Manifestation_Creation and F32_Item_Production_Event. For example, the instance of F30_Manifestation_Creation that establishes the 1927 critical edition of Stendhal's "Le Rouge et le Noir" has publisher Le Divan, the Paris publishing house responsible for publication and printing -- see decisions/fr/informe-activite-editoriale-scientifique.md.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour éditeur commercial
- Comment: Sous-propriété de P14_carried_out_by, restreinte au rôle d'éditeur/imprimeur commercial responsable de la publication ou de la production d'une manifestation ou d'un exemplaire (MARC Relator "pbl" -- http://id.loc.gov/vocabulary/relators/pbl, vérifié le 8 juillet 2026 : "A person or organization responsible for publishing, releasing, or issuing a resource."). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Distincte de P14_has_scientific_editor : cette propriété couvre la responsabilité commerciale/matérielle de publication, l'autre la responsabilité intellectuelle sur le contenu du texte. S'applique à F30_Manifestation_Creation et F32_Item_Production_Event. Par exemple, l'instance de F30_Manifestation_Creation qui établit l'édition critique de 1927 du "Rouge et le Noir" de Stendhal a pour éditeur commercial Le Divan, la maison d'édition parisienne responsable de la publication et de l'impression -- voir decisions/fr/informe-activite-editoriale-scientifique.md.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como editor comercial
- Comment: Subpropriedade de P14_carried_out_by, restrita ao papel de editor/impressor comercial responsável por publicar ou produzir uma manifestação ou exemplar (MARC Relator «pbl» — http://id.loc.gov/vocabulary/relators/pbl, verificado a 8 de julho de 2026: «A person or organization responsible for publishing, releasing, or issuing a resource.»). Declarada seguindo o próprio método oficial de CIDOC-CRM para as propriedades «.1» (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Distinta de P14_has_scientific_editor: esta propriedade cobre a responsabilidade comercial/material da publicação, a outra a responsabilidade intelectual sobre o conteúdo do texto. Aplica-se a F30_Manifestation_Creation e a F32_Item_Production_Event. Por exemplo, a instância de F30_Manifestation_Creation que estabelece a edição crítica de 1927 de «Le Rouge et le Noir» de Stendhal tem como editor comercial Le Divan, a editora parisiense responsável pela publicação e impressão — ver decisions/fr/informe-activite-editoriale-scientifique.md.

---

## 48. `P14_has_scientific_editor` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_scientific_editor)

**English (official source)**
- Label: has scientific editor
- Comment: Subproperty of P14_carried_out_by, restricted to the role of scientific responsibility in editorially establishing a version of a work (revising the text, writing a preface or critical apparatus) (MARC Relator "edt" -- http://id.loc.gov/vocabulary/relators/edt, verified July 8, 2026: "A person, family, or organization contributing to a resource by revising or elucidating the content, e.g., adding an introduction, notes, or other critical matter. An editor may also prepare a resource for production, publication, or distribution."). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Applies, by domain subsumption (E7_Activity), to F30_Manifestation_Creation and to any standalone E7_Activity linked to F5_Item/D1_Digital_Object via P16_used_specific_object. For example, the instance of F30_Manifestation_Creation that establishes the 1927 critical edition of Stendhal's "Le Rouge et le Noir" has scientific editor Henri Martineau, who revised the text and wrote the preface -- distinct from the publisher (see P14_has_publisher) who was commercially and materially responsible for the same manifestation -- see decisions/fr/informe-activite-editoriale-scientifique.md.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour éditeur scientifique
- Comment: Sous-propriété de P14_carried_out_by, restreinte au rôle de responsabilité scientifique dans l'établissement éditorial d'une version d'une œuvre (révision du texte, rédaction de préface ou d'apparat critique) (MARC Relator "edt" -- http://id.loc.gov/vocabulary/relators/edt, vérifié le 8 juillet 2026 : "A person, family, or organization contributing to a resource by revising or elucidating the content, e.g., adding an introduction, notes, or other critical matter. An editor may also prepare a resource for production, publication, or distribution."). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). S'applique, par subsomption de domaine (E7_Activity), à F30_Manifestation_Creation et à toute E7_Activity autonome liée à F5_Item/D1_Digital_Object via P16_used_specific_object. Par exemple, l'instance de F30_Manifestation_Creation qui établit l'édition critique de 1927 du "Rouge et le Noir" de Stendhal a pour éditeur scientifique Henri Martineau, qui a révisé le texte et rédigé la préface -- distinct de l'éditeur commercial (voir P14_has_publisher) responsable, commercialement et matériellement, de la même manifestation -- voir decisions/fr/informe-activite-editoriale-scientifique.md.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como editor científico
- Comment: Subpropriedade de P14_carried_out_by, restrita ao papel de responsabilidade científica no estabelecimento editorial de uma versão de uma obra (rever o texto, redigir um prefácio ou aparato crítico) (MARC Relator «edt» — http://id.loc.gov/vocabulary/relators/edt, verificado a 8 de julho de 2026: «A person, family, or organization contributing to a resource by revising or elucidating the content, e.g., adding an introduction, notes, or other critical matter. An editor may also prepare a resource for production, publication, or distribution.»). Declarada seguindo o próprio método oficial de CIDOC-CRM para as propriedades «.1» (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Aplica-se, por subsunção de domínio (E7_Activity), a F30_Manifestation_Creation e a qualquer E7_Activity autónoma ligada a F5_Item/D1_Digital_Object através de P16_used_specific_object. Por exemplo, a instância de F30_Manifestation_Creation que estabelece a edição crítica de 1927 de «Le Rouge et le Noir» de Stendhal tem como editor científico Henri Martineau, que reviu o texto e redigiu o prefácio — distinto do editor comercial (ver P14_has_publisher), responsável comercial e material pela mesma manifestação — ver decisions/fr/informe-activite-editoriale-scientifique.md.

---

## 49. `P14_has_translator` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P14_has_translator)

**English (official source)**
- Label: has translator
- Comment: Subproperty of P14_carried_out_by, restricted to the role of translation (MARC Relator "trl" -- http://id.loc.gov/vocabulary/relators/trl). Declared following CIDOC-CRM's own official method for ".1" properties (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). For example, the instance of F28_Expression_Creation producing the German version "Mord im Orientexpress" of an Agatha Christie novel (LRMoo's own official example) has translator the person who carried out that translation -- distinct from the original author of the English text.

**Français (reference) _(label: official, comment: official)_**
- Label: a pour traducteur
- Comment: Sous-propriété de P14_carried_out_by, restreinte au rôle de traduction (MARC Relator "trl" -- http://id.loc.gov/vocabulary/relators/trl). Déclarée selon la méthode officielle du CIDOC-CRM pour les propriétés ".1" (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Par exemple, l'instance de F28_Expression_Creation qui produit la version allemande "Mord im Orientexpress" d'un roman d'Agatha Christie (exemple officiel de LRMoo) a pour traducteur la personne qui a réalisé cette traduction -- distincte de l'auteure originale du texte anglais.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como tradutor
- Comment: Subpropriedade de P14_carried_out_by, restrita ao papel de tradução (MARC Relator «trl» — http://id.loc.gov/vocabulary/relators/trl). Declarada seguindo o próprio método oficial de CIDOC-CRM para as propriedades «.1» (Encoding Rule 4, imports/vendor/cidoc-crm-7.1.3.rdf). Por exemplo, a instância de F28_Expression_Creation que produz a versão alemã «Mord im Orientexpress» de um romance de Agatha Christie (exemplo oficial do próprio LRMoo) tem como tradutor a pessoa que realizou essa tradução — distinta do autor original do texto em inglês.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: define partes típicas de
- Comment: Esta propriedade associa uma instância de E55 Tipo «A» a uma instância de E55 Tipo «B», quando itens do tipo «A» tipicamente fazem parte de itens do tipo «B», tais como «motores de automóvel» e «automóveis».

Permite organizar tipos em hierarquias com base num tipo que descreve uma parte típica de outro. Esta propriedade equivale a «termo mais genérico partitivo (broader term partitive, BTP)», tal como definido na ISO 2788, e a «broaderPartitive» em SKOS.

Esta propriedade não é transitiva. Esta propriedade é assimétrica.

---

## 52. `P150i_defines_typical_wholes_for` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P150i_defines_typical_wholes_for)

**English (official source)**
- Label: defines typical wholes for
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: official)_**
- Label: définit l’ensemble typique pour
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: define totalidades típicas para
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade descreve o uso de coisas materiais ou imateriais de uma forma essencial para a realização ou o resultado de uma instância de E7 Atividade.

Esta propriedade aplica-se tipicamente a ferramentas, instrumentos, moldes, matérias-primas e itens incorporados num produto. Implica que a presença do objeto em questão era uma condição necessária para a ação. Por exemplo, a atividade de escrever este texto exigiu o uso de um computador. Uma coisa imaterial pode ser usada se pelo menos um dos seus suportes estiver presente. Por exemplo, as ferramentas de software num computador.

Outro exemplo é o uso de um determinado nome por um determinado grupo de pessoas ao longo de um período para identificar uma coisa, como um povoamento. Neste caso, os suportes físicos desse nome são, no mínimo, as pessoas que compreendem o seu uso.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade descreve a atribuição de nome ou a identificação de qualquer item do mundo real por um nome ou qualquer outro identificador.

Esta propriedade destina-se a identificadores de uso geral, que fazem parte do mundo que o modelo pretende descrever, e não apenas a identificadores internos de base de dados específicos de um sistema técnico, a menos que estes últimos tenham também um uso mais geral fora do contexto técnico. Esta propriedade inclui, em particular, a identificação por expressões matemáticas, como sistemas de coordenadas usados para identificar instâncias de E53 Local. A propriedade não revela nada sobre quando, onde e por quem este identificador foi usado. Pode fazer-se uma representação mais detalhada usando o percurso totalmente desenvolvido (isto é, indireto) através de E15 Atribuição de Identificador.

Esta propriedade é um atalho para o percurso de E1 Entidade CRM através de P140i foi atribuído por, E15 Atribuição de Identificador, P37 atribuído a E42 Identificador de Objeto.

É também um atalho para o percurso de E1 Entidade CRM através de P1 é identificado por, E41 Designação, P139 tem forma alternativa a E41 Designação.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade descreve uma relação intencional entre uma instância de E7 Atividade e algum objetivo ou finalidade geral, descrito como uma instância de E55 Tipo.

Isto pode envolver atividades concebidas como preparação para algum tipo de atividade ou evento. P21 teve finalidade geral (foi finalidade de) difere de P20 teve finalidade específica (foi finalidade de) no facto de não implicar nenhum evento específico como finalidade.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade permite subtipificar entidades do CIDOC CRM — uma forma de especialização — através do uso de uma hierarquia terminológica, ou tesauro.

O CIDOC CRM pretende concentrar-se nas entidades e relações de alto nível necessárias para descrever estruturas de dados. Por conseguinte, não especializa as entidades para além do que é necessário para esse propósito imediato. No entanto, as entidades na hierarquia isA do CIDOC CRM podem ser especializadas em qualquer número de subentidades, que podem ser definidas na hierarquia de E55 Tipo. E41 Designação, por exemplo, pode ser especializada em «endereço de correio eletrónico», «número de telefone», «apartado postal», «URL», etc., nenhum dos quais figura explicitamente na hierarquia de classes do CIDOC CRM. Uma explicação abrangente sobre o refinamento de conceitos do CIDOC CRM através de E55 Tipo é dada na secção «About Types», dentro da secção «Specific Modelling Constructs» deste documento.

Esta propriedade é um atalho para o percurso de E1 Entidade CRM através de P41i foi classificado por, E17 Atribuição de Tipo, P42 atribuído a E55 Tipo.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade regista uma instância de E54 Dimensão de alguma instância de E70 Coisa.

No caso de a propriedade registada resultar de uma medição de uma instância de E18 Coisa Física, esta propriedade é um atalho do percurso mais desenvolvido, de E18 Coisa Física através de P39i foi medido por, E16 Medição, P40 dimensão observada, até E54 Dimensão.

Não fornece nenhuma informação sobre como e quando uma E54 Dimensão foi estabelecida, nem por quem. O conhecimento sobre uma instância de E54 Dimensão não tem de ser resultado de uma medição; pode ser o resultado da avaliação de dados ou de outra informação, o que deve ser documentado como uma instância de E13 Atribuição de Atributo.

Uma instância de E54 Dimensão é específica de uma instância de E70 Coisa.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade regista um E3 Estado Material para alguma instância de E18 Coisa Física.

Esta propriedade é um atalho do percurso mais desenvolvido, de E18 Coisa Física através de P34i foi avaliado por, E14 Avaliação de Estado, P35 identificou, até E3 Estado Material. Não fornece informação sobre como e quando o E3 Estado Material foi estabelecido, nem por quem.

Uma instância de E3 Estado Material é específica de uma instância de E18 Coisa Física.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade identifica as instâncias de E57 Materiais das quais é composta uma instância de E18 Coisa Física.

Todas as coisas físicas consistem em materiais físicos. P45 consiste em (está incorporado em) permite registar os diferentes materiais. P45 consiste em (está incorporado em) refere-se aqui ao material observado, em contraste com a matéria-prima consumida.

Um material, como uma liga teórica, pode não ter nenhuma instância física.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade associa uma instância de E18 Coisa Física a outra instância de Coisa Física que faz parte dela. A extensão espacial da parte componente está incluída na extensão espacial do todo.

Os elementos componentes, sendo eles próprios instâncias de E18 Coisa Física, podem ser posteriormente analisados em subcomponentes, criando assim uma hierarquia de decomposição em partes. Uma instância de E18 Coisa Física pode ser partilhada entre vários todos — por exemplo, dois edifícios podem partilhar uma parede comum. Esta propriedade não especifica quando nem durante quanto tempo um elemento componente esteve no respetivo todo. Se um componente não faz parte de um todo desde o início da sua existência, ou até ao fim da existência do todo, as classes E79 Adição de Parte e E90 Remoção de Parte podem ser usadas para documentar quando um componente passou a fazer parte de um determinado todo e/ou quando deixou de o ser. Durante o período em que faz parte do respetivo todo, o componente está totalmente contido no espaço que o todo ocupa.

Esta propriedade destina-se a descrever componentes específicos que são documentados individualmente, e não aspetos gerais. As descrições globais da estrutura de uma instância de E18 Coisa Física são captadas pela propriedade P3 tem nota.

As instâncias de E57 Material das quais é composta uma instância de E18 Coisa Física devem ser documentadas através de P45 consiste em (está incorporado em).

Esta propriedade é transitiva e assimétrica.

---

## 69. `P4_has_time-span` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P4_has_time-span)

**English (official source)**
- Label: has time-span
- Comment: This property associates an instance of E2 Temporal Entity with the instance of E52 Time-Span during which it was on-going. The associated instance of E52 Time-Span is understood as the real time-span during which the phenomena making up the temporal entity instance were active. More than one instance of E2 Temporal Entity may share a common instance of E52 Time-Span only if they come into being and end being due to identical declarations or events.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour intervalle temporel
- Comment: Cette propriété associe une instance d'Entité temporelle à l'instance d'Intervalle temporel pendant laquelle elle s'est déroulée. L'instance d'Intervalle temporel associée est comprise comme l'intervalle de temps réel durant lequel les phénomènes constituant l'instance d'entité temporelle étaient actifs. Plusieurs instances d'Entité temporelle ne peuvent partager une même instance d'Intervalle temporel que si elles commencent et cessent d'exister en raison de déclarations ou d'événements identiques.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade associa uma instância de E2 Entidade Temporal à instância de E52 Período de Tempo durante a qual esteve em curso. A instância associada de E52 Período de Tempo entende-se como o período de tempo real durante o qual estiveram ativos os fenómenos que constituem a instância da entidade temporal. Mais do que uma instância de E2 Entidade Temporal só pode partilhar uma instância comum de E52 Período de Tempo se ambas surgirem e terminarem devido a declarações ou eventos idênticos.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade regista a localização permanente prevista de uma instância de E19 Objeto Físico no momento de validade do registo ou base de dados que contém a afirmação que usa esta propriedade.

P54 tem localização permanente atual (é localização permanente atual de) é semelhante a P55 tem localização atual (atualmente detém). No entanto, indica o E53 Local atualmente reservado para um objeto, como o local de armazenamento permanente ou um local de exposição permanente. O objeto pode ser temporariamente retirado da localização permanente, por exemplo quando é usado em exposições temporárias ou emprestado a outra instituição. O objeto pode, na realidade, nunca chegar a estar localizado na sua localização permanente.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade regista a localização de uma instância de E19 Objeto Físico no momento de validade do registo ou base de dados que contém a afirmação que usa esta propriedade.

Esta propriedade é uma especialização de P53 tem localização anterior ou atual (é localização anterior ou atual de). Indica que a instância de E53 Local associada à instância de E19 Objeto Físico é a localização atual do objeto. A propriedade não permite indicar durante quanto tempo o objeto esteve na localização atual.

Esta propriedade é um atalho. Uma representação mais detalhada pode recorrer ao percurso totalmente desenvolvido (isto é, indireto), de E19 Objeto Físico, através de P25i foi deslocado por, E9 Deslocação, P26 deslocado para, até E53 Local, se e somente se esta Deslocação for a mais recente.

---

## 75. `P67_refers_to` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P67_refers_to)

**English (official source)**
- Label: refers to
- Comment: This property documents that an instance of E89 Propositional Object makes a statement about an instance of E1 CRM Entity. P67 refers to (is referred to by) has the P67.1 has type link to an instance of E55 Type. This is intended to allow a more detailed description of the type of reference. This differs from P129 is about (is subject of), which describes the primary subject or subjects of the instance of E89 Propositional Object.

**Français (reference) _(label: official, comment: working translation)_**
- Label: renvoie à
- Comment: Cette propriété documente le fait qu'une instance d'Objet propositionnel formule une affirmation à propos d'une instance d'Entité CRM. Renvoie à (fait l'objet d'un renvoi de) possède le lien P67.1 a pour type vers une instance de Type. Ce lien est destiné à permettre une description plus détaillée du type de renvoi. Cela diffère de a pour sujet (est le sujet de), qui décrit le ou les sujets principaux de l'instance d'Objet propositionnel.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade documenta que uma instância de E89 Objeto Proposicional faz uma afirmação sobre uma instância de E1 Entidade CRM. P67 refere-se a (é referido por) tem a ligação P67.1 tem tipo a uma instância de E55 Tipo. Isto destina-se a permitir uma descrição mais detalhada do tipo de referência. Isto difere de P129 é sobre (é assunto de), que descreve o assunto ou assuntos primários da instância de E89 Objeto Proposicional.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade associa uma ou mais instâncias de E33 Objeto Linguístico a uma instância de E56 Língua na qual está, pelo menos parcialmente, expressa.

Os Objetos Linguísticos são compostos numa ou várias línguas humanas. Esta propriedade permite documentar essas línguas.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade descreve a localização espacial de uma instância de E4 Período.

A instância relacionada de E53 Local deve ser vista como uma aproximação mais ampla da área geométrica dentro da qual ocorreram os fenómenos que caracterizam o período em questão, ver abaixo. P7 teve lugar em (testemunhou) não transmite nenhum significado além do posicionamento espacial (frequentemente na superfície da terra). Por exemplo, pode dizer-se que o período «Revolução Francesa» teve lugar em «França em 1789»; o período «vitoriano» pode dizer-se que teve lugar na «Grã-Bretanha entre 1837 e 1901» e nas suas colónias, bem como noutras partes da Europa e da América do Norte. Uma instância de E4 Período pode ter lugar em vários locais não contíguos e não sobrepostos.

Qualquer local onde algo aconteceu inclui a projeção espacial do acontecimento, dada no mesmo sistema de referência geométrico. Por exemplo, o HMS Victory, como local da morte de Lord Nelson, inclui a localização do seu corpo em relação ao casco do HMS Victory no momento da sua morte, como a localização mais precisa da sua morte. Pela definição de P161 tem projeção espacial, uma instância de E4 Período tem lugar em todas as suas projeções espaciais para os respetivos sistemas de referência, isto é, instâncias de E53 Local. Por conseguinte, esta propriedade implica o percurso mais desenvolvido, de E4 Período através de P161 tem projeção espacial, E53 Local, P89 está contido em, até E53 Local, onde ambos os locais são definidos no mesmo sistema de referência geométrico. A relação entre uma instância de E53 Local e o seu sistema de referência pode ser convenientemente documentada por meio da propriedade P157 está em repouso relativamente a (fornece espaço de referência para).

Algo que aconteceu num determinado local também pode ser considerado como tendo acontecido num local mais pequeno dentro dele: por exemplo, é razoável dizer que o assassinato de César teve lugar em Roma, mas também no Fórum Romano, e mais precisamente na Cúria. É característico que diferentes fontes históricas usem precisões variáveis nestas afirmações, sem que isso implique contradição entre elas. Isto pode dever-se à falta de conhecimento ou à relevância da precisão para a finalidade da afirmação. Na integração de informação, a afirmação mais precisa melhora o conhecimento global.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade descreve a relação de inclusão entre duas instâncias de E52 Período de Tempo.

Esta propriedade sustenta a noção de que a extensão temporal de uma instância de E52 Período de Tempo se enquadra dentro da extensão temporal de outra instância de E52 Período de Tempo. Trata apenas da contenção temporal, sem implicar nenhuma ligação contextual entre as duas instâncias de E52 Período de Tempo. Esta propriedade é transitiva e reflexiva.

---

## 83. `P91_has_unit` — CIDOC-CRM (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/cidoc-crm/P91_has_unit)

**English (official source)**
- Label: has unit
- Comment: This property shows the type of unit an instance of E54 Dimension was expressed in.

**Français (reference) _(label: official, comment: working translation)_**
- Label: a pour unité de mesure
- Comment: Cette propriété indique le type d'unité dans lequel une instance de Dimension a été exprimée.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade indica o tipo de unidade em que foi expressa uma instância de E54 Dimensão.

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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: *(no official label existed in this language — not part of this review)*
- Comment: Esta propriedade liga uma instância do evento E67 Nascimento a uma instância de E21 Pessoa no papel de descendente.

Gémeos, trigémeos, etc., são trazidos à vida pela mesma instância de E67 Nascimento. Não se destina a ser usada com material geral de história natural, apenas com pessoas. Não existe um método explícito para modelar a conceção e a gestação, exceto através de extensões.

---

## 87. `D13_Digital_Information_Carrier` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D13_Digital_Information_Carrier)

**English (official source)**
- Label: Digital Information Carrier
- Comment: This class comprises all instances of E84 Information Carrier that are explicitly designed to be used as persistent digital physical carriers of instances of D1 Digital Object. An instance of D13 Digital Information Carrier may or may not contain information, e.g., an empty diskette.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Support d'information numérique
- Comment: Cette classe comprend toutes les instances d'E84 Support d'information explicitement conçues pour servir de supports physiques numériques persistants d'objets numériques. Un support d'information numérique peut contenir de l'information ou non, par exemple une disquette vierge.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Suporte de Informação Digital
- Comment: Esta classe compreende todas as instâncias de E84 Suporte de Informação que são explicitamente concebidas para serem usadas como suportes físicos digitais persistentes de instâncias de Objeto Digital. Uma instância de Suporte de Informação Digital pode ou não conter informação — por exemplo, uma disquete vazia.

---

## 88. `D1_Digital_Object` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D1_Digital_Object)

**English (official source)**
- Label: Digital Object
- Comment: This class comprises identifiable immaterial items that can be represented as sets of bit sequences, such as data sets, e-texts, images, audio or video items, software, etc., and are documented as single units. Any change in the bit sequence results in a new instance of D1 Digital Object. Any aggregation of instances of D1 Digital Object into a whole treated as a single unit is also regarded as an instance of D1 Digital Object. This means that for instance, the content of a DVD, an XML file on it, and an element of this file, are regarded as distinct instances of D1 Digital Object, mutually related by the P106 is composed of (forms part of) property. In the case of embedded metadata, the documentalist must take care to distinguish the identity of the object including the metadata from the identity of the included content described by the metadata. A D1 Digital Object does not depend on a specific physical carrier, and it can exist on one or more carriers simultaneously.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Objet numérique
- Comment: Cette classe comprend les éléments immatériels identifiables pouvant être représentés comme des ensembles de séquences de bits, tels que des jeux de données, des textes numériques, des images, des éléments audio ou vidéo, des logiciels, etc., et documentés comme des unités uniques. Tout changement dans la séquence de bits produit une nouvelle instance d'objet numérique. Toute agrégation d'objets numériques en un ensemble traité comme une unité unique est également considérée comme un objet numérique. Cela signifie, par exemple, que le contenu d'un DVD, un fichier XML qu'il contient, et un élément de ce fichier, sont considérés comme des objets numériques distincts, reliés entre eux par la propriété est composé de (forme partie de). Dans le cas de métadonnées incorporées, le documentaliste doit veiller à distinguer l'identité de l'objet incluant les métadonnées de l'identité du contenu inclus que ces métadonnées décrivent. Un objet numérique ne dépend d'aucun support physique particulier, et peut exister sur un ou plusieurs supports simultanément.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Objeto Digital
- Comment: Esta classe compreende itens imateriais identificáveis que podem ser representados como conjuntos de sequências de bits, tais como conjuntos de dados, textos eletrónicos, imagens, itens áudio ou vídeo, software, etc., e que são documentados como unidades únicas. Qualquer alteração na sequência de bits resulta numa nova instância de Objeto Digital. Qualquer agregação de instâncias de Objeto Digital num todo tratado como uma única unidade é também considerada uma instância de Objeto Digital. Isto significa que, por exemplo, o conteúdo de um DVD, um ficheiro XML nele contido e um elemento desse ficheiro são considerados instâncias distintas de Objeto Digital, mutuamente relacionadas pela propriedade `P106_is_composed_of` (`P106i_forms_part_of`). No caso de metadados incorporados, o documentalista deve ter o cuidado de distinguir a identidade do objeto que inclui os metadados da identidade do conteúdo incluído descrito por esses metadados. Um Objeto Digital não depende de um suporte físico específico e pode existir em um ou vários suportes simultaneamente.

---

## 89. `D2_Digitization_Process` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D2_Digitization_Process)

**English (official source)**
- Label: Digitization Process
- Comment: This class comprises events that result in the creation of instances of D9 Data Object that represent the appearance (for instance, light reflection properties), form or recorded inner structure of an instance of E18 Physical Thing such as paper documents, statues, buildings, paintings, biological objects etc. Such methods are typically called “imaging techniques”. A particular case is the analogue-to-digital conversion of audiovisual material. This class represents the transition from a material item to an immaterial representation of a relevant spatial distribution of local physical properties on the material item (in the case of audio material item, also along the respective sound track) Subsequent processing steps of the output of digitization processes that preserve or improve the relevant spatial correlations with the digitized object or a part of it are regarded as instances of D3 Formal Derivation.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Processus de numérisation
- Comment: Cette classe comprend les événements qui aboutissent à la création d'objets de données représentant l'apparence (par exemple, les propriétés de réflexion de la lumière), la forme ou la structure interne enregistrée d'une chose matérielle telle qu'un document papier, une statue, un bâtiment, une peinture, un objet biologique, etc. De telles méthodes sont généralement appelées « techniques d'imagerie ». La conversion analogique-numérique de matériel audiovisuel en constitue un cas particulier. Cette classe représente le passage d'un objet matériel à une représentation immatérielle d'une distribution spatiale pertinente des propriétés physiques locales de cet objet matériel (dans le cas d'un objet matériel sonore, également le long de la piste sonore correspondante). Les étapes de traitement ultérieures du résultat des processus de numérisation, qui préservent ou améliorent les corrélations spatiales pertinentes avec l'objet numérisé ou une partie de celui-ci, sont considérées comme des instances de D3 Dérivation formelle.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Processo de Digitalização
- Comment: Esta classe compreende eventos que resultam na criação de instâncias de Objeto de Dados que representam a aparência (por exemplo, propriedades de reflexão da luz), a forma ou a estrutura interna registada de uma Coisa Física, tal como documentos em papel, estátuas, edifícios, pinturas, objetos biológicos, etc. Estes métodos são tipicamente designados «técnicas de imagiologia» (imaging techniques). Um caso particular é a conversão analógico-digital de material audiovisual. Esta classe representa a transição de um item material para uma representação imaterial de uma distribuição espacial relevante de propriedades físicas locais sobre o item material (no caso de material áudio, também ao longo da respetiva pista sonora). As etapas de processamento subsequentes do resultado dos processos de digitalização que preservam ou melhoram as correlações espaciais relevantes com o objeto digitalizado, ou com uma parte dele, são consideradas instâncias de D3 Derivação Formal.

---

## 90. `D7_Digital_Machine_Event` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D7_Digital_Machine_Event)

**English (official source)**
- Label: Digital Machine Event
- Comment: This class comprises events that happen on physical digital devices following a human activity that intentionally caused its immediate or delayed initiation and results in the creation of a new instance of D1 Digital Object on behalf of the human actor. The input of a D7 Digital Machine Event may be parameter settings and/or data to be processed. Some D7 Digital Machine Events may form part of a wider E65 Creation event. In this case, all machine output of the partial events is regarded as creation of the overall activity.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Événement de machine numérique
- Comment: Cette classe comprend les événements qui se produisent sur des dispositifs numériques physiques à la suite d'une activité humaine ayant intentionnellement provoqué leur déclenchement, immédiat ou différé, et qui aboutissent à la création d'un nouvel objet numérique pour le compte de l'actant humain. L'entrée d'un événement de machine numérique peut consister en des réglages de paramètres et/ou des données à traiter. Certains événements de machine numérique peuvent s'inscrire dans un événement de création plus large. Dans ce cas, l'ensemble des sorties machine des événements partiels est considéré comme relevant de la création de l'activité globale.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Evento de Máquina Digital
- Comment: Esta classe compreende eventos que ocorrem em dispositivos digitais físicos na sequência de uma atividade humana que causou intencionalmente o seu início imediato ou diferido, e que resultam na criação de uma nova instância de Objeto Digital em nome do agente humano. A entrada de um Evento de Máquina Digital pode consistir em definições de parâmetros e/ou dados a processar. Alguns Eventos de Máquina Digital podem fazer parte de um E65 Criação mais amplo. Neste caso, toda a saída da máquina correspondente aos eventos parciais é considerada como criação da atividade global.

---

## 91. `D9_Data_Object` — CRMdig (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/D9_Data_Object)

**English (official source)**
- Label: Data Object
- Comment: This class comprises instances of D1 Digital Object that are the result of measurements or other observations and / or their algorithmic evaluation in the form of structured data, such as encoded formal propositions, CSV files (“comma separated values”) or equivalent representations. If an instance of D1 Digital Object contains the value set of an instance of E54 Dimension, such as the primary data from an instance of S21 Measurement, this association can be documented with the property L61 contains value set of (has value set representation).

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Objet de données
- Comment: Cette classe comprend les objets numériques qui résultent de mesures ou d'autres observations et/ou de leur évaluation algorithmique sous forme de données structurées, telles que des propositions formelles codées, des fichiers CSV (« valeurs séparées par des virgules ») ou des représentations équivalentes. Si un objet numérique contient l'ensemble des valeurs d'une dimension, comme les données primaires issues d'une mesure, cette association peut être documentée au moyen de la propriété `L61_contains_value_set_of` (`L61i_has_value_set_representation`).

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Objeto de Dados
- Comment: Esta classe compreende instâncias de Objeto Digital que são o resultado de medições ou outras observações e/ou da sua avaliação algorítmica sob a forma de dados estruturados, tais como proposições formais codificadas, ficheiros CSV («comma separated values») ou representações equivalentes. Se uma instância de Objeto Digital contiver o conjunto de valores de uma instância de E54 Dimensão, como os dados primários de uma instância de S21 Medição, esta associação pode ser documentada por meio da propriedade `L61_contains_value_set_of` (`L61i_has_value_set_representation`).

---

## 92. `L11_had_output` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L11_had_output)

**English (official source)**
- Label: had output
- Comment: This property associates an instance of D7 Digital Machine Event with an instance of D1 Digital Object which is the output of the activity.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a eu pour sortie
- Comment: Cette propriété associe un événement de machine numérique à l'objet numérique qui constitue le résultat de cette activité.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: teve como saída
- Comment: Esta propriedade associa um Evento de Máquina Digital a um Objeto Digital que é o resultado da atividade.

---

## 93. `L11i_was_output_of` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L11i_was_output_of)

**English (official source)**
- Label: was output of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été la sortie de
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: foi a saída de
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: armazena
- Comment: Esta propriedade associa um Suporte de Informação Digital ao Objeto Digital que nele está armazenado.

---

## 95. `L19i_is_stored_on` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L19i_is_stored_on)

**English (official source)**
- Label: is stored on
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: est stocké sur
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: está armazenado em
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: digitalizou
- Comment: Esta propriedade associa um Processo de Digitalização a uma Coisa Física que é uma coisa material.

---

## 97. `L1i_was_digitized_by` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L1i_was_digitized_by)

**English (official source)**
- Label: was digitized by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été numérisée par
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: foi digitalizada por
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: contém o conjunto de valores de
- Comment: Esta propriedade associa um Objeto de Dados a uma E54 Dimensão, no caso de o primeiro conter o conjunto de valores da respetiva dimensão em formato digital.

---

## 99. `L61i_has_value_set_representation` — CRMdig (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://www.cidoc-crm.org/extensions/crmdig/L61i_has_value_set_representation)

**English (official source)**
- Label: has value set representation
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a pour représentation de l'ensemble de valeurs
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como representação do conjunto de valores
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Obra
- Comment: Esta classe compreende as ideias intelectuais distintas veiculadas por criações artísticas e intelectuais, tais como poemas, narrativas ou composições musicais. Uma Obra é o resultado de um processo intelectual de uma ou várias pessoas. É inerente à noção de obra a existência de realizações reconhecíveis dessa obra sob a forma de uma ou várias expressões. As obras são frequentemente consideradas terminadas e distintas, por exemplo quando assim são declaradas pelo seu criador, ou com base na elaboração ou na coerência lógica do seu conteúdo. No entanto, uma obra pode ser reconhecida como existente ainda que inacabada, por exemplo quando os seus criadores, deliberada ou acidentalmente, nunca chegaram a concluir explicitamente uma expressão particular, mas deixaram expressões parciais. Na ausência de informação explícita sobre a conceção inicial — raramente disponível —, a primeira expressão criada constitui testemunho do início da existência de uma Obra. Uma Obra pode evoluir ao longo do tempo, por exemplo através de edições revistas. Uma Obra pode ser elaborada por um ou vários Agentes, simultaneamente, em paralelo, ou ao longo do tempo. Podem continuar a ser criadas novas expressões de uma Obra ao longo do tempo. Os limites de uma Obra nada têm a ver com o valor do feito intelectual, mas apenas com a predominância de um conceito. O objetivo principal desta classe é permitir reunir Expressões intelectualmente equivalentes, de modo a apresentar a um utilizador todas as alternativas disponíveis do mesmo conteúdo intelectual ou artístico.

---

## 101. `F27_Work_Creation` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F27_Work_Creation)

**English (official source)**
- Label: Work Creation
- Comment: This class comprises activities by which instances of F1 Work come into existence. An instance of F27 Work Creation can serve to document the period a work was coming into existence and the circumstances of it, when these are known. An instance of F27 Work Creation marks the initial creation of an instance of F1 Work through expressions or other externalisations that are sufficiently elaborated so that the characteristic conceptual identity of the work could be recognized as existing. In many cases this will coincide with the first known complete externalisation of an expression of the work. In other cases, the initial creation of an instance of F1 Work may be inferred from multiple, or later, expressions or other forms of evidence. For instance, commissioning of a work may explicitly be agreed on after the presentation of an already complete and detailed elaboration of the work that was not made public. Performances may be prior to written expressions, as in the case of Shakespeare’s works. The work, as an intellectual construction, may evolve from its initial creation onwards, until the last known expression of it. An instance of E39 Actor with which a work is associated through the chain of properties F1 Work. R16i was created by: F27 Work Creation. P14 carried out by (performed): E39 Actor corresponds to the notion of the “creator” of the work. In the situation where an expression of one instance of F1 Work serves as source material for the creation of the first expression of a new instance of F1 Work, the direct relationship between the works is indicated using the property R2 is derivative of (has derivative) between the two instances of F1 Work. The link to the specific source expression is indicated with the property P16 used specific object (was used for) using the path: F1 Work(1). R3 is realised in: F2 Expression(1). P16i was used for: F27 Work Creation. R16 created : F1 Work(2).

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Création de l'œuvre
- Comment: Cette classe comprend les activités par lesquelles des œuvres viennent à exister. Une création d'œuvre peut servir à documenter la période durant laquelle une œuvre est venue à exister, ainsi que les circonstances de cette venue à l'existence, lorsqu'elles sont connues. Une création d'œuvre marque la création initiale d'une œuvre au moyen d'expressions ou d'autres extériorisations suffisamment élaborées pour que l'identité conceptuelle caractéristique de l'œuvre puisse être reconnue comme existante. Dans de nombreux cas, cela coïncidera avec la première extériorisation complète connue d'une expression de l'œuvre. Dans d'autres cas, la création initiale d'une œuvre peut être déduite d'expressions multiples ou postérieures, ou d'autres formes de témoignage. Par exemple, la commande d'une œuvre peut avoir été explicitement convenue après la présentation d'une élaboration déjà complète et détaillée de l'œuvre, mais qui n'a pas été rendue publique. Des représentations peuvent précéder des expressions écrites, comme dans le cas des œuvres de Shakespeare. L'œuvre, en tant que construction intellectuelle, peut évoluer depuis sa création initiale jusqu'à sa dernière expression connue. Un actant auquel une œuvre est associée par la chaîne de propriétés `F1_Work → R16i_was_created_by → F27_Work_Creation → P14_carried_out_by → E39_Actor` correspond à la notion de « créateur » de l'œuvre. Lorsqu'une expression d'une œuvre sert de matériau source pour la création de la première expression d'une nouvelle œuvre, la relation directe entre les deux œuvres est indiquée au moyen de la propriété `R2_is_derivative_of` (`R2i_has_derivative`) entre les deux œuvres. Le lien vers l'expression source spécifique est indiqué au moyen de la propriété `P16_used_specific_object` (`P16i_was_used_for`), selon le chemin : `F1_Work(1) → R3_is_realised_in → F2_Expression(1) → P16i_was_used_for → F27_Work_Creation → R16_created → F1_Work(2)`.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Criação da Obra
- Comment: Esta classe compreende as atividades pelas quais as Obras vêm a existir. Uma Criação da Obra pode servir para documentar o período durante o qual uma Obra estava a vir a existir, bem como as circunstâncias desse processo, quando são conhecidas. Uma Criação da Obra assinala a criação inicial de uma Obra através de expressões ou outras exteriorizações suficientemente elaboradas para que a identidade concetual característica da obra possa ser reconhecida como existente. Em muitos casos, isto coincidirá com a primeira exteriorização completa conhecida de uma expressão da obra. Noutros casos, a criação inicial de uma Obra pode ser inferida a partir de expressões múltiplas ou posteriores, ou de outras formas de evidência. Por exemplo, a encomenda de uma obra pode ter sido explicitamente acordada após a apresentação de uma elaboração já completa e detalhada da obra que não tinha sido tornada pública. As representações podem ser anteriores às expressões escritas, como no caso das obras de Shakespeare. A obra, enquanto construção intelectual, pode evoluir desde a sua criação inicial até à sua última expressão conhecida. Um Agente ao qual uma obra está associada através da cadeia de propriedades `F1_Work → R16i_was_created_by → F27_Work_Creation → P14_carried_out_by → E39_Actor` corresponde à noção de «criador» da obra. Na situação em que uma expressão de uma Obra serve como material de origem para a criação da primeira expressão de uma nova Obra, a relação direta entre as duas obras é indicada por meio da propriedade `R2_is_derivative_of` (`R2i_has_derivative`) entre as duas Obras. A ligação à expressão de origem específica é indicada por meio da propriedade `P16_used_specific_object` (`P16i_was_used_for`), seguindo o percurso: `F1_Work(1) → R3_is_realised_in → F2_Expression(1) → P16i_was_used_for → F27_Work_Creation → R16_created → F1_Work(2)`.

---

## 102. `F28_Expression_Creation` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F28_Expression_Creation)

**English (official source)**
- Label: Expression Creation
- Comment: This class comprises activities that result in instances of F2 Expression coming into existence. An instance of F2 Expression is considered to be created when it is captured on a carrier other than the creator’s brain. Although F2 Expression is an abstract entity, a conceptual object, the creation of an expression inevitably also affects the physical world: when you scribble the first draft of a poem on a sheet of paper, you produce an instance of F3 Manifestation and an instance of F5 Item. F28 Expression Creation is a subclass of E12 Production because the recording of the expression causes a physical modification of the E18 Physical Thing that serves as the carrier. The creation of an instance of F2 Expression coincides with the creation of the first instance of F3 Manifestation that R4 embodies (is embodied in) this instance of F2 Expression. The P2 has type (is type of) property can be used to specify the type of the instance of F28 Expression Creation (i.e., activities such as translating, revising, or arranging music are types of creation process). The type of the process is distinct from the type of result even though the typology frequently used for instances of the resulting F2 Expressions may imply the category of the instance of the F28 Expression Creation. An instance of F28 Expression Creation may use as source material one or more specific instances of F2 Expression. When the source expression is documented this is also expressed by the property R76 is derivative of (has derivative) .

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Création de l'expression
- Comment: Cette classe comprend les activités qui ont pour résultat la venue à l'existence d'expressions. Une expression est considérée comme créée lorsqu'elle est fixée sur un support autre que le cerveau de son créateur. Bien qu'une expression soit une entité abstraite, un objet conceptuel, la création d'une expression affecte inévitablement aussi le monde physique : lorsqu'on griffonne le premier jet d'un poème sur une feuille de papier, on produit à la fois une manifestation et un exemplaire. La création d'expression est une sous-classe de production, car l'enregistrement de l'expression entraîne une modification physique de la chose matérielle qui sert de support. La création d'une expression coïncide avec la création de la première manifestation qui incarne (est incarnée dans) cette expression. La propriété a pour type (est le type de) peut être utilisée pour préciser le type de création d'expression concerné (par exemple, traduire, réviser ou arranger une œuvre musicale sont des types de processus de création). Le type du processus est distinct du type de son résultat, même si la typologie fréquemment utilisée pour les expressions résultantes peut suggérer la catégorie de la création d'expression correspondante. Une création d'expression peut utiliser comme matériau source une ou plusieurs expressions spécifiques. Lorsque l'expression source est documentée, cela s'exprime également au moyen de la propriété `R76_is_derivative_of` (`R76i_has_derivative`).

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Criação da Expressão
- Comment: Esta classe compreende as atividades que resultam na vinda à existência de Expressões. Uma Expressão é considerada criada quando é fixada num suporte diferente do cérebro do seu criador. Ainda que a Expressão seja uma entidade abstrata, um objeto concetual, a criação de uma expressão afeta inevitavelmente também o mundo físico: quando se rabisca o primeiro rascunho de um poema numa folha de papel, produz-se simultaneamente uma Manifestação e um Exemplar. A Criação da Expressão é uma subclasse de Produção, porque o registo da expressão provoca uma modificação física da Coisa Física que serve de suporte. A criação de uma Expressão coincide com a criação da primeira Manifestação que a encarna (está encarnada em) essa Expressão. A propriedade tem tipo (é tipo de) pode ser usada para especificar o tipo da Criação da Expressão (por exemplo, traduzir, rever ou arranjar uma peça musical são tipos de processo de criação). O tipo do processo é distinto do tipo do seu resultado, ainda que a tipologia frequentemente usada para as Expressões resultantes possa sugerir a categoria da Criação da Expressão correspondente. Uma Criação da Expressão pode utilizar como material de origem uma ou várias Expressões específicas. Quando a expressão de origem está documentada, isto é também expresso por meio da propriedade `R76_is_derivative_of` (`R76i_has_derivative`).

---

## 103. `F2_Expression` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F2_Expression)

**English (official source)**
- Label: Expression
- Comment: This class comprises the intellectual or artistic realisations of Works in the form of identifiable immaterial objects, such as texts, poems, jokes, musical or choreographic notations, movement pattern, sound pattern, images, multimedia objects, or any combination of such forms. The substance of F2 Expression is signs. An Expression is the outcome of the intellectual or creative process of realizing a Work. Subsequent expressions conveying the same work may be created over time. Expressions do not depend on a specific physical carrier and can exist on one or more carriers simultaneously. As far as bibliographic practice is concerned, only instances of F2 Expression that are externalised on physical carriers other than both the creator’s brain and an auditor’s brain are taken into account. The form of F2 Expression is an inherent characteristic of the F2 Expression. Differences in form imply different Expressions (e.g., from text to spoken word, a transcript of a recording). Similarly, differences in language or means of performance imply different Expressions (e.g., translations or arrangements for different instruments). Thus, if a text is revised or modified, the result is considered to be a new F2 Expression. While theoretically any change in signs will result in a new Expression, conventionally the context and use will determine the rules for distinguishing among expressions. An instance of F2 Expression which includes spoken or written text may be multiply instantiated as an instance of E33 Linguistic Object. This allows for the association of the E56 Language of the text with the instance of F2 Expression by using the property P72 has language (is language of) .

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Expression
- Comment: Cette classe comprend les réalisations intellectuelles ou artistiques d'œuvres sous la forme d'objets immatériels identifiables, tels que des textes, des poèmes, des plaisanteries, des notations musicales ou chorégraphiques, des motifs de mouvement, des motifs sonores, des images, des objets multimédias, ou toute combinaison de ces formes. La substance d'une expression est constituée de signes. Une expression est le résultat du processus intellectuel ou créatif de réalisation d'une œuvre. Des expressions ultérieures véhiculant la même œuvre peuvent être créées au fil du temps. Les expressions ne dépendent d'aucun support physique particulier et peuvent exister sur un ou plusieurs supports simultanément. Du point de vue de la pratique bibliographique, seules sont prises en compte les expressions extériorisées sur un support physique autre que le cerveau du créateur ou celui d'un auditeur. La forme d'une expression est une caractéristique qui lui est inhérente. Des différences de forme impliquent des expressions différentes (par exemple, passer du texte à la parole, ou la transcription d'un enregistrement). De même, des différences de langue ou de moyen d'exécution impliquent des expressions différentes (par exemple, des traductions ou des arrangements pour des instruments différents). Ainsi, si un texte est révisé ou modifié, le résultat est considéré comme une nouvelle expression. Bien que, en théorie, tout changement dans les signes produise une nouvelle expression, ce sont conventionnellement le contexte et l'usage qui déterminent les règles permettant de distinguer les expressions entre elles. Une expression qui comporte un texte parlé ou écrit peut être instanciée conjointement comme un objet linguistique. Cela permet d'associer la langue du texte à l'expression au moyen de la propriété `P72_has_language` (`P72i_is_language_of`).

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Expressão
- Comment: Esta classe compreende as realizações intelectuais ou artísticas de Obras sob a forma de objetos imateriais identificáveis, tais como textos, poemas, anedotas, notações musicais ou coreográficas, padrões de movimento, padrões sonoros, imagens, objetos multimédia, ou qualquer combinação destas formas. A substância de uma Expressão são os signos. Uma Expressão é o resultado do processo intelectual ou criativo de realização de uma Obra. Podem ser criadas ao longo do tempo expressões posteriores que veiculem a mesma obra. As Expressões não dependem de um suporte físico específico e podem existir em um ou vários suportes simultaneamente. No que respeita à prática bibliográfica, apenas são tidas em conta as instâncias de Expressão exteriorizadas em suportes físicos distintos tanto do cérebro do criador como do de um ouvinte. A forma de uma Expressão é uma característica inerente à própria Expressão. Diferenças de forma implicam Expressões diferentes (por exemplo, passar de texto para palavra falada, ou a transcrição de uma gravação). Do mesmo modo, diferenças de língua ou de meio de execução implicam Expressões diferentes (por exemplo, traduções ou arranjos para instrumentos diferentes). Assim, se um texto é revisto ou modificado, o resultado é considerado uma nova Expressão. Embora, em teoria, qualquer alteração nos signos resulte numa nova Expressão, é convencionalmente o contexto e o uso que determinam as regras para distinguir entre expressões. Uma instância de Expressão que inclua texto falado ou escrito pode ser instanciada em simultâneo como um Objeto Linguístico. Isto permite associar a Língua do texto à Expressão por meio da propriedade `P72_has_language` (`P72i_is_language_of`).

---

## 104. `F30_Manifestation_Creation` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F30_Manifestation_Creation)

**English (official source)**
- Label: Manifestation Creation
- Comment: This class comprises the activities of selecting, arranging and presenting one or more instances of F2 Expression on a carrier or other persistent presentation means with the purpose of communicating it to some public. It includes the specification of the presentation as to sensory impression (such as visual appearance or audio rendition).

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Création de la manifestation
- Comment: Cette classe comprend les activités consistant à sélectionner, organiser et présenter une ou plusieurs expressions sur un support ou tout autre moyen de présentation durable, dans le but de les communiquer à un public. Elle inclut la spécification de la présentation du point de vue de l'impression sensorielle (telle que l'apparence visuelle ou le rendu sonore).

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Criação da Manifestação
- Comment: Esta classe compreende as atividades de selecionar, organizar e apresentar uma ou várias Expressões num suporte ou noutro meio de apresentação duradouro, com o objetivo de as comunicar a um público. Inclui a especificação da apresentação quanto à impressão sensorial (como o aspeto visual ou a execução sonora).

---

## 105. `F32_Item_Production_Event` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F32_Item_Production_Event)

**English (official source)**
- Label: Item Production Event
- Comment: This class comprises activities that result in one or more instances of F5 Item coming into existence. The production of a series of physical objects (printed books, scores, CDs, DVDs, CD-ROMs, etc.), producing a unique item (writing a manuscript on parchment, painting a watercolour, etc.), and the creation of a new copy of a file on an electronic carrier are all regarded as instances of F32 Item Production Event. For mass-produced items, the production process (no matter whether it is a book, a sound recording, a DVD, a cartographic resource, etc.) strives to produce items all as similar as possible to a prototype that displays all the features that all the copies of the publication should also display, which is reflected in the property R27 materialized: F3 Manifestation.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Événement de production de l'exemplaire
- Comment: Cette classe comprend les activités qui ont pour résultat la venue à l'existence d'un ou plusieurs exemplaires. La production d'une série d'objets physiques (livres imprimés, partitions, CD, DVD, CD-ROM, etc.), la production d'un exemplaire unique (rédaction d'un manuscrit sur parchemin, réalisation d'une aquarelle, etc.), ainsi que la création d'une nouvelle copie d'un fichier sur un support électronique, sont toutes considérées comme des événements de production d'exemplaire. Pour les exemplaires produits en série, le processus de production (qu'il s'agisse d'un livre, d'un enregistrement sonore, d'un DVD, d'une ressource cartographique, etc.) vise à produire des exemplaires aussi semblables que possible à un prototype présentant l'ensemble des caractéristiques que toutes les copies de la publication doivent également présenter, ce que reflète la propriété `R27_materialized: F3_Manifestation`.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Evento de Produção do Exemplar
- Comment: Esta classe compreende as atividades que resultam na vinda à existência de um ou vários Exemplares. A produção de uma série de objetos físicos (livros impressos, partituras, CDs, DVDs, CD-ROMs, etc.), a produção de um exemplar único (a redação de um manuscrito em pergaminho, a realização de uma aguarela, etc.), bem como a criação de uma nova cópia de um ficheiro num suporte eletrónico, são todas consideradas Eventos de Produção do Exemplar. No caso dos exemplares produzidos em série, o processo de produção (seja um livro, uma gravação sonora, um DVD, um recurso cartográfico, etc.) procura produzir exemplares tão semelhantes quanto possível a um protótipo que apresente todas as características que também devem apresentar todas as cópias da publicação, o que fica refletido na propriedade `R27_materialized: F3_Manifestation`.

---

## 106. `F3_Manifestation` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F3_Manifestation)

**English (official source)**
- Label: Manifestation
- Comment: This class comprises products rendering one or more Expressions. A Manifestation is defined by both the overall content and the form of its presentation. The substance of F3 Manifestation is not only signs, but also the manner in which they are presented to be consumed by users, including the kind of media adopted. An F3 Manifestation is the outcome of a publication process where one or more F2 Expressions are prepared for public dissemination, but it may also be a unique form created directly on some material carrier without the intent of being formally published. An instance of F3 Manifestation typically incorporates one or more instances of F2 Expression representing a distinct logical content and all additional input by a publisher such as text layout and cover design. Additionally an F3 Manifestation can be identified by the physical features for the medium of distribution, if applicable. For example, publications in the form of hard-cover and paperback editions would be two distinct instances of F3 Manifestation, even though authorial and editorial content are otherwise identical in both publications. In the case of industrial products such as printed books or music CDs, but also digital material, an instance of F3 Manifestation can be regarded as the prototype for all copies of it. In these cases, an instance of F3 Manifestation specifies all of the features or traits that instances of F5 Item display in order to be copies of a particular publication. In the case of industrial products, instances of F3 Manifestation are also instances of E99 Product Type, normally nowadays identified by characteristic identifiers such as ISBN numbers.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Manifestation
- Comment: Cette classe comprend les produits qui rendent une ou plusieurs expressions. Une manifestation se définit à la fois par le contenu global et par la forme de sa présentation. La substance d'une manifestation n'est pas seulement constituée de signes, mais aussi de la manière dont ceux-ci sont présentés pour être perçus par les usagers, y compris le type de média adopté. Une manifestation est le résultat d'un processus de publication au cours duquel une ou plusieurs expressions sont préparées en vue d'une diffusion publique, mais elle peut aussi consister en une forme unique créée directement sur un support matériel, sans intention de publication formelle. Une manifestation incorpore généralement une ou plusieurs expressions représentant un contenu logique distinct, ainsi que tout apport supplémentaire de l'éditeur, comme la mise en page du texte ou la conception de la couverture. Une manifestation peut en outre être identifiée par les caractéristiques physiques propres à son support de diffusion, le cas échéant. Par exemple, des publications sous forme d'éditions reliées et d'éditions brochées constitueraient deux manifestations distinctes, même si le contenu rédactionnel et éditorial est par ailleurs identique dans les deux publications. Dans le cas de produits industriels tels que des livres imprimés ou des CD musicaux, mais aussi de matériel numérique, une manifestation peut être considérée comme le prototype de tous ses exemplaires. Dans ces cas, une manifestation spécifie l'ensemble des caractéristiques ou traits que les exemplaires doivent présenter pour être considérés comme des copies d'une publication donnée. Dans le cas de produits industriels, les manifestations sont également des instances d'E99 Type de produit, aujourd'hui généralement identifiées par des identifiants caractéristiques tels que les numéros ISBN.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Manifestação
- Comment: Esta classe compreende os produtos que tornam efetivas uma ou várias Expressões. Uma Manifestação define-se tanto pelo conteúdo global como pela forma da sua apresentação. A substância de uma Manifestação não é feita apenas de signos, mas também da maneira como estes são apresentados para serem percebidos pelos utilizadores, incluindo o tipo de suporte adotado. Uma Manifestação é o resultado de um processo de publicação no qual uma ou várias Expressões são preparadas para difusão pública, mas pode também consistir numa forma única criada diretamente sobre um suporte material, sem intenção de publicação formal. Uma Manifestação incorpora tipicamente uma ou várias Expressões que representam um conteúdo lógico distinto, bem como qualquer contributo adicional do editor, como a paginação do texto ou o design da capa. Além disso, uma Manifestação pode ser identificada pelas características físicas próprias do seu suporte de distribuição, quando aplicável. Por exemplo, publicações em edição de capa dura e em edição de bolso constituiriam duas Manifestações distintas, ainda que o conteúdo de autoria e de edição seja, de resto, idêntico em ambas as publicações. No caso de produtos industriais, como livros impressos ou CDs de música, mas também de material digital, uma Manifestação pode ser considerada o protótipo de todos os seus exemplares. Nestes casos, uma Manifestação especifica todas as características ou traços que os Exemplares devem apresentar para serem cópias de uma publicação concreta. No caso de produtos industriais, as Manifestações são também instâncias de E99 Tipo de Produto, hoje normalmente identificadas por identificadores característicos, como os números ISBN.

---

## 107. `F5_Item` — LRMoo (class)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/F5_Item)

**English (official source)**
- Label: Item
- Comment: This class comprises physical objects (printed books, scores, CDs, DVDs, CD-ROMS, etc.) that were produced by (P186i) an industrial process involving a given instance of F3 Manifestation. As a result, all the instances of F5 Item associated with a given instance of F3 Manifestation are expected to carry the content defined in that instance of F3 Manifestation, although some or even all of them may happen to carry a content that significantly differs from it, due to either an accident in the course of industrial production, or subsequent physical modification or degradation. An instance of F5 Item that consists of a physical object or set of objects with clear physical boundaries is also an instance of E22 Human-Made Object. An instance of F5 Item that is stored on a part of a larger physical support (such as an electronic file among others on a disc) can also be considered to be an instance of E25 Human-Made Feature. The notion of F5 Item is only relevant with regard to the production process, from a bibliographic point of view. The physical units managed by cultural heritage institutions in their holdings are a distinct notion: a unit of holdings certainly can be equal to an instance of F5 Item, but it also can be either “bigger” than one (e.g., when two instances of F5 Item are bound together (in the case of printed books)), or “smaller” than one (e.g., for incomplete holdings, such as when only one CD from a two-CD set is held). From an operational point of view, cultural heritage institutions typically do not manage instances of F5 Item, but physical holdings units, instances of E19 Physical Object, although for libraries in most cases this is not significant because each item corresponds with a single unit. When this is not the case, the linkage between items and the units relevant for collection management can be recorded through the P46 is composed of (forms part of) property between instances of F5 Item and instances of E19 Physical Object. If needed, an instance of E19 Physical Object can be typed as a unit through the P2 has type (is type of) property.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: Exemplaire
- Comment: Cette classe comprend les objets physiques (livres imprimés, partitions, CD, DVD, CD-ROM, etc.) qui ont été produits par (P186i) un processus industriel impliquant une manifestation donnée. De ce fait, tous les exemplaires associés à une manifestation donnée sont censés porter le contenu défini par cette manifestation, bien qu'il puisse arriver que certains, voire tous, portent un contenu significativement différent, en raison soit d'un accident survenu au cours de la production industrielle, soit d'une modification ou d'une dégradation physique ultérieure. Un exemplaire constitué d'un objet physique ou d'un ensemble d'objets aux limites physiques clairement définies est également un objet élaboré par l'humain. Un exemplaire conservé sur une partie d'un support physique plus vaste (comme un fichier électronique parmi d'autres sur un disque) peut également être considéré comme une caractéristique élaborée par l'humain. La notion d'exemplaire n'est pertinente qu'au regard du processus de production, d'un point de vue bibliographique. Les unités physiques gérées par les institutions patrimoniales dans leurs fonds relèvent d'une notion distincte : une unité de fonds peut certes être égale à un exemplaire, mais elle peut aussi être « plus grande » qu'un exemplaire (par exemple lorsque deux exemplaires sont reliés ensemble, dans le cas de livres imprimés), ou « plus petite » qu'un exemplaire (par exemple pour des fonds incomplets, lorsque seul un CD d'un coffret de deux CD est conservé). D'un point de vue opérationnel, les institutions patrimoniales ne gèrent généralement pas des exemplaires, mais des unités physiques de fonds, des objets physiques, bien que pour les bibliothèques cela ne pose le plus souvent pas de difficulté, chaque exemplaire correspondant à une unité unique. Lorsque ce n'est pas le cas, le lien entre les exemplaires et les unités pertinentes pour la gestion des collections peut être enregistré au moyen de la propriété est composé de (forme partie de) entre un exemplaire et un objet physique. Si nécessaire, un objet physique peut être typé comme unité au moyen de la propriété a pour type (est le type de).

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: Exemplar
- Comment: Esta classe compreende os objetos físicos (livros impressos, partituras, CDs, DVDs, CD-ROMs, etc.) que foram produzidos por (P186i) um processo industrial que envolve uma determinada Manifestação. Por conseguinte, espera-se que todos os Exemplares associados a uma determinada Manifestação transportem o conteúdo definido nessa Manifestação, ainda que alguns, ou mesmo todos, possam transportar um conteúdo que dela difira significativamente, devido a um acidente ocorrido durante a produção industrial, ou a uma modificação ou degradação física posterior. Um Exemplar constituído por um objeto físico ou por um conjunto de objetos com limites físicos claros é também um Objeto Elaborado pelo Ser Humano. Um Exemplar armazenado numa parte de um suporte físico mais amplo (como um ficheiro eletrónico entre outros num disco) pode também ser considerado uma característica elaborada pelo ser humano. A noção de Exemplar só é pertinente relativamente ao processo de produção, do ponto de vista bibliográfico. As unidades físicas geridas pelas instituições de património cultural nos seus fundos constituem uma noção distinta: uma unidade de fundo pode certamente ser igual a um Exemplar, mas também pode ser «maior» do que um (por exemplo, quando dois Exemplares são encadernados juntos, no caso de livros impressos), ou «menor» do que um (por exemplo, em fundos incompletos, quando apenas um CD de um conjunto de dois é conservado). Do ponto de vista operacional, as instituições de património cultural normalmente não gerem Exemplares, mas sim unidades físicas de fundo, objetos físicos, embora para as bibliotecas isso na maioria dos casos não seja significativo, porque cada exemplar corresponde a uma única unidade. Quando não é esse o caso, a ligação entre os exemplares e as unidades pertinentes para a gestão da coleção pode ser registada por meio da propriedade é composto por (forma parte de) entre um Exemplar e um objeto físico. Se necessário, um objeto físico pode ser tipificado como unidade por meio da propriedade tem tipo (é tipo de).

---

## 108. `R16_created` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R16_created)

**English (official source)**
- Label: created
- Comment: This property associates the initial creation of a work and the instance of F1 Work that was created.

**Français (reference) _(label: working translation, comment: working translation)_**
- Label: a créé
- Comment: Cette propriété associe la création initiale d'une œuvre à l'œuvre ainsi créée.

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: criou
- Comment: Esta propriedade associa a criação inicial de uma obra à Obra assim criada.

---

## 109. `R16i_was_created_by` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R16i_was_created_by)

**English (official source)**
- Label: was created by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été créée par
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: foi criada por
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: criou
- Comment: Esta propriedade associa uma Expressão que foi exteriorizada durante uma determinada Criação da Expressão a esse evento de criação em particular. Uma Criação da Expressão cria uma expressão e cria também quaisquer expressões que sejam partes dessa expressão.

---

## 111. `R17i_was_created_by` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R17i_was_created_by)

**English (official source)**
- Label: was created by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été créée par
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: foi criada por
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: criou
- Comment: Esta propriedade associa a Manifestação que foi criada durante uma determinada Criação da Manifestação a essa instância de Criação da Manifestação.

---

## 113. `R24i_was_created_through` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R24i_was_created_through)

**English (official source)**
- Label: was created through
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été créée à travers
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: foi criada através de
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: materializou
- Comment: Esta propriedade associa um Evento de Produção do Exemplar ao conjunto de signos fornecidos pelo editor para serem veiculados por todos os exemplares produzidos, bem como a qualquer outra característica física prevista como parte integrante da Manifestação assim materializada.

---

## 115. `R27i_was_materialized_by` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R27i_was_materialized_by)

**English (official source)**
- Label: was materialized by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été matérialisée par
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: foi materializada por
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: produziu
- Comment: Esta propriedade associa um Evento de Produção do Exemplar a qualquer um dos exemplares produzidos.

---

## 117. `R28i_was_produced_by` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R28i_was_produced_by)

**English (official source)**
- Label: was produced by
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a été produit par
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: foi produzido por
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: é derivada de
- Comment: Esta propriedade associa uma Obra que modifica o conteúdo de outra Obra a esta última. Esta propriedade é transitiva, assimétrica e irreflexiva. Esta propriedade é equivalente ao percurso: `F1_Work(1) → R3_is_realised_in → F2_Expression(1) → R17i_was_created_by → F28_Expression_Creation → P16_used_specific_object → F2_Expression(2) → R3i_realises → F1_Work(2)`. Ou seja, `F1_Work(1) → R2_is_derivative_of → F1_Work(2)`, sem necessidade de especificar as expressões concretas envolvidas na derivação.

---

## 119. `R2i_has_derivative` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R2i_has_derivative)

**English (official source)**
- Label: has derivative
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a pour dérivée
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como derivada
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: realiza-se em
- Comment: Esta propriedade associa uma Expressão a uma Obra. Exprime a associação existente entre uma expressão e a obra veiculada por essa expressão. O nosso conhecimento factual sobre a forma como uma determinada obra se realizou historicamente em expressões é muitas vezes limitado. Por isso, esta propriedade permite exprimir a associação entre uma Expressão e a Obra veiculada por essa Expressão sem que seja necessário identificar as expressões concretas que fizeram parte de uma cadeia de derivação a partir da fonte.

---

## 121. `R3i_realises` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R3i_realises)

**English (official source)**
- Label: realises
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: réalise
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: realiza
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: encarna
- Comment: Esta propriedade associa uma Manifestação a uma ou várias Expressões que essa Manifestação torna efetivas. A manifestação dá forma à(s) expressão(ões) da maneira como devem ser apresentadas a um público, incluindo a especificação da impressão sensorial pretendida (como o aspeto visual ou a execução sonora).

---

## 123. `R4i_is_embodied_in` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R4i_is_embodied_in)

**English (official source)**
- Label: is embodied in
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: est incarnée dans
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: está encarnada em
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como parte
- Comment: Esta propriedade associa uma Manifestação a uma parte estrutural sua que é, ela própria, uma Manifestação. Esta propriedade é transitiva, assimétrica e irreflexiva.

---

## 125. `R71i_is_part_of` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R71i_is_part_of)

**English (official source)**
- Label: is part of
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: fait partie de
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: faz parte de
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: incorpora
- Comment: Esta propriedade associa uma Expressão a outra Expressão que é parte integrante da primeira, mas em que esta segunda realiza uma Obra diferente da primeira. Esta propriedade é transitiva, assimétrica e irreflexiva.

---

## 127. `R75i_is_incorporated_in` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R75i_is_incorporated_in)

**English (official source)**
- Label: is incorporated in
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: est incorporée dans
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: está incorporada em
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: é derivada de
- Comment: Esta propriedade associa uma Expressão a outra Expressão que foi a sua fonte, ou uma das suas fontes. Esta propriedade não é transitiva. É assimétrica e irreflexiva. Esta propriedade é também um atalho para o percurso completo: `F2_Expression(1) → P16i_was_used_for → F28_Expression_Creation → R17_created → F2_Expression(2)`.

---

## 129. `R76i_has_derivative` — LRMoo (object_property)

[Consult the official English entry →](https://www.cao-crm.eu/index-en.html#http://iflastandards.info/ns/lrm/lrmoo/R76i_has_derivative)

**English (official source)**
- Label: has derivative
- Comment: *(no English definition exists for this term)*

**Français (reference) _(label: working translation)_**
- Label: a pour dérivée
- Comment: *(no French definition/reference available)*

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como derivada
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

**Portuguese — PLEASE REVIEW / CORRECT BELOW**
- Label: tem como alternativa
- Comment: Esta propriedade associa uma Manifestação a outra Manifestação que exemplifica a mesma Expressão, quando as duas Manifestações podem ser usadas como alternativas entre si em contextos de utilização concretos. Esta propriedade é transitiva e simétrica. É irreflexiva. As manifestações alternativas podem ter a mesma forma física — por exemplo, publicações simultâneas em mercados diferentes. Mais frequentemente, a relação de alternativa estabelece-se quando as manifestações alternativas têm formas físicas diferentes, concebidas para permitir a utilização do mesmo conteúdo com equipamento de reprodução diferente (como uma versão em DVD e uma versão em Blu-ray da mesma gravação de vídeo). Esta propriedade é um atalho para o percurso entre uma Manifestação e outra Manifestação que estão ligadas através de `R4_embodies` (`R4i_is_embodied_in`) e do seu inverso, à mesma Expressão.

---
