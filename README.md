# Bilingual Catalog Cleaner

> Self-made demo/sample project by Mohammed Abdelsalam. It contains only synthetic sample data — no private data, client data, or secrets.

A Python CLI that normalizes Arabic/English product names, standardizes SKUs/categories, removes duplicate catalogue rows, and writes a cleaned CSV plus a JSON QA report.

## Usage

```bash
python3 cleaner.py sample.csv --output cleaned.csv --report qa-report.json
python3 -m pytest -q
```

Input columns: `sku,name_ar,name_en,price,category`.

## Acceptance example

The included sample has 4 rows. Expected QA result:

- Output rows: 3
- Duplicates removed: 1
- Missing Arabic names: 1
- SKU `a-1` becomes `A-1`
- Arabic variants such as `إسبرسو` normalize consistently for matching

## Notes

Normalization is intentionally conservative: Unicode normalization, Arabic diacritic removal, common Arabic letter unification, whitespace cleanup, and English title casing. It does not invent translations or prices.
