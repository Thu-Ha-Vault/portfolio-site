---
title: >-
  Cytoplasm, Organelles, and the Nucleus: Endomembranes and the Origin of
  Mitochondria
type: article
tags:
  - article
  - biology
  - cell-biology
  - endosymbiosis
  - secretory-pathway
section: Sinh học
folder: Sinh học / Kiến thức chung / A - Sinh học tế bào
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Tế bào chất, bào quan
  và nhân tế bào (EN).md
url: /en/blog/te-bao-chat-bao-quan-va-nhan-te-bao/
topic: biology
updated: '2026-12-03'
date: '2026-12-03'
status: draft
order: 3
lang: en
translationUrl: /blog/te-bao-chat-bao-quan-va-nhan-te-bao/
translationTitle: >-
  Tế bào chất, bào quan và nhân: hệ nội màng và nguồn gốc nội cộng sinh của ti
  thể
description: >-
  Cytoplasm, organelles, and the nucleus: the secretory pathway, the signal
  hypothesis, evidence for endosymbiosis, and why mitochondria are
  semi-autonomous.
isIndex: false
---
The cytoplasm of a eukaryotic cell is made up of the cytosol and the organelles, and most organelles are membrane-bound compartments, each handling its own set of jobs. These compartments have two origins. The endoplasmic reticulum, the Golgi apparatus, lysosomes, and peroxisomes developed from the endomembrane system and exchange proteins in vesicles, while mitochondria and chloroplasts descend from bacteria that a host cell kept through endosymbiosis. The clearest trace of that second origin is a number: human mitochondrial DNA is 16,569 base pairs long and encodes only 13 proteins (Anderson et al., 1981), while about 99% of the 1,136 genes encoding mitochondrial proteins sit in the nucleus (Rath et al., 2021). This article is written for advanced high school biology students and first-year undergraduates, and it walks through Palade's experiment, the signal hypothesis, the evidence for endosymbiosis, the Asgard archaea, and the structure of the nucleus.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Endomembrane organelles (ER, Golgi, lysosomes, peroxisomes) have a single membrane, no DNA, and exchange material through transport vesicles.
- Secretory proteins move from the rough ER → Golgi → secretory granules → exocytosis; radiolabeled amino acids established this order (Palade, 1975).
- Proteins carry an "address label," the signal sequence; SRP brings the translating ribosome to the ER membrane (Blobel & Dobberstein, 1975; Walter & Blobel, 1982).
- Mitochondria and chloroplasts have a double membrane, circular DNA, and their own ribosomes because their ancestors were bacteria; the host cell is related to the Asgard archaea (Roger et al., 2017).
- Mitochondria are only "semi-autonomous": mtDNA encodes 13 proteins, and the remaining ~1,100 are encoded in the nucleus and imported through TOM/TIM.

</div>

## 1. Cytoplasm and organelles: why does a cell need "departments"?

The cytoplasm is everything between the plasma membrane and the nucleus. It consists of the cytosol, a protein-dense solution where most intermediary metabolism takes place, and the organelles suspended in it. In a prokaryotic cell, nearly every reaction happens in a single compartment. Eukaryotic cells are different: they divide their interior into many membrane-bound compartments, each with its own chemical makeup.

The most obvious reason is that opposing reactions can't share the same space. Lysosomes contain hydrolytic enzymes (hydrolases) that cut up proteins, nucleic acids, lipids, and sugars. These enzymes work best at acidic pH, around 4.5–5.0, which a V-ATPase proton pump in the lysosomal membrane maintains (Mindell, 2012). The cytosol is close to neutral. Because a membrane separates the two, the cell can build and break down molecules at the same time without digesting itself: if lysosomal enzymes leak into the cytosol, the neutral pH makes them far less active (Alberts et al., 2002).

The next question is where these compartments come from. There are two routes. The first is **differentiation from membranes**: the endomembrane system, which includes the nuclear envelope, ER, Golgi, lysosomes, endosomes, and secretory vesicles, is linked by transport vesicles. The second is **acquisition from outside**: mitochondria and chloroplasts were once free-living bacteria that another cell took in and that gradually became organelles (Archibald, 2015). Peroxisomes are a hybrid case. Their membrane comes from the ER, but their matrix proteins are imported directly from the cytosol.

**Table 1. Three groups of structures in the cytoplasm**

| Group | Examples | Membrane | Own DNA | Own ribosomes |
|---|---|---|---|---|
| Endomembrane system | ER, Golgi, lysosomes, vacuoles, nuclear envelope | single (the nuclear envelope is double) | no | no (ribosomes on the rough ER are cytosolic ribosomes) |
| Endosymbiotic organelles | mitochondria, chloroplasts | double | yes, circular | yes, close to the bacterial type |
| Membraneless structures | ribosomes, cytoskeleton, centrosome | none | no | — |

If you want to see the organelles in three dimensions, open the [interactive cell model](/en/blog/mo-hinh-te-bao-tuong-tac/) and click each part as you read. The chemical makeup of these compartments (proteins, lipids, nucleic acids) is covered in [part 1 of this series](/en/blog/thanh-phan-hoa-hoc-cua-te-bao/).

## 2. Pillar 1: the endomembrane system and the protein secretion line

### 2.1. Palade's experiment: tracking a protein

An acinar cell of the exocrine pancreas makes and secretes large amounts of digestive enzymes. George Palade and his colleagues chose this cell type to ask which compartments a secretory protein passes through, and in what order. They exposed cells briefly to radiolabeled amino acids (the "pulse"), switched them to medium with unlabeled amino acids (the "chase"), and took samples at different time points. Electron microscope autoradiographs showed newly made protein appearing first in the rough ER, then in the Golgi region, then in secretory granules, and finally leaving the cell by exocytosis (Palade, 1975).

```mermaid
flowchart TB
    A["Ribosomes on the rough ER<br/>synthesize protein"] --> B["ER lumen<br/>folding, glycosylation"]
    B --> C["Transport vesicles<br/>from ER exit sites"]
    C --> D["Golgi: cis → trans face<br/>modification, sorting"]
    D --> E["Secretory granules<br/>protein concentrated"]
    E --> F["Exocytosis<br/>into the pancreatic duct"]
```

The experiment turned a diagram into a measurable time series. The radioactive signal didn't show up everywhere at once; it moved through one compartment after another. It follows that cells with heavy secretory output should have a well-developed rough ER and Golgi, and pancreatic acinar cells do.

<div class="callout callout-example">
<p class="callout-title">Why the "chase" matters</p>

If cells received radioactive amino acids continuously, every compartment would gradually light up at the same time, and you couldn't tell which came first. The chase replaces labeled amino acids with ordinary ones, so only one "batch" of protein carries the label. Following that batch over time is like tracking a convoy of painted trucks on a highway: where the convoy is in each snapshot tells you the order of the stops. The "short label, then follow" design is still the basic framework of many protein-trafficking experiments today.

</div>

Palade's experiment had limits. It revealed the order of the compartments but not how a protein "chooses" its route. That question needed the biochemistry and molecular genetics of the 1970s.

### 2.2. The signal hypothesis: proteins carry an "address label"

Palade answered the "where." The "why" was still open. Ribosomes in the cytoplasm can be free or bound to the ER membrane. So what decides whether a ribosome attaches to the membrane?

Blobel and Dobberstein (1975) compared immunoglobulin light chains made by mouse myeloma cells. Chains made on membrane-bound ribosomes had lost a stretch at the N-terminus; when translated in a system without membranes, the chain kept that stretch and was longer. They proposed the signal hypothesis: the N-terminal stretch is a signal sequence that guides the growing polypeptide across the ER membrane and is then cut off. Walter and Blobel (1982) later identified the signal recognition particle (SRP), a ribonucleoprotein complex containing a 7S RNA that is required for protein translocation across the ER membrane.

```mermaid
flowchart TB
    A["Free ribosome begins translation"] --> B["Signal sequence emerges<br/>SRP binds, translation pauses"]
    B --> C["SRP binds the SRP receptor<br/>on the ER membrane"]
    C --> D["Ribosome moves to the translocon<br/>SRP leaves, translation resumes"]
    D --> E["Chain enters the ER lumen<br/>signal sequence is cleaved"]
```

This mechanism is called co-translational translocation. One consequence is that ribosomes don't "belong" to the ER. Free and membrane-bound ribosomes are the same kind; the mRNA being translated, specifically the signal sequence at the start of the protein, pulls the ribosome to the membrane (Alberts et al., 2002). Once translation ends, the ribosome leaves the membrane again.

Inside the rough ER lumen, proteins don't just pass through. This is where oligosaccharide chains are attached (glycosylation), disulfide bonds form, and folding is checked: misfolded proteins are held back and sent for degradation instead of moving on to the Golgi (Alberts et al., 2002).

<div class="callout callout-example">
<p class="callout-title">Changing a protein's address</p>

A signal sequence works like a label that can be moved to another protein. Attach an ER signal sequence to the start of a protein that normally stays in the cytosol, and that protein is sent into the ER; remove the signal sequence from a secretory protein, and the protein stays in the cytosol (Alberts et al., 2002).

</div>

The ER signal sequence is only one of many "address labels." Proteins headed for the nucleus, the mitochondria, or the ER use three different kinds of transport.

**Table 2. Three ways proteins enter compartments**

| Transport type | Example | State of the protein in transit | Source |
|---|---|---|---|
| Gated | cytosol → nucleus through nuclear pores | folded | Beck & Hurt (2017) |
| Transmembrane | cytosol → ER; cytosol → mitochondria through TOM/TIM | unfolded | Walter & Blobel (1982); Wiedemann & Pfanner (2017) |
| Vesicular | ER → Golgi → lysosomes or plasma membrane | inside a vesicle, never crosses a membrane | Glick & Nakano (2009) |

### 2.3. Golgi, lysosomes, and peroxisomes: where do these compartments "bud" from?

**Golgi.** The Golgi is a stack of flattened cisternae, with a cis face that receives material and a trans face that ships it out. The cis face receives vesicles from transitional regions of the ER (transitional ER, also called ER exit sites). These regions carry no ribosomes but are part of the rough ER, and they are where COPII-coated vesicles form (Glick & Nakano, 2009). There are two models for how proteins move through the cisternae. In the stable-compartment model, transport vesicles carry proteins from one cisterna to the next. In the cisternal maturation model, the cisternae themselves move from cis to trans and "mature" as enzymes are sent back to them. Glick and Nakano (2009) judge that cisternal maturation explains most of the data. In other words, a steady flow of vesicles from the ER keeps the Golgi going; it isn't a structure that forms once and then sits still.

**Lysosomes.** Lysosomal hydrolases are made on the rough ER like secretory proteins, then tagged with mannose 6-phosphate in the Golgi. In the trans-Golgi network, a receptor recognizes this tag and packages the enzymes into vesicles bound for endosomes and then lysosomes. When the tagging enzyme is broken by a mutation, the hydrolases are secreted instead of reaching the lysosome; this is the mechanism of I-cell disease (Alberts et al., 2002). Material to be digested reaches lysosomes by several routes: endocytosis through endosomes, phagocytosis, and autophagy, in which the cell wraps part of the cytosol or a damaged organelle in an autophagosome that then fuses with a lysosome to form an autolysosome.

**Peroxisomes.** A peroxisome is a single-membrane vesicle containing oxidative enzymes that produce H₂O₂ and catalase, which breaks H₂O₂ down. Peroxisomes were once thought to arise only by dividing on their own. Work in yeast showed that the ER contributes to peroxisome formation (Hoepfner et al., 2005). Van der Zand et al. (2012) went further: two biochemically distinct kinds of vesicles leave the ER and fuse to form a peroxisome, while matrix proteins are imported straight from the cytosol. So the peroxisome membrane comes from the ER, and the "furniture" inside is made on free ribosomes.

One peroxisomal enzyme has its own evolutionary story: urate oxidase, which oxidizes uric acid to allantoin. The urate oxidase gene lost its function in hominoids, meaning humans and the apes. In humans, chimpanzees, and orangutans, the gene was inactivated by the same nonsense mutation; in gibbons it was a separate event (Wu et al., 1992; Oda et al., 2002). As a result, blood uric acid is high in humans and the great apes (Oda et al., 2002). In germinating plant seeds, a specialized peroxisome called the glyoxysome converts stored fat into sugar (Alberts et al., 2002).

### 2.4. The smooth ER: jobs unrelated to secretion

The smooth ER is the part of the network without ribosomes. In liver cells, it holds cytochrome P450 enzymes that detoxify drugs and foreign compounds by making them more water-soluble; after phenobarbital treatment, the smooth ER in the liver expands markedly. In adrenal and gonadal cells, it is where steroid hormones are made from cholesterol. In muscle cells, a specialized smooth ER called the sarcoplasmic reticulum stores Ca²⁺ and releases it to trigger contraction (Alberts et al., 2002).

The ER also makes most membrane lipids. The phospholipids that form the bilayer described in [part 2 on cell membranes](/en/blog/mang-te-bao-va-trao-doi-chat-qua-mang/) are added to the cytosolic leaflet of the ER membrane and then travel with the vesicle flow to other membranes.

## 3. Pillar 2: endosymbiosis

### 3.1. From a bold proposal to standard theory

In 1967, Lynn Sagan (later Lynn Margulis) proposed that mitochondria, plastids, and the basal bodies of flagella were once free-living prokaryotic cells that entered another cell and stayed (Sagan, 1967). The 1967 paper put all three structures under one hypothesis; the molecular evidence that piled up later focused on mitochondria and plastids.

Once gene sequencing became common, the data supported a single origin for mitochondria, from an ancestor shared with a group of α-proteobacteria (Gray et al., 1999). For plastids, the ancestor was a cyanobacterium (Archibald, 2015).

### 3.2. Reading the evidence again

**Table 3. Mitochondria, chloroplasts, and bacteria compared**

| Feature | Mitochondria | Chloroplasts | Bacteria | Source |
|---|---|---|---|---|
| Membranes | double | double (plus a thylakoid system) | one plasma membrane (Gram-negative bacteria add an outer membrane) | Alberts et al. (2002) |
| Genome | circular DNA, small; 16,569 bp in humans | circular DNA | circular DNA | Anderson et al. (1981) |
| Ribosomes | 55S in mammals, highly divergent | close to the bacterial type | 70S | Kaushal et al. (2015); Amunts et al. (2015) |
| Initiating amino acid | N-formylmethionine | N-formylmethionine | N-formylmethionine | Galper (1974); Alberts et al. (2002) |
| Chloramphenicol sensitive | yes | yes | yes | mitochondria: Galper (1974), Cohen & Saneto (2012); chloroplasts, bacteria: Alberts et al. (2002) |
| Produced by | division of existing organelles | division of existing organelles | binary fission | Alberts et al. (2002) |

**Double membrane.** Both mitochondria and chloroplasts have two membranes. The common reading is that the double membrane reflects a bacterium being enclosed inside a host cell. But the detailed origin of each membrane is more complicated than the picture of "one engulfment, two membranes." That makes the double membrane suggestive evidence, not the strongest evidence.

**Genome.** The strongest evidence is in the DNA. The human mitochondrial genome is a circular DNA molecule 16,569 bp long that encodes 2 rRNAs, 22 tRNAs, and 13 proteins, with genes packed so tightly there is almost no space between them (Anderson et al., 1981). When the sequences are compared, these genes fall within the bacterial family tree, next to the α-proteobacteria (Gray et al., 1999).

**Ribosomes.** Mitochondrial ribosomes are bacterial in origin but have changed a great deal: in mammals the sedimentation coefficient is 55S, not 70S (Kaushal et al., 2015). The 3.5 Å structure of the human mitochondrial ribosome contains 80 proteins, 36 of them found only in mitochondria, plus 3 rRNA molecules; it translates just 13 essential proteins of the oxidative phosphorylation complexes (Amunts et al., 2015).

**Translation machinery.** In HeLa cells, mitochondrial proteins come from two synthesis systems. The cell's general system is inhibited by cycloheximide, while the mitochondrion's own system is inhibited by low concentrations of chloramphenicol and uses formylmethionyl-tRNA as its initiator tRNA, as bacteria do (Galper, 1974). Later work on patients with mutations in MTFMT, the enzyme that formylates Met-tRNA in mitochondria, showed that formylation is needed for efficient mitochondrial translation in humans (Tucker et al., 2011).

**Division.** Mitochondria and chloroplasts are never built from scratch; they arise by growth and division of existing organelles (Alberts et al., 2002).

### 3.3. "Semi-autonomous" in numbers

Mitochondria have their own DNA, ribosomes, and translation machinery. So why can't they live independently? The answer is in the gene count.

![(a) The 37 genes of human mitochondrial DNA by product type](/vault-assets/bv-03-te-bao-chat-bao-quan-va-nhan-te-bao-1-en-bfed562f.webp)
*Figure 1. (a) The 37 genes of human mitochondrial DNA by product type; (b) the number of genes encoding mitochondrial proteins located in mtDNA and in the nucleus, according to MitoCarta3.0 (1,136 genes, including the 13 mtDNA genes). Data: Anderson et al. (1981); Rath et al. (2021).*

MitoCarta3.0 lists 1,136 human genes encoding proteins that localize to mitochondria; about 99% of them are in the nucleus (Rath et al., 2021). Mitochondrial DNA kept only 13 protein-coding genes. Over the course of evolution, most genes of the ancestral bacterium were lost or moved to the nucleus. As a result, nearly every mitochondrial protein is translated on cytosolic ribosomes and then imported through the outer-membrane translocase TOM and the inner-membrane translocase TIM (Wiedemann & Pfanner, 2017). Kummer and Ban (2021) sum it up: although mitochondria carry their own genetic information, they depend heavily on nuclear-encoded proteins, even for expressing their own genes.

So "semi-autonomous" has a concrete meaning. Mitochondria copy their own DNA and translate 13 proteins themselves, but the DNA replication enzymes, the ribosomal proteins, and most components of the respiratory chain come from the nucleus.

<div class="callout callout-warning">
<p class="callout-title">A medical consequence: antibiotics and mitochondria</p>

Because mitochondrial translation still resembles the bacterial system, some antibiotics that target bacterial ribosomes also inhibit mitochondrial translation. Cohen and Saneto (2012) review the drugs in this class: many cause side effects even in healthy people, and some mutations make carriers more sensitive. The bacterial origin of mitochondria therefore has practical consequences for how drugs are used.

</div>

How many DNA molecules does each mitochondrion hold? The number depends on the cell type and the measurement method. In the human cell line A2780, mtDNA copies per mitochondrion ranged from 1 to 15, with a mean of 4.6, or about 500 copies per cell (Satoh & Kuroiwa, 1991). STED super-resolution microscopy showed that mtDNA is packed into nucleoids of fairly uniform size, about 100 nm, each holding on average about 1.4 mtDNA molecules (Kukat et al., 2011). Put simply, each mitochondrion has a few copies of mtDNA, and the number varies by cell type. Because mitochondria are inherited through the mother and exist in many copies, mitochondrial inheritance doesn't follow Mendel's laws, as discussed in [the article on extranuclear inheritance](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/).

### 3.4. Cristae, ATP synthase, and chemiosmotic theory

The inner mitochondrial membrane folds into cristae, which increase membrane area compared with a flat membrane. That area matters because it is where the electron transport chain and ATP synthase sit.

Mitchell (1961) proposed chemiosmotic theory: energy from electron transport is used to pump H⁺ across the inner membrane, from the matrix into the intermembrane space, creating an electrochemical gradient. H⁺ flows back into the matrix through ATP synthase, and that flow powers ATP synthesis. Kühlbrandt (2015) brings together cryo-EM structures showing how the respiratory chain complexes and ATP synthase are arranged on the cristae membrane; ATP synthase forms dimers that line up in rows along the cristae edges and help bend the membrane.

Cristae increase area, but that area only helps if the inner membrane is sealed and lets almost no H⁺ through except via ATP synthase. If the membrane is punctured, the gradient collapses. The energy from the electron transport chain is then lost as heat instead of becoming ATP. What chemiosmotic theory added is this mechanism, not the area itself.

The mitochondrial matrix contains the enzymes of the Krebs cycle and fatty acid β-oxidation, while fatty acid synthesis takes place mainly in the cytosol (Alberts et al., 2002). The link to photosynthesis and respiration in plants is covered in [the article on photosynthesis and respiration](/en/blog/quang-hop-va-ho-hap-o-thuc-vat/).

### 3.5. Who was the host? The Asgard archaea

If the mitochondrion was a bacterium, what cell "swallowed" it? In 2015, Spang et al. described Lokiarchaeota, a group of archaea reconstructed from metagenomic data from deep-sea sediment that carry many genes once thought to exist only in eukaryotes. Zaremba-Niedzwiedzka et al. (2017) expanded this into the Asgard superphylum; in phylogenetic analyses, eukaryotes sit close to this group, and many Asgard archaea have genes homologous to eukaryotic membrane-trafficking machinery such as Sec23/24 and TRAPP.

In 2020, Imachi et al. cultured an Asgard archaeon, *Candidatus* Prometheoarchaeum syntrophicum. The cells are small, about 550 nm, with no organelle-like structures but with long protrusions. The authors proposed an "entangle–engulf–endogenize" model: the host cell uses its protrusions to wrap around symbiotic bacteria before taking them fully inside.

```mermaid
flowchart TB
    A["1967 – Sagan<br/>organelles from prokaryotic cells"] --> B["1998 – Martin & Müller<br/>hydrogen hypothesis"]
    B --> C["1999 – Gray et al.<br/>mitochondria: one α-proteobacterial origin"]
    C --> D["2015 – Spang et al.<br/>Lokiarchaeota"]
    D --> E["2017 – Zaremba-Niedzwiedzka et al.<br/>Asgard superphylum"]
    E --> F["2020 – Imachi et al.<br/>Prometheoarchaeum cultured"]
```

The hydrogen hypothesis (Martin & Müller, 1998) holds that the original relationship was metabolic: the archaeal host needed hydrogen, and the bacterial symbiont released it. Whether the nucleus came first or the mitochondrion arrived first is still debated (Roger et al., 2017).

Chloroplasts arose through primary endosymbiosis, when a eukaryotic cell that already had mitochondria kept a cyanobacterium. In many algal groups, plastids were passed on again through secondary endosymbiosis: a eukaryotic cell engulfed another eukaryotic alga that already had a chloroplast (Archibald, 2015). The broader context of the origin of life is in [the article on the origin of life](/en/blog/su-phat-sinh-va-phat-trien-cua-su-song/).

## 4. The nucleus: control center and checkpoint

The previous two sections showed that most mitochondrial genes have "moved" into the nucleus. The nucleus therefore stores the information for almost every protein in the cell, including the proteins of the endosymbiotic organelles, and every mRNA must pass through the nuclear gates before it can be translated.

Most cells have one nucleus. Some have several: skeletal muscle fibers form when many myoblasts fuse (Horsley & Pavlath, 2004), and the mammalian liver contains many polyploid cells, some of which arise when cytokinesis is incomplete (Gentric & Desdouets, 2014). By contrast, mature mammalian red blood cells have no nucleus (Alberts et al., 2002).

**Nuclear envelope.** The nucleus is enclosed by a double membrane, and the outer membrane is continuous with the ER. The nuclear envelope breaks down when an animal cell enters mitosis and re-forms afterward. During interphase, the envelope can rupture, for example when a cell squeezes through a narrow gap; these ruptures are repaired by the ESCRT-III complex, which helps limit DNA damage and cell death (Raab et al., 2016).

**Nuclear pores.** The two membranes join at nuclear pore complexes (NPCs), very large protein assemblies that control traffic between the nucleus and the cytosol. Small molecules diffuse through; large proteins and RNA need transport receptors. NPCs also help organize chromatin, regulate genes, and repair DNA (Beck & Hurt, 2017). The direction of transport is set by the Ran GTPase: GTP-bound Ran is concentrated in the nucleus, GDP-bound Ran in the cytosol, and that difference tells receptors when to pick up or drop off cargo (Alberts et al., 2002).

**Nucleolus.** The nucleolus has no membrane. It forms around clusters of repeated rDNA genes. The 28S, 18S, and 5.8S rRNAs are transcribed as a single precursor, cut and modified, then assembled with ribosomal proteins and 5S rRNA into ribosomal subunits (Boisvert et al., 2007). The subunits exit through nuclear pores into the cytosol. The nucleolus also plays a part in cell cycle regulation and the stress response (Boisvert et al., 2007).

**Chromatin.** DNA in the nucleus wraps around histones to form nucleosomes, making up chromatin. Tightly packed, rarely transcribed regions are heterochromatin; looser, actively transcribed regions are euchromatin. DNA replication and transcription are covered in the next article in the series.

## 5. Structures outside the two pillars

**Ribosomes.** Ribosomes have no membrane. The eukaryotic cytosolic ribosome is 80S, made of two subunits, with three tRNA binding sites: A (aminoacyl), P (peptidyl), and E (exit) (Alberts et al., 2002).

**Cytoskeleton.** The cytoskeleton has three kinds of filaments: actin microfilaments, intermediate filaments, and microtubules. Myosin is a motor protein that moves along actin microfilaments (Alberts et al., 2002). Microtubules are polymers of αβ-tubulin; the typical form has 13 protofilaments, though the number can differ in some species and cell types (Chaaban & Brouhard, 2017). Microtubules are nucleated from a microtubule-organizing center, which in animal cells is the centrosome.

**Centrosomes and centrioles.** Centrioles and basal bodies are cylindrical organelles built from microtubules that nucleate centrosomes, cilia, and flagella. They are ancient structures found in every major eukaryotic group, although their architecture and function vary (Carvalho-Santos et al., 2011). Polyploidy can occur when the mitotic spindle is disrupted; colchicine, for example, binds tubulin and blocks microtubule polymerization, so duplicated chromosomes fail to separate (Alberts et al., 2002); see [the article on chromosomal mutations](/en/blog/dot-bien-nhiem-sac-the/).

**Vacuoles.** In plant cells, the central vacuole holds water, ions, pigments, and waste, and it generates turgor pressure that keeps the cell's shape. Some freshwater single-celled organisms have contractile vacuoles that pump excess water out (Alberts et al., 2002).

## 6. Conclusion

**Table 4. Two origins, two "signatures"**

| | Endomembrane organelles | Endosymbiotic organelles |
|---|---|---|
| Examples | ER, Golgi, lysosomes, peroxisomes | mitochondria, chloroplasts |
| Membrane | single | double |
| Own DNA and ribosomes | no | yes |
| Proteins arrive by | transport vesicles or the ER translocation channel | TOM/TIM (mitochondria) |
| Produced by | budding and fusion of vesicles from the ER | division of existing organelles |

The eukaryotic cell is the product of two overlapping processes. In one, internal membranes differentiated into the endomembrane system, where signal sequences route proteins and vesicles carry them between compartments. In the other, some organelles were borrowed from bacteria, and most of their genes then moved to the nucleus. This two-origin framework also works as a study method. When you meet a new organelle, ask three questions. How many membranes does it have? Does it have its own DNA and ribosomes? Do its proteins arrive by vesicle or through a translocation channel? Those three answers are usually enough to place the organelle in the right group and predict most of its other features, instead of memorizing every line of structure and function.

The open question is the order of events: did the nucleus and endomembrane system appear first, or did the mitochondrion arrive first and drive the rest (Roger et al., 2017; Imachi et al., 2020)?

The next article, [DNA replication, transcription, and translation](/en/blog/nhan-doi-dna-phien-ma-va-dich-ma/), follows the flow of information from DNA in the nucleus to the ribosome.

## Self-check questions

1. Why do pancreatic digestive enzymes never pass through mitochondria?
2. If you delete the signal sequence from the gene for a secretory protein, where will the protein end up?
3. Why can free ribosomes and membrane-bound ribosomes be the same kind?
4. Which is stronger evidence that mitochondria came from bacteria: the double membrane or gene sequences?
5. Through which organelle could an antibiotic that inhibits bacterial ribosomes affect human cells?
6. Why are mitochondria called "semi-autonomous"? Answer with numbers.

## References

Alberts, B., Johnson, A., Lewis, J., Raff, M., Roberts, K., & Walter, P. (2002). *Molecular biology of the cell* (4th ed.). Garland Science. https://www.ncbi.nlm.nih.gov/books/NBK21054/

Amunts, A., Brown, A., Toots, J., Scheres, S. H. W., & Ramakrishnan, V. (2015). The structure of the human mitochondrial ribosome. *Science, 348*(6230), 95–98. https://doi.org/10.1126/science.aaa1193

Anderson, S., Bankier, A. T., Barrell, B. G., de Bruijn, M. H. L., Coulson, A. R., Drouin, J., Eperon, I. C., Nierlich, D. P., Roe, B. A., Sanger, F., Schreier, P. H., Smith, A. J. H., Staden, R., & Young, I. G. (1981). Sequence and organization of the human mitochondrial genome. *Nature, 290*(5806), 457–465. https://doi.org/10.1038/290457a0

Archibald, J. M. (2015). Endosymbiosis and eukaryotic cell evolution. *Current Biology, 25*(19), R911–R921. https://doi.org/10.1016/j.cub.2015.07.055

Beck, M., & Hurt, E. (2017). The nuclear pore complex: Understanding its function through structural insight. *Nature Reviews Molecular Cell Biology, 18*(2), 73–89. https://doi.org/10.1038/nrm.2016.147

Blobel, G., & Dobberstein, B. (1975). Transfer of proteins across membranes. I. Presence of proteolytically processed and unprocessed nascent immunoglobulin light chains on membrane-bound ribosomes of murine myeloma. *The Journal of Cell Biology, 67*(3), 835–851. https://doi.org/10.1083/jcb.67.3.835

Boisvert, F.-M., van Koningsbruggen, S., Navascués, J., & Lamond, A. I. (2007). The multifunctional nucleolus. *Nature Reviews Molecular Cell Biology, 8*(7), 574–585. https://doi.org/10.1038/nrm2184

Carvalho-Santos, Z., Azimzadeh, J., Pereira-Leal, J. B., & Bettencourt-Dias, M. (2011). Evolution: Tracing the origins of centrioles, cilia, and flagella. *The Journal of Cell Biology, 194*(2), 165–175. https://doi.org/10.1083/jcb.201011152

Chaaban, S., & Brouhard, G. J. (2017). A microtubule bestiary: Structural diversity in tubulin polymers. *Molecular Biology of the Cell, 28*(22), 2924–2931. https://doi.org/10.1091/mbc.E16-05-0271

Cohen, B. H., & Saneto, R. P. (2012). Mitochondrial translational inhibitors in the pharmacopeia. *Biochimica et Biophysica Acta, 1819*(9–10), 1067–1074. https://doi.org/10.1016/j.bbagrm.2012.02.023

Galper, J. B. (1974). Mitochondrial protein synthesis in HeLa cells. *The Journal of Cell Biology, 60*(3), 755–763. https://doi.org/10.1083/jcb.60.3.755

Gentric, G., & Desdouets, C. (2014). Polyploidization in liver tissue. *The American Journal of Pathology, 184*(2), 322–331. https://doi.org/10.1016/j.ajpath.2013.06.035

Glick, B. S., & Nakano, A. (2009). Membrane traffic within the Golgi apparatus. *Annual Review of Cell and Developmental Biology, 25*, 113–132. https://doi.org/10.1146/annurev.cellbio.24.110707.175421

Gray, M. W., Burger, G., & Lang, B. F. (1999). Mitochondrial evolution. *Science, 283*(5407), 1476–1481. https://doi.org/10.1126/science.283.5407.1476

Hoepfner, D., Schildknegt, D., Braakman, I., Philippsen, P., & Tabak, H. F. (2005). Contribution of the endoplasmic reticulum to peroxisome formation. *Cell, 122*(1), 85–95. https://doi.org/10.1016/j.cell.2005.04.025

Horsley, V., & Pavlath, G. K. (2004). Forming a multinucleated cell: Molecules that regulate myoblast fusion. *Cells Tissues Organs, 176*(1–3), 67–78. https://doi.org/10.1159/000075028

Imachi, H., Nobu, M. K., Nakahara, N., Morono, Y., Ogawara, M., Takaki, Y., Takano, Y., Uematsu, K., Ikuta, T., Ito, M., Matsui, Y., Miyazaki, M., Murata, K., Saito, Y., Sakai, S., Song, C., Tasumi, E., Yamanaka, Y., Yamaguchi, T., . . . Takai, K. (2020). Isolation of an archaeon at the prokaryote–eukaryote interface. *Nature, 577*(7791), 519–525. https://doi.org/10.1038/s41586-019-1916-6

Kaushal, P. S., Sharma, M. R., & Agrawal, R. K. (2015). The 55S mammalian mitochondrial ribosome and its tRNA-exit region. *Biochimie, 114*, 119–126. https://doi.org/10.1016/j.biochi.2015.03.013

Kühlbrandt, W. (2015). Structure and function of mitochondrial membrane protein complexes. *BMC Biology, 13*, 89. https://doi.org/10.1186/s12915-015-0201-x

Kukat, C., Wurm, C. A., Spåhr, H., Falkenberg, M., Larsson, N.-G., & Jakobs, S. (2011). Super-resolution microscopy reveals that mammalian mitochondrial nucleoids have a uniform size and frequently contain a single copy of mtDNA. *Proceedings of the National Academy of Sciences, 108*(33), 13534–13539. https://doi.org/10.1073/pnas.1109263108

Kummer, E., & Ban, N. (2021). Mechanisms and regulation of protein synthesis in mitochondria. *Nature Reviews Molecular Cell Biology, 22*(5), 307–325. https://doi.org/10.1038/s41580-021-00332-2

Martin, W., & Müller, M. (1998). The hydrogen hypothesis for the first eukaryote. *Nature, 392*(6671), 37–41. https://doi.org/10.1038/32096

Mindell, J. A. (2012). Lysosomal acidification mechanisms. *Annual Review of Physiology, 74*, 69–86. https://doi.org/10.1146/annurev-physiol-012110-142317

Mitchell, P. (1961). Coupling of phosphorylation to electron and hydrogen transfer by a chemi-osmotic type of mechanism. *Nature, 191*(4784), 144–148. https://doi.org/10.1038/191144a0

Oda, M., Satta, Y., Takenaka, O., & Takahata, N. (2002). Loss of urate oxidase activity in hominoids and its evolutionary implications. *Molecular Biology and Evolution, 19*(5), 640–653. https://doi.org/10.1093/oxfordjournals.molbev.a004123

Palade, G. (1975). Intracellular aspects of the process of protein synthesis. *Science, 189*(4200), 347–358. https://doi.org/10.1126/science.1096303

Raab, M., Gentili, M., de Belly, H., Thiam, H. R., Vargas, P., Jimenez, A. J., Lautenschlaeger, F., Voituriez, R., Lennon-Duménil, A.-M., Manel, N., & Piel, M. (2016). ESCRT III repairs nuclear envelope ruptures during cell migration to limit DNA damage and cell death. *Science, 352*(6283), 359–362. https://doi.org/10.1126/science.aad7611

Rath, S., Sharma, R., Gupta, R., Ast, T., Chan, C., Durham, T. J., Goodman, R. P., Grabarek, Z., Haas, M. E., Hung, W. H. W., Joshi, P. R., Jourdain, A. A., Kim, S. H., Kotrys, A. V., Lam, S. S., McCoy, J. G., Meisel, J. D., Miranda, M., Panda, A., . . . Mootha, V. K. (2021). MitoCarta3.0: An updated mitochondrial proteome now with sub-organelle localization and pathway annotations. *Nucleic Acids Research, 49*(D1), D1541–D1547. https://doi.org/10.1093/nar/gkaa1011

Roger, A. J., Muñoz-Gómez, S. A., & Kamikawa, R. (2017). The origin and diversification of mitochondria. *Current Biology, 27*(21), R1177–R1192. https://doi.org/10.1016/j.cub.2017.09.015

Sagan, L. (1967). On the origin of mitosing cells. *Journal of Theoretical Biology, 14*(3), 225–274. https://doi.org/10.1016/0022-5193(67)90079-3

Satoh, M., & Kuroiwa, T. (1991). Organization of multiple nucleoids and DNA molecules in mitochondria of a human cell. *Experimental Cell Research, 196*(1), 137–140. https://doi.org/10.1016/0014-4827(91)90467-9

Spang, A., Saw, J. H., Jørgensen, S. L., Zaremba-Niedzwiedzka, K., Martijn, J., Lind, A. E., van Eijk, R., Schleper, C., Guy, L., & Ettema, T. J. G. (2015). Complex archaea that bridge the gap between prokaryotes and eukaryotes. *Nature, 521*(7551), 173–179. https://doi.org/10.1038/nature14447

Tucker, E. J., Hershman, S. G., Köhrer, C., Belcher-Timme, C. A., Patel, J., Goldberger, O. A., Christodoulou, J., Silberstein, J. M., McKenzie, M., Ryan, M. T., Compton, A. G., Jaffe, J. D., Carr, S. A., Calvo, S. E., RajBhandary, U. L., Thorburn, D. R., & Mootha, V. K. (2011). Mutations in MTFMT underlie a human disorder of formylation causing impaired mitochondrial translation. *Cell Metabolism, 14*(3), 428–434. https://doi.org/10.1016/j.cmet.2011.07.010

van der Zand, A., Gent, J., Braakman, I., & Tabak, H. F. (2012). Biochemically distinct vesicles from the endoplasmic reticulum fuse to form peroxisomes. *Cell, 149*(2), 397–409. https://doi.org/10.1016/j.cell.2012.01.054

Walter, P., & Blobel, G. (1982). Signal recognition particle contains a 7S RNA essential for protein translocation across the endoplasmic reticulum. *Nature, 299*(5885), 691–698. https://doi.org/10.1038/299691a0

Wiedemann, N., & Pfanner, N. (2017). Mitochondrial machineries for protein import and assembly. *Annual Review of Biochemistry, 86*, 685–714. https://doi.org/10.1146/annurev-biochem-060815-014352

Wu, X. W., Muzny, D. M., Lee, C. C., & Caskey, C. T. (1992). Two independent mutational events in the loss of urate oxidase during hominoid evolution. *Journal of Molecular Evolution, 34*(1), 78–84. https://doi.org/10.1007/BF00163854

Zaremba-Niedzwiedzka, K., Caceres, E. F., Saw, J. H., Bäckström, D., Juzokaite, L., Vancaester, E., Seitz, K. W., Anantharaman, K., Starnawski, P., Kjeldsen, K. U., Stott, M. B., Nunoura, T., Banfield, J. F., Schramm, A., Baker, B. J., Spang, A., & Ettema, T. J. G. (2017). Asgard archaea illuminate the origin of eukaryotic cellular complexity. *Nature, 541*(7637), 353–358. https://doi.org/10.1038/nature21031
