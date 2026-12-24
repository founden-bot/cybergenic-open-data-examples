#!/usr/bin/env python3
"""
Quickstart for the OPEN, keyless layer of Cybergenic's cancer-genomics data
(https://cybergenic.im/api/v1). No SDK and no key are needed for these.

Cybergenic's engine outputs (corrected target evidence, the model-fidelity
frontier and atlas, model-selection, proteome and screen-confounder tables) are
the company's licensed intellectual property. Evaluate or license them at
https://cybergenic.im/licensing (contracting party: O-mega Enterprise, Inc.).
"""
import json
import urllib.request

BASE = "https://cybergenic.im/api/v1"


def get(path: str):
    with urllib.request.urlopen(f"{BASE}{path}", timeout=30) as r:
        return json.load(r)


def main() -> None:
    print("1. Per-cancer-type model-class fidelity verdict (Finding A, open):")
    mcf = get("/model-class-fidelity")
    print(f"   {mcf.get('title', 'model-class fidelity')}: {mcf.get('verdict', mcf.get('total_contrasts'))}")

    print("\n2. Human clinical-translation benchmark (aggregate contrasts, open):")
    ct = get("/clinical-translation")
    print(f"   contrasts: {ct.get('total_contrasts')} | patients audited: {ct.get('total_patients_audited')}")

    print("\n3. Corrections we reported to DepMap and Cellosaurus (errata, open):")
    rc = get("/record-corrections")
    n = len(rc.get("corrections", rc.get("records", [])))
    print(f"   {n} record corrections published openly.")

    print("\nThe named, actionable engine outputs are licensed: https://cybergenic.im/licensing")


if __name__ == "__main__":
    main()
