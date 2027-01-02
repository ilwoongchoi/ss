# Nitric Oxide as a Shared Currency in Engineered Microbial Consortia: A Design Framework for Closed-Loop Nitrogen Cycling with a Sulfide Safety Window

**Manuscript type: hypothesis and design framework. All predictions are stated as testable hypotheses; no experimental results are claimed.**

---

## Abstract

Nitrogen pollution and sulfide toxicity are usually treated as separate engineering problems. We propose that they are two registers of one control problem: keeping a small set of redox-active molecules inside concentration windows while a microbial consortium closes the element loops. The framework has three parts. First, nitric oxide (NO) is treated as the working currency of the nitrogen loop: it is a metabolic intermediate in denitrification, a signaling molecule in bacteria, and a signaling molecule with a defined concentration window in human cells, where nanomolar concentrations activate soluble guanylate cyclase (sGC) and micromolar concentrations inhibit cytochrome c oxidase (CcO). Second, hydrogen sulfide (H₂S) is treated as the safety gauge of the sulfur loop, with its own signaling-to-inhibition window held by sulfide-oxidizing bacteria. Third, the consortium is designed as a division-of-labor system in which each member performs one task, because metabolic division of labor is a documented stabilizer of microbial communities. We specify fourteen functional members, nineteen material and signal connections between them, a five-stage reactor implementation, and a tidal-operation schedule that favours guild-specific activity across alternating redox phases rather than guaranteeing exclusive phase assignment. Five falsifiable predictions are stated, covering denitrifier removal, NO transfer to human cells, near-infrared modulation of CcO-bound NO, diazotroph dependence of nitrogen closure, and SOB dependence of the sulfide window. The framework is intended as a design specification for laboratory and pilot testing, not as a validated process.

**Keywords:** nitric oxide; denitrification; anammox; microbial consortium; homeostasis; constructed wetland; tidal flow; sulfide window; photobiomodulation; nitrogen closure

---

## 1. Introduction

Nitrogen removed from wastewater is usually released as N₂ without recovering the energy and material invested in fixing it, and nitrogen retained in sludge is usually incinerated or landfilled. In parallel, sulfide generated in anaerobic stages is treated as a hazard to be scrubbed rather than as a state variable to be regulated. Both problems share a structure: a redox-active small molecule accumulates outside its functional concentration range, and the element loop stops closing.

Two literatures already describe the components needed to address this. First, NO is well established as a signaling molecule in mammalian cells: it activates sGC at low concentrations [1–3] and inhibits CcO at higher concentrations through competitive binding at the heme center and noncompetitive binding at the copper center [4–6]. Near-infrared light has been reported to modulate NO binding at CcO [7–9]. Second, NO is also a metabolic intermediate in denitrification and a signaling molecule in bacteria, where it regulates biofilm formation and group behaviors [10–12]. The same molecule therefore appears in three contexts that are usually studied separately: human cell signaling, bacterial signaling, and nitrogen metabolism.

We argue that these three contexts can be designed as one system. The design goal is homeostasis in a specific sense: every component performs its assigned task, neither more nor less, and the loop remains closed under bounded, periodic input. Metabolic division of labor is a documented stabilizer of microbial communities [21,22], which supports treating task assignment as an engineering variable rather than an ecological accident.

This paper is a design framework. It specifies members, connections, an implementation, and falsifiable predictions. It reports no new experimental data.

## 2. The Carrier-Window Framework

### 2.1 NO as the working currency of the nitrogen loop

The nitrogen loop is described as a currency system with two states: a carrier state and a bank state. The carrier state is NO and its immediate precursors; the bank state is N₂, whose triple bond (945 kJ/mol) makes withdrawal possible only through biological nitrogen fixation.

| State | Species | Role in the framework |
|---|---|---|
| Carrier | NO | signal and metabolic intermediate; functional only inside a concentration window |
| Waypoint | N₂O | intermediate with greenhouse-gas penalty; a monitored leak point |
| Steps | NO₂⁻, NO₃⁻ | entry currency for microbial metabolism; accumulation = process failure |
| Terminus | NH₄⁺ | fixed-nitrogen product |
| Bank | N₂ | atmospheric storage; withdrawal only by diazotrophs |

Three distinctions matter here. First, N₂ export itself is not pollution; pollution is the one-way export of *reactive* nitrogen (nitrate, N₂O, ammonia) without recovery of useful nitrogen. Second, withdrawal from the N₂ bank occurs by two routes: biological nitrogen fixation by diazotrophs (the dominant natural route [23]), and industrial Haber–Bosch fixation. The framework addresses the biological route inside the reactor; the industrial route is part of the system boundary, not of the consortium. Third, "closure" is defined only relative to an explicit system boundary. The reactor boundary includes its captured headspace: N₂ that escapes to the atmosphere has no physical return path, so a genuinely closed gas loop requires headspace capture and recirculation, and fixed nitrogen returns to the NH₄⁺ pool through biomass mineralization (edge 19). Without gas recirculation the loop is open at the gas boundary, and the framework claims closure only for the captured system.

### 2.2 The NO window in human cells

NO activates sGC, producing cGMP, at nanomolar concentrations [1–3]. At micromolar concentrations it inhibits CcO and respiration [4–6]. The framework treats this as a control specification: an effluent intended for human-cell exposure must keep NO inside the signaling range. Near-infrared irradiation has been reported to reduce NO inhibition of CcO [7–9]; we use this as a candidate control input, not as an established actuator.

### 2.3 The H₂S window as the safety gauge

H₂S is a signaling molecule at low concentrations and a CcO inhibitor at higher concentrations [19,20]. Sulfide-oxidizing bacteria (SOB) hold this window in the reactor. The framework assigns sulfur the role of gauge and nitrogen the role of currency; the two mechanisms are distinct and are tested separately (P5).

## 3. Guild Design: Functional Members

The consortium is specified as fourteen functional roles. Each role is defined by its **primary functional role**; microbes routinely carry secondary metabolic activities, and the framework does not assume their absence — it assumes only that one role dominates under the designed conditions. Two roles are marked auxiliary: their removal does not break chemical closure but removes energy recovery (member 10) or long-term population damping (member 13).

| # | Member | Task | If absent |
|---|---|---|---|
| 1 | Fermenters | organics → H₂, acetate | downstream starves |
| 2 | Hydrogenotrophs | consume H₂ | fermentation halts |
| 3 | Methanogens | CO₂ + 4H₂ → CH₄ | carbon down-leg unrecovered |
| 4 | Aerobic methanotrophs | oxidize CH₄ with O₂ in oxic zones | one-way CH₄ leak in oxic zones |
| 5 | Sulfate reducers (SRB) | SO₄²⁻ → H₂S | sulfur down-leg severed |
| 6 | Sulfide oxidizers (SOB) | H₂S → S⁰/SO₄²⁻; hold the sulfide window | H₂S toxicity, unclosed loop |
| 7 | Ammonium oxidizers (AOB) | NH₄⁺ → NO₂⁻ | anammox starves |
| 8 | Anammox bacteria | NH₄⁺ + NO₂⁻ → N₂ via enzyme-bound NO | nitrogen closure without free NO/N₂O release |
| 9 | Denitrifiers | NO₃⁻ → NO → N₂O → N₂ | free NO/N₂O accumulation; the central risk member |
| 10 | Iron reducers (Geobacter), **auxiliary** | Fe³⁺ → Fe²⁺; electron recovery via conductive biofilms and nanowires [25,26] | iron closure still occurs chemically; energy recovery lost |
| 11 | Phototrophs + diazotrophs | O₂ production; N₂ fixation, with explicit O₂/nitrogenase separation (see below) | no O₂; nitrogen one-way export |
| 12 | Human-cell bioassay (assessment system, not a consortium member) | waste input from operator; measurement; cell-based assays | no loop origin, no measurement |
| 13 | Grazers, **auxiliary** | top-down population control | bloom–crash oscillation over long runs |
| 14 | ANME (anaerobic methanotrophic archaea) | CH₄ oxidation in anoxic zones coupled to SRB via interspecies electron transfer [17,18] | CH₄ accumulates in anoxic zones |

NO has three distinct roles in this framework, and the design separates them: **producer** (Nir in denitrifiers; NO synthases in the human-cell interface), **consumer** (Nor reducing NO to N₂O, and anammox bacteria, in which NO is a genuine metabolic intermediate: NO₂⁻ is reduced to NO, NO is converted via hydroxylamine (NH₂OH) and condensed with NH₄⁺ to hydrazine (N₂H₄) by hydrazine synthase, and hydrazine is oxidized to N₂ [15]), and **signal** (sGC in human cells, H-NOX pathways in bacteria [10–12]). Member 8 is therefore not a leak-free bypass but the largest enzymatic NO sink in the consortium; member 9 is the member whose imbalance releases free NO and N₂O, a release whose dependence on pH and reductase balance is documented [13,14]. Partial-denitrification/anammox combinations are an active engineering literature because they route NO through the anammox sink [14–16]. Member 9 carries the central risk; member 8 carries the central consumption.

Member 11 combines oxygenic photosynthesis with nitrogen fixation, which conflict biochemically because nitrogenase is oxygen-sensitive. The design therefore requires one of the documented separation strategies: spatial separation (heterocysts in cyanobacteria), temporal separation (photosynthesis by day, nitrogen fixation by night), or guild separation (distinct phototroph and diazotroph members) [24]. The strategy actually implemented must be stated in the pilot design; the framework does not presume one.

## 4. Connections

Connections are specified as material or signal transfers with direction and reversibility.

**Downstream (irreversible):**
1. Observer → fermenters: organic waste.
2. Fermenters → hydrogenotrophs: H₂.
3. Fermenters → methanogens: acetate, H₂.
4. Hydrogenotrophs → SRB, denitrifiers: reducing power.
5. AOB → anammox: NO₂⁻ (the sole feed of member 8).
6. Denitrifier internal ladder: NO₃⁻ → NO → N₂O → N₂, with monitoring at the two leak points.

**Upstream (return fluxes):**
7. Anammox → atmosphere: N₂ (bank deposit, irreversible).
8. Diazotrophs ← captured headspace: N₂ → NH₄⁺ (bank withdrawal; the only *biological* reversal edge inside the reactor boundary. It requires headspace N₂ capture and recirculation — without capture, N₂ leaves to the atmosphere and the gas loop is open. Industrial Haber–Bosch fixation is the external counterpart).
9. SRB → SOB: H₂S diffusion, valid only inside the sulfide window.
10. SOB → human-cell interface: window maintenance (a constraint, not a material transfer).
11. ANME → SRB: intercellular electron transfer, documented in methanotrophic consortia [17,18].
12. Methanogens → methanotrophs: CH₄.
13. Phototrophs → all: O₂.
14. Iron reducers → oxic boundary: Fe²⁺ diffusion and spontaneous oxidation; this closure is chemical and does not require member 10.

**Human-cell interface:**
15. Neuronal-type NO synthesis: depolarization-linked Na⁺ flux with NO production from arginine by NO synthases.
16. NO → sGC: cGMP production (signal).
17. NO → CcO: inhibition at higher concentrations; near-infrared modulation is a candidate control input [7–9].
18. Grazers → guild: predation pressure on population sizes.

**Closure edge:**
19. Biomass → NH₄⁺: mineralization of dead and sloughed biomass returns fixed nitrogen to the ammonium pool inside the reactor; this is the return path that closes the fixed-nitrogen loop without gas recirculation.

The governing design rule: downstream transfers are irreversible, return fluxes close the loops, the reversal edge (edge 8) depends on the presence of diazotrophs and on headspace capture, and edge 19 closes the fixed-nitrogen loop at the biomass boundary.

## 5. Implementation

### 5.1 Reactor train

A five-stage train implements the members in approximate redox order (O₂ > NO₃⁻ > Fe³⁺ > SO₄²⁻ > CO₂): (1) fermentation + sulfate reduction; (2) sulfide oxidation + partial nitritation; (3) anammox + denitrification; (4) iron reduction with optional electron recovery; (5) photosynthetic polishing including diazotrophs, with the O₂/nitrogenase separation strategy of member 11 made explicit in the stage design. The order is a design starting point, not a physical law: in practice O₂ leakage into stage 1, sulfide inhibition of nitrifiers, and electron-acceptor competition in shared biofilms all interfere spatially, and the layout must be validated by pilot tracer and mass-balance measurements before the order is trusted. Full-scale partial nitritation/anammox has been demonstrated over three years [16], and tidal-flow constructed wetlands achieve nitrogen removal with coupled nitrification–denitrification [27–29].

### 5.2 Tidal operation

Flooded (reducing) and drained (aerobic) phases alternate in one vessel, favouring guild-specific activity in each phase. This is an established wetland operating mode [27–29] and is the preferred implementation where land is constrained. The framework specifies the phase structure, not the numbers: flood/drain durations, dissolved-oxygen setpoints, ORP control range, hydraulic residence time, and the nitritation-to-denitrification switch conditions are design variables to be fixed empirically at pilot scale before any full-scale claim.

### 5.3 Spatial arrangement (optional design)

A gravity-fed terrace line reproduces the vertical structure of natural redox gradients: a sunlit phototroph terrace, a thin chemocline band for SOB, a planted tidal flat for denitrifiers and AOB, warm dark basins for SRB and methanogens, and an iron-rich bottom layer. Hot-spring mats show comparable vertical organization [30,31]. Terrace count, species, and materials are replaceable; the redox order and the windows are not.

## 6. Falsifiable Predictions

- **P1.** Denitrifiers both produce and consume NO and N₂O (Nir produces NO; Nor consumes NO and produces N₂O; NosZ consumes N₂O), so whole-guild removal alone cannot predict the sign of accumulation. Three arms are therefore required: (i) member 9 excluded entirely; (ii) Nor selectively inhibited; (iii) NosZ selectively inhibited. The framework predicts free NO accumulation under Nor inhibition and N₂O accumulation under NosZ inhibition, relative to complete-guild controls, with a full nitrogen mass balance (P4 definition) and matched-temperature dark controls, so differences are attributable to the targeted function rather than to temperature or loading.
- **P2.** Human cells exposed to sterile-filtered full-guild effluent show increased cGMP with CcO activity inside the control range; high-NO arms show cGMP elevation together with CcO inhibition. Because NO is highly reactive and its concentration need not survive filtration and transfer, the design includes: measured NO concentration in the effluent at the moment of cell exposure, an NO-stripped negative control, an NO-donor positive control, an sGC-inhibitor control, and separate nitrite/nitrate arms to dissociate NO effects from its oxidation products. Human-cell work requires ethics approval.
- **P3.** Split into two claims tested separately: (P3a) near-infrared irradiation decreases CcO-bound NO [7–9]; (P3b) the same irradiation increases sGC-derived cGMP. P3a is literature-supported; P3b must be proven independently and is not implied by P3a.
- **P4.** System boundary is fixed in advance. Total nitrogen is defined as dissolved inorganic fixed nitrogen (NH₄⁺, NO₂⁻, NO₃⁻) plus dissolved organic nitrogen plus particulate organic nitrogen plus microbial biomass nitrogen plus gaseous N₂ and N₂O in the captured headspace plus NH₃ volatilization plus nitrogen in sludge and solids, compared against cumulative influent and effluent nitrogen. Diazotroph-excluded arms show monotonic decline of *fixed* nitrogen with no recovery, while headspace N₂ export increases correspondingly; complete arms show balance closure within 10% under this full definition.
- **P5.** SOB-excluded arms breach the sulfide window and inhibit observer-side CcO, testing that the sulfur gauge and nitrogen currency are distinct mechanisms.

## 7. Limitations

1. This framework reports no experimental results; all value is in the testability of P1–P5.
2. The NO window in human cells is concentration- and context-dependent; the effluent-exposure prediction (P2) may fail for reasons unrelated to the framework.
3. Near-infrared modulation of CcO-bound NO is literature-supported but effect sizes vary [7–9]; P3 may require dose–response characterization before interpretation.
4. Long-term consortium stability is governed by community dynamics; grazers (member 13) are auxiliary precisely because their necessity is temporal, not chemical.
5. Scale-up from microcosm to wetland includes hydrological confounders; pilot validation precedes field claims.

## 8. Conclusion

The framework treats NO as the working currency of a designed nitrogen loop and H₂S as the gauge of a sulfur safety window, held by a division-of-labor consortium whose members, connections, and operating schedule are specified. Every central claim is attached to a falsifiable prediction. The framework stands or falls on P1–P5, not on its internal consistency.

---

## Declarations

**Author contributions:** sole author; framework design, writing, and reference assembly.
**Competing interests:** none declared.
**Funding:** none received.
**Data availability:** no new data are reported; all cited data are in the referenced publications.
**Ethics:** no human or animal experiments were performed for this manuscript; P2 describes proposed work requiring prior ethics approval.

## References

1. Pirahanchi Y, Dimri M. Biochemistry, Guanylate Cyclase. StatPearls, NCBI Bookshelf. https://www.ncbi.nlm.nih.gov/sites/books/n/statpearls/article-22458/
2. Cellular Factors That Shape the Activity or Function of Nitric Oxide-Stimulated Soluble Guanylyl Cyclase. PMC9914232. https://pmc.ncbi.nlm.nih.gov/articles/PMC9914232/
3. Physiological activation and deactivation of soluble guanylate cyclase. PMC6919197. https://pmc.ncbi.nlm.nih.gov/articles/PMC6919197/
4. Nitric oxide inhibition of respiration involves both competitive (heme) and noncompetitive (copper) binding to cytochrome c oxidase. PNAS. https://www.pnas.org/doi/epdf/10.1073/pnas.0506562103
5. On the mechanism and biology of cytochrome oxidase inhibition by nitric oxide. PMC534717. https://pmc.ncbi.nlm.nih.gov/articles/PMC534717/
6. Inhibition of cytochrome c oxidase in turnover by nitric oxide. PMC1136241. https://pmc.ncbi.nlm.nih.gov/articles/PMC1136241/
7. Mechanisms and Mitochondrial Redox Signaling in Photobiomodulation. PMC5844808. https://pmc.ncbi.nlm.nih.gov/articles/PMC5844808/
8. Therapeutic photobiomodulation: nitric oxide and a novel function of mitochondrial cytochrome c oxidase. https://europepmc.org/article/MED/21356170
9. Effect of Red-to-Near Infrared Light and a Nitric Oxide Donor on the Oxygen Consumption of Isolated Cytochrome c Oxidase. PMC13193268. https://pmc.ncbi.nlm.nih.gov/articles/PMC13193268/
10. Towards Understanding the Molecular Basis of Nitric Oxide-Regulated Group Behaviors in Pathogenic Bacteria. PMC6487220. https://pmc.ncbi.nlm.nih.gov/articles/PMC6487220/
11. Insights Into Nitric Oxide Modulated Quorum Sensing Pathways. Front. Microbiol. 2019. https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2019.02174/full
12. Nitric Oxide Regulation of H-NOX Signaling Pathways in Bacteria. PMC5152592. https://pmc.ncbi.nlm.nih.gov/articles/PMC5152592/
13. Linking meta-omics to the kinetics of denitrification intermediates reveals pH-dependent causes of N₂O emissions and nitrite accumulation in soil. ISME J. https://www.nature.com/articles/s41396-021-01045-2
14. Alleviating nitrous oxide emission in partial denitrification via transition to a partial denitrification-anammox process. Water Res. https://www.sciencedirect.com/science/article/pii/S096085242600413X
15. Spectroscopic insights into the mechanism of anammox hydrazine synthase. PMC12607021. https://pmc.ncbi.nlm.nih.gov/articles/PMC12607021/
16. Full-scale mainstream partial nitritation/anammox process: A three-year demonstration for municipal wastewater treatment. Water Research X. https://www.sciencedirect.com/science/article/pii/S2589914725001185
17. Wegener G et al. Intercellular wiring enables electron transfer between methanotrophic archaea and bacteria. Nature 526, 587–590 (2015). doi:10.1038/nature15733.
18. Redox conduction facilitates direct interspecies electron transport in anaerobic methanotrophic consortia. Sci. Adv. https://www.science.org/doi/pdf/10.1126/sciadv.adw4289
19. Cytochrome c Reduction by H₂S Potentiates Sulfide Signaling. PMC6450078. https://pmc.ncbi.nlm.nih.gov/articles/PMC6450078/
20. Regulation of Mitochondrial Respiration by Hydrogen Sulfide. PMC10451548. https://pmc.ncbi.nlm.nih.gov/articles/PMC10451548/
21. Even allocation of benefits stabilizes microbial community engaged in metabolic division of labor. Cell Reports 2022. https://www.cell.com/cell-reports/fulltext/S2211-1247(22)01251-7
22. Insights into constructing a stable and efficient microbial consortium system. Chin. J. Chem. Eng. 2024. https://www.sciencedirect.com/science/article/pii/S1004954124002878
23. Impact of diazotrophs on marine food webs and the biological carbon pump. PMC12855157. https://pmc.ncbi.nlm.nih.gov/articles/PMC12855157/
24. Systems-level orchestration of oxygenic photosynthesis and nitrogen fixation in cyanobacteria. https://pubmed.ncbi.nlm.nih.gov/42929756/
25. Dissecting the Structural and Conductive Functions of Nanowires in Geobacter sulfurreducens Electroactive Biofilms. mBio 2022. https://journals.asm.org/doi/abs/10.1128/mbio.03822-21
26. Biofilm Biology and Engineering of Geobacter and Shewanella spp. for Energy Applications. Front. Bioeng. Biotechnol. 2021. https://www.frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2021.786416/full
27. Efficient nitrogen removal from mainstream sewage in tidal flow constructed wetlands. https://www.sciencedirect.com/science/article/pii/S138589472403523X
28. Enhanced nitrification–denitrification coupling for high-rate nitrogen removal in tidal flow constructed wetlands. Water Res. https://www.sciencedirect.com/science/article/pii/S0960852426016755
29. Nitrogen removal performance and bacterial community analysis of a multistage step-feeding tidal flow constructed wetland. Front. Water 2023. https://www.frontiersin.org/journals/water/articles/10.3389/frwa.2023.1128901/full
30. Distribution and Activity of Sulfur-Metabolizing Bacteria along the Temperature Gradient in Phototrophic Mats of the Chilean Hot Spring Porcelana. Microorganisms 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC10385741/
31. Vertical Distribution and Diversity of Phototrophic Bacteria within a Hot Spring Microbial Mat (Nakabusa, Japan). https://pmc.ncbi.nlm.nih.gov/articles/PMC6934398/