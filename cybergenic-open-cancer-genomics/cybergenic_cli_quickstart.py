#!/usr/bin/env python3
"""
Quickstart script demonstrating the Apache-2.0 cybergenic Python SDK against
AWS Open Data (s3://cybergenic-open-cancer-genomics) and https://cybergenic.im/api/v1.

Install:
    pip install https://github.com/founden-bot/cybergenic/releases/download/v1.0.0/cybergenic-1.0.0-py3-none-any.whl
"""

from cybergenic import CybergenicClient


def main() -> None:
    client = CybergenicClient()

    print("1. Auditing CRISPR targets (3-Axis Atlas + Complex I dedup + 26-gene HCMI QC):")
    genes = client.audit_genes(["CKS1B", "PRDX1", "NDUFA1", "NDUFB10", "ILK", "ATP6V0C"])
    for rec in genes["records"]:
        print(f"  {rec['gene']:8s} tier={rec['tier_code']} flags={rec['audit_flags']}")
    for w in genes["warnings"]:
        print("  WARNING:", w)

    print("\n2. Auditing cancer cell-line panel streamed from AWS Open Data S3:")
    models = client.audit_models(["A549", "CAL-51", "CAL-148", "NCI-H1299"])
    for rec in models["records"]:
        print(f"  {rec['name']:10s} ({rec['depmap_id']}) verdict={rec['verdict']} flags={rec['audit_flags']}")

    print("\n3. Verifying Technical Preprint PDF SHA-256 on AWS Open Data S3:")
    chk = client.verify_s3_file(
        "preprints/Cybergenic-2026-Preclinical-Fidelity-Failure-Modes-Technical-Preprint.pdf"
    )
    print(f"  verified={chk['verified']} bytes={chk['size_bytes']} sha256={chk['sha256_actual'][:16]}...")


if __name__ == "__main__":
    main()
