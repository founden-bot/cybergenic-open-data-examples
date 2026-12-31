# Cybergenic Open Cancer Genomics Examples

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
- Multi-center decision-change proof (N = 8,527 patients across 8 US/European centers + 358 unseen NCI PDC phosphoproteomes, zero PhosphoSitePlus): https://cybergenic.im/model-match/decision-change-proof
- Confidential Panel Audit ($0 blinded evaluation or Pro/Team): https://cybergenic.im/model-match/panel-audit#eval=1
- AWS Marketplace ($99/mo or $990/yr): https://aws.amazon.com/marketplace/pp/prodview-dzohi7nnoh3la
- Evaluate or license the engine outputs: https://cybergenic.im/licensing
- Contact: hello@cybergenic.im

<!-- CYBERGENIC_PROOF_UPDATE_START -->
### Latest Out-of-Sample Validation Summary (31 December 2026)

- **Zero-PhosphoSitePlus Pan-Kinase Phosphosite Resolution:** Derived strictly from open-license reference proteomes (UniProtKB, NCBI RefSeq, Ensembl GRCh38) across 30 oncology drug-target genes and 34 regulatory sites with zero PhosphoSitePlus commercial licensing restrictions. Across 6 unseen multi-cancer NCI PDC RefSeq+Ensembl clinical cohorts (979 tumor cases), achieves **64/64 (100.0%) exact site recall and 6,329/6,329 (100.0%) clinical aliquots** with 0 false exacts and 52/52 dual-site regional withholding, beating locked ProtMapper 0.0.29 (54/64, 5,490 aliquots; McNemar p=1.95e-3, BH q=2.86e-3; +839 aliquots) and still beating ProtMapper excluding all EGFR rows (58/58 vs 52/58, p=0.031, BH q=0.035; +677 non-EGFR aliquots across SRC, MET, FGFR1, FGFR2).
- **Unseen 3D Tri-Omic CRC Organoid (PDO) Validation:** Across an external 3D tri-omic human colorectal cancer PDO biobank (n=18 lines, 5,016 curves, 83 drugs), passes **9/10 primary endpoints at BH FDR q<0.05** (EGFR/ERBB 4-drug pool AUC p=0.0039, BH q=0.0049; Nutlin-3a TP53 MUT+CNA AUC p=0.0020, BH q=0.0029, log(IC50) p_perm=0.00098, catching mutation-negative TP53-deleted organoids where MUT-only fails; 18/18 clean microarray RNA abstention with live DNA MUT+CNA gating; MAPK 2-drug pool honestly bounded null p=0.119).
- **Multi-Center Clinical & Preclinical Generalization:** Validated across **N=8,527 patients from 8 US/EU clinical centers** and **1,814 proteomics cases**, plus preclinical drug-screen lift (17.4x Canadian breast separation, -146.4% in-vivo NSCLC PDX tumor-volume shift, thoracic PDX focal CNA-only HR 2.19).
- **Proof Brief DOI:** [10.5281/zenodo.25820847](https://zenodo.org/record/25820847) | **Interactive Panel Audit:** https://cybergenic.im/model-match/panel-audit | **Decision-Change Proof:** https://cybergenic.im/model-match/decision-change-proof
<!-- CYBERGENIC_PROOF_UPDATE_END -->
