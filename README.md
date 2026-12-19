# Cybergenic Open Data Examples (AWS Registry of Open Data)

Official tutorial notebooks and descriptive documentation for the **Cybergenic Open Cancer Genomics Datasets** sponsored through the AWS Open Data Sponsorship Program.

## Contents

- [`cybergenic-open-cancer-genomics/get-to-know-a-dataset.ipynb`](cybergenic-open-cancer-genomics/get-to-know-a-dataset.ipynb): 101-level guided tour following the AWS Open Data *Get To Know A Dataset* template (bucket prefix layout, data loading with `boto3` + Polars, 2D vs. 3D organoid expression fidelity and 3,094-model modality readiness visualizations, clinical translation example, and community challenge).
- [`cybergenic-open-cancer-genomics/cybergenic_cli_quickstart.py`](cybergenic-open-cancer-genomics/cybergenic_cli_quickstart.py): One-command walkthrough using the zero-dependency Apache-2.0 [`cybergenic`](https://github.com/founden-bot/cybergenic) Python SDK/CLI to audit CRISPR target lists (17,916-gene 3-Axis Atlas + Complex I 41-subunit deduplication + 26-gene HCMI GDC STAR-Counts QC guard), audit cancer cell-line panels from S3, and cryptographically SHA-256 verify the 2026 Technical Preprint PDF.
- [`cybergenic-open-cancer-genomics/README.md`](cybergenic-open-cancer-genomics/README.md): Complete descriptive documentation, S3 prefix architecture, data dictionary, licensing terms, and AWS CLI / Amazon Athena access examples.

## Links

- **2026 Technical Preprint & Python CLI:** https://cybergenic.im/preprints
- **Python SDK & CLI (Apache-2.0):** https://github.com/founden-bot/cybergenic
- **Live Documentation:** https://cybergenic.im/data/aws-open-data
- **DataCite DOI:** https://doi.org/10.57967/hf/12552
- **Software Heritage Archive:** https://archive.softwareheritage.org/swh:1:snp:22136808de33fba4eb7cd61fd3929802b916c226/
- **Interactive Colab Notebook:** https://colab.research.google.com/github/founden-bot/cybergenic/blob/main/notebooks/cybergenic_fidelity_audit_colab.ipynb
- **Interactive Explorer:** https://cybergenic.im/fidelity-atlas
- **Contact:** hello@cybergenic.im
