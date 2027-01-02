# Cybergenic Open Cancer Genomics Examples

<!-- CYBERGENIC_P5D_START -->
### Live Zero-Retention Preclinical Panel QC (Pillars 5C & 5D) & MCP v2.1.0 (Jan 2027)

- **60-Second Coded Panel QC (`/panel-qc`) & Remote MCP v2.1.0 (`https://cybergenic.im/mcp`, 10 zero-auth tools):**
  - **3D PDO Normal-Epithelium Overgrowth (Pillar 23B):** 95.8% recall (91/95) at 0.000% FPR (0/168 cancer PDOs, MCC +0.9673) across 19 unseen cohorts.
  - **In-Vivo PDX Early Vehicle Kinetics (Pillar 5C, independently audited):** Flags 15.8% (82/520) of end-of-study-passing multi-mouse PDX batches with inflated mRECIST disease control (OR 5.67, p = 1.26e-8; 0/23 FP on Ebos).
  - **Orthogonal Treated-Arm mRECIST Running-Mean Inertia (Pillar 5D, independently audited):** On vehicle-clean mRECIST disease-control arms (n = 245 across 89 unique patients, 3 unseen institutions), flags 17.1% (42/245) failing time-matched TGI (**52.4% vs 5.9%**, **OR 17.51, p = 7.62e-12**; disjoint treated split-half p = 5.06e-4; 0/21 FP on Ebos).
  - **Agent & Developer Bridges:** RFC 8288 HTTP `Link` headers + `upgrade_and_verification` pointers across `/mcp`, `POST /api/functional-pilot-eval`, `POST /api/pilot-eval`, and public `/api/v1/*` JSON endpoints. Guide: [llms.txt](https://cybergenic.im/llms.txt) | [llms-full.txt](https://cybergenic.im/llms-full.txt) | [Self-Serve Team ($99/mo) & $0 Blind Eval](https://cybergenic.im/panel-qc)
<!-- CYBERGENIC_P5D_END -->


Tutorials and documentation for the **open** layer of Cybergenic's cancer-genomics data, hosted through the AWS Open Data Sponsorship Program and managed by O-mega Enterprise, Inc.

This repository covers **only what is open**. Cybergenic's engine outputs (corrected drug-target lists, the model-fidelity frontier and atlas, model-selection, proteome and screen-confounder tables) are the company's licensed intellectual property and are not distributed here. To evaluate or license them, see https://cybergenic.im/licensing (the contracting party is O-mega Enterprise, Inc.).

## What is open here

- Human clinical-translation benchmark: aggregate, non-ranking observational contrasts (overall survival, metastasis tropism, drug-specific boundaries), CC BY 4.0.
- Burden-aware tumour co-alteration scan: gene-pair statistics, CC BY-NC 4.0.
- The per-cancer-type model-class fidelity verdict (Finding A), CC BY 4.0.
- The 2026 technical preprints (published papers).

These are the public proof layer: method and headline results with no actionable target, drug or model named. The named, actionable outputs are licensed.

## Contents

- [`cybergenic-open-cancer-genomics/README.md`](cybergenic-open-cancer-genomics/README.md): S3 layout and access for the open layer.
- [`cybergenic-open-cancer-genomics/cybergenic_cli_quickstart.py`](cybergenic-open-cancer-genomics/cybergenic_cli_quickstart.py): a short walkthrough of the open, keyless REST endpoints.

## Links

- Open-data documentation: https://cybergenic.im/data/aws-open-data
- Preprints: https://cybergenic.im/preprints
- We withdraw the earlier claim of clinical validation for model selection. Some patient records overlapped. These retrospective studies did not compare the performance of cancer models chosen by two methods. See [study methods and limits](https://cybergenic.im/model-match/decision-change-proof).
- Confidential Panel Audit ($0 blinded evaluation or Pro/Team): https://cybergenic.im/model-match/panel-audit#eval=1
- AWS Marketplace ($99/mo or $990/yr): https://aws.amazon.com/marketplace/pp/prodview-dzohi7nnoh3la
- Evaluate or license the engine outputs: https://cybergenic.im/licensing
- Contact: hello@cybergenic.im

<!-- CYBERGENIC_PROOF_UPDATE_START -->
### Latest Out-of-Sample Validation Summary (CG-ISO-02 v2.1, 31 December 2026)

- **CG-ISO-02 v2.1 Zero-PhosphoSitePlus Pan-Oncology Phosphosite Resolution:** Derived strictly from open-license reference proteomes (UniProtKB, curated NCBI RefSeq, Ensembl GRCh38) across **85 druggable oncology genes and 102 canonical regulatory sites** with zero hand-typed isoform offsets and zero PhosphoSitePlus commercial licensing restrictions (pre-registered SHA-256 2e43d5ad). Across 12 strictly disjoint unseen NCI PDC clinical cohorts (168,388 rows), achieves **99.1% exact recall (230/232), 100.0% precision (0 FP), 100% Ensembl recall (132/132), and 110/110 dual-site withholding**, significantly outperforming locked ProtMapper 0.0.29 (87.1%, 202/232, 4 silent FPs; **BH q = 4.93e-7**; non-EGFR/non-SRC 218/220 vs 195/220, **BH q = 8.47e-6**).
- **Direct Same-Tumor pY vs Global-IMAC Proof (240 Human Tumors):** Across 4 matched clinical cohorts (240 exact same human tumors), pY-enriched mean detection is **88.5% vs 3.6% in Global IMAC**, with **67/70 (95.7%)** robust tyrosine phosphosites completely invisible (0.0%) in Global IMAC (paired Wilcoxon p = 3.96e-14, **BH q = 1.19e-13**), directly validating Panel Audit's automated IMAC pY dropout abstention.
- **Unseen 3D Organoid (CRC & Ovarian PDO):** Passes **9/10 primary endpoints (BH q < 0.05)** on unseen 3D tri-omic CRC PDOs (catching mutation-negative TP53-deleted organoids; 18/18 clean microarray RNA abstention), **11.68x WEE1/DDR IC50 lift** & **6.67x Afatinib lift** on unseen 3D ovarian PDOs.
- **Proof Brief DOI:** [10.5281/zenodo.25820847](https://zenodo.org/record/25820847) | **Interactive Panel Audit:** https://cybergenic.im/model-match/panel-audit | **Decision-Change Proof:** https://cybergenic.im/model-match/decision-change-proof
<!-- CYBERGENIC_PROOF_UPDATE_END -->

- **CG-ADC-01 (live in Panel Audit & licensed MCP, zero PhosphoSitePlus, pre-registered SHA-256 `71898e75`):** Independently audited across 7 unseen clinical proteomes, 1,673 DepMap 24Q4 CC BY 4.0 models, and held-out PRISM 19Q4 secondary 8-point AUC screens (0% blood-lineage confounding): expression-floored clinical plateau-collapse gate (28.2% vs 11.1% trap on pooled held-out DIA, OR = 3.16, p = 1.71e-8), expanded 23-target surface coverage with reproducible protein-mandatory overrides (up to 43.9% vs 11.5% mismatch, OR = 6.05, q = 4.75e-7), GRCh38 coding-isoform ectodomain decoy atlas (dev-to-held-out rho = 0.903, p = 8.62e-12) plus CLDN18.1/18.2 imposter and bulk-MS EL1 peptide-blindness abstention, and 9/10 epithelial-clean ADC payloads clearing BH q <= 0.011 & LOLO <= 0.048 (5/5 TOP1i x SLFN11, 4/5 microtubule x ABCB1; refuted pan-class DIA ECD/ICD ratios and composites excluded). Proof: https://cybergenic.im/model-match/decision-change-proof

### CG-TPD-01 Targeted Protein Degradation (PROTAC & Molecular Glue) Fidelity (v2.3.0, Live)
- Pre-registered (`SHA-256 4e13c684`) and independently audited across **990 unseen clinical tumours** (10 NCI PDC proteomes), **248 disjoint clinical K-GG ubiquitylomes**, **1,673 DepMap 24Q4 CC BY 4.0 models**, Gygi CCLE proteomics, and **PRISM 19Q4 secondary 8-pt AUC** (zero PhosphoSitePlus, zero Sanger/GDSC, zero DepMap 26Q3).
- **Bulk E3 RNA Retained-Intron Resolver:** stripping non-coding retained introns lifts E3 protein correlation by `+0.109` (`p = 1.01e-6`, `BH q = 2.83e-5`) and cuts Q4-RNA bottom-half protein traps by **64 to 70%** (`25.0%` to `7.5-9.1%`, McNemar `p = 0.0156`).
- **Core CRL/COP9 Protein-Mandatory & Heteromer QC:** `49.3-52.1%` held-out Q4-RNA bottom-half protein traps (`q <= 9.35e-3`, pure-cell replicated) with obligate-heteromer co-stabilization QC (`loading-adjusted rho = 0.612`).
- **Clinical MS / K-GG Assay-Blindness Guardrails:** tryptic K-GG activating neddylation-site peptide-blindness abstention (`0/3` cohorts on 5-aa tryptic cleavage sites vs `248/248` detectable 12-aa sites) and unfractionated DIA-MS E3-receptor dropout abstention (`p = 3.15e-5`).
- **CRISPR E3 Escape Asymmetry & Epithelial Efflux/Glue Gates:** E3 resistance-escape asymmetry (`p = 0.00269`), epithelial peptidomimetic/bivalent UPS & degrader efflux gating (`q = 9.85e-8` to `0.030`, boronates exempt `p = 0.214-0.240`), and continuous molecular-glue E3 RNA gating (`q = 1.05e-5` vs bulk MS `p = 0.837`). Six refuted sub-claims excluded before release.
- Full method summary: https://cybergenic.im/model-match/decision-change-proof | Confidential Panel Audit: https://cybergenic.im/model-match/panel-audit
### 3D PDO Normal-Overgrowth, Multi-Omic QC & Pre-Screen ROI (v2.4.0, Live)
- **Live 60-second coded check (no account required):** https://cybergenic.im/panel-qc
- **2-page Executive Proof Brief (PDF):** https://cybergenic.im/data/Cybergenic-2027-3D-PDO-ROI-and-MultiOmic-QC-Brief.pdf
- **Zero-overlap unseen benchmarks:** Pillar 23B (Array-Free RNA+WES) `95.8%` recall at `0.000%` FPR (`MCC +0.9673`, 19 unseen cohorts); Pillar 23C (single-assay RNA-seq) `46/46` diploid-clean recall at `0/21` cancer PDO FPR; 4-biobank paired PDO ROI (NCI HCMI 2025, MSK Bladder/Prostate, Endometrial 2021; `n = 757`, `448` paired, 15 organs) `100.0%` in-scope epithelial parental driver-dropout RRR at `0/367` FPR (`p = 1.19e-7`; HCMI PURPLE purity `p = 2.08e-4`); NatComm 2022 PDAC `3/3` normal organoids from RNA-seq alone at `0/80` exocrine PDAC FPR (`p = 1.09e-5`) preserving clinical RFS (`p = 0.0056`); Schutte 2017 CRC `+0.1107` to `+0.2203` anti-EGFR AUROC recovery under `15%-25%` overgrowth contamination.

```bash
curl -s -X POST https://cybergenic.im/api/pilot-eval \
  -H "Content-Type: application/json" \
  -d '{"mode":"pdo_arrayfree_sample"}'
```