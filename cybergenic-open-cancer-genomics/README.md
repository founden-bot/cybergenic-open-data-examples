# Cybergenic Open Cancer Genomics Datasets

Descriptive documentation for the **Cybergenic Open Cancer Genomics Datasets** hosted through the AWS Open Data Sponsorship Program (managed by [Cybergenic / O-mega Enterprise, Inc.](https://cybergenic.im)).

- **Web documentation:** https://cybergenic.im/data/aws-open-data
- **Tutorial notebook:** [`get-to-know-a-dataset.ipynb`](get-to-know-a-dataset.ipynb)
- **Permanent DataCite DOI:** [`10.57967/hf/12552`](https://doi.org/10.57967/hf/12552)
- **Live S3 bucket:** `s3://cybergenic-open-cancer-genomics/` (region `us-east-1`, public read-only, unsigned access; 28 objects, 7.34 MB, SHA-256 verified)
- **SNS notifications topic:** `arn:aws:sns:us-east-1:879275151272:cybergenic-open-cancer-genomics-object_created`
- **Byte-identical DataCite DOI mirror:** https://huggingface.co/datasets/cybergenic/preclinical-model-fidelity-atlas

## S3 Bucket Layout

```text
s3://cybergenic-open-cancer-genomics/
  README.txt
  LICENSE.txt
  metadata/
    manifest.json
    SHA256SUMS
  data/
    preclinical-fidelity-atlas/          # CC BY 4.0 (DOI 10.57967/hf/12552)
      csv/
        fidelity_atlas_656_genes.csv
        tcga_scarcity_151_loci.csv
      json/
        fidelity_atlas_656_genes.json
        modality_readiness_3094_models.json
        lineage_fidelity_scorecard_35_lineages.json
        biallelic_tsg_12_genes.json
        coalteration_tractability_129_pairs.json
        exclusivity_tractability_120_pairs.json
        collateral_sensitivity_12x12.json
    clinical-translation/                # CC BY 4.0 (aggregate summary contrasts only)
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
    cell-line-qc/                        # CC BY-NC 4.0 (cell-line resemblance & genotype QC)
      csv/
        cell-line-tumour-resemblance.csv
        cell-line-behaviour-crispr-24q4.csv
  docs/
    data-dictionary.md
    cybergenic-2026-complete-loss-zygosity-clinical-translation.pdf
```

## Collections and Data Dictionary

1. **`data/preclinical-fidelity-atlas/` (CC BY 4.0):**
   - `fidelity_atlas_656_genes.csv`: 656 actionable oncology genes across 27 non-overlapping biological layers (`gene`, `layer`, `depmap_2d_med`, `hcmi_3d_med`, `tcga_primary_med`, `hcmi_qc_flag`). Expression values are within-sample monotone-invariant protein-coding rank percentiles (0 to 1).
   - `tcga_scarcity_151_loci.csv`: 151 recurrent TCGA alteration loci audited across 2D cell lines, 3D NCI HCMI organoids, and 454 open PDXs (`status_3d_pdx` distinguishes `rescued_by_3d_or_pdx` vs `universal_open_desert`).
   - `modality_readiness_3094_models.json`: Compact 12-modality readiness index across 3,094 open models (2,005 DepMap 24Q4 2D cell lines, 635 NCI HCMI 3D organoids, 261 CHOP/PPTC pediatric PDXs, 105 Mayo Clinic GBM PDXs, 88 MD Anderson Prostate PDXs). Status codes: `0=unmeasured`, `1=baseline`, `2=primed`, `3=caution_trap`, `4=mixed_signals`.
   - `lineage_fidelity_scorecard_35_lineages.json`, `biallelic_tsg_12_genes.json`, `coalteration_tractability_129_pairs.json`, `exclusivity_tractability_120_pairs.json`, `collateral_sensitivity_12x12.json`.
2. **`data/clinical-translation/` (CC BY 4.0):**
   - 52 preregistered multivariable survival and real-world time-on-treatment (rwTOT) summary contrasts across 28,117 human cancer patients (MSK-CHORD, Samstein ICI, TCGA PanCancer Atlas, SU2C/PCF mCRPC). Zero patient-level rows.
3. **`data/coalteration-scan/` (CC BY-NC 4.0):**
   - Burden-aware co-occurrence and mutual exclusivity statistics (`scan_pair_stats.parquet`) and clinical group mutation frequencies (`gene_groups.parquet`) across 59 tumour cohorts (196,184 tests, 63,279 distinct pairs).
4. **`data/cell-line-qc/` (CC BY-NC 4.0):**
   - Cell-line to primary-tumour transcriptional resemblance, CRISPR behaviour, and wild-type-by-absence genotype QC benchmarks.

## Licensing and Citation

- `data/preclinical-fidelity-atlas/` and `data/clinical-translation/` are licensed under **CC BY 4.0** (https://creativecommons.org/licenses/by/4.0/).
- `data/coalteration-scan/` and `data/cell-line-qc/` are licensed under **CC BY-NC 4.0** (https://creativecommons.org/licenses/by-nc/4.0/) to respect upstream MSK-IMPACT / MSK-CHORD non-commercial terms.
- All files are free to access with zero registration or payment required and include SHA-256 checksums (`metadata/SHA256SUMS`).

Citation:
> Cybergenic (O-mega Enterprise, Inc.) (2026). Cybergenic Open Cancer Genomics Datasets (Version 2026-12-18). DataCite DOI: https://doi.org/10.57967/hf/12552. Documentation: https://cybergenic.im/data/aws-open-data
