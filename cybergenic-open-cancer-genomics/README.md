# Cybergenic Open Cancer Genomics Datasets (open layer)

Descriptive documentation for the **open** layer of the Cybergenic Open Cancer Genomics data, hosted through the AWS Open Data Sponsorship Program (managed by [Cybergenic / O-mega Enterprise, Inc.](https://cybergenic.im)).

The engine's fidelity atlas, model-selection, proteome and confounder tables that were previously listed here are **licensed intellectual property as of 24 December 2026** and are no longer distributed openly. To evaluate or license them, see https://cybergenic.im/licensing.

- **Web documentation:** https://cybergenic.im/data/aws-open-data
- **Live S3 bucket:** `s3://cybergenic-open-cancer-genomics/` (region `us-east-1`, public read-only, unsigned access)

## S3 Bucket Layout (open layer)

```text
s3://cybergenic-open-cancer-genomics/
  README.txt
  LICENSE.txt
  metadata/
    manifest.json
    SHA256SUMS
  data/
    clinical-translation/                # CC BY 4.0 (aggregate summary contrasts only, no names)
      csv/
        human_clinical_translation_nsclc.csv
        human_clinical_translation_pancancer_25k.csv
        program50_non_msk_replication_and_liver_tropism.csv
        program50_m2_gbm_and_3organ_tropism.csv
        program51_drug_specific_rwtot_msk_chord.csv
      json/
        human_clinical_translation_8144_nsclc.json
        human_clinical_translation_25352_patients.json
        human_clinical_translation_27547_patients.json
        human_clinical_translation_28117_patients.json
    coalteration-scan/                   # CC BY-NC 4.0 (burden-aware tumour co-alteration tests)
      parquet/
        scan_pair_stats.parquet
        gene_groups.parquet
  preprints/
    Cybergenic-2026-Preclinical-Fidelity-Failure-Modes-Technical-Preprint.pdf
```

## Access

```bash
aws s3 ls s3://cybergenic-open-cancer-genomics/ --no-sign-request
aws s3 cp s3://cybergenic-open-cancer-genomics/data/coalteration-scan/parquet/scan_pair_stats.parquet . --no-sign-request
```

The engine outputs (fidelity atlas, model-selection, proteome and confounder tables, corrected target evidence) are available for evaluation or licence from O-mega Enterprise, Inc. at https://cybergenic.im/licensing.
