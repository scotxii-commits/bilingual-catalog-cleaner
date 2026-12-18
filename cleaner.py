#!/usr/bin/env python3
"""Normalize Arabic/English product catalogues and remove duplicates."""
import argparse, csv, json, re, unicodedata
from pathlib import Path

ARABIC_DIACRITICS = re.compile(r"[\u064b-\u065f\u0670]")
WHITESPACE = re.compile(r"\s+")

def normalize_name(value: str) -> str:
    value = unicodedata.normalize("NFKC", value or "")
    value = ARABIC_DIACRITICS.sub("", value)
    value = value.replace("إ", "ا").replace("أ", "ا").replace("آ", "ا")
    value = value.replace("ة", "ه").replace("ى", "ي")
    value = WHITESPACE.sub(" ", value).strip(" -|")
    return value

def title_case_english(value: str) -> str:
    return value.title() if re.fullmatch(r"[A-Za-z0-9 .&'/-]+", value) else value

def clean_rows(rows):
    seen, cleaned, duplicates = {}, [], []
    for index, row in enumerate(rows, start=2):
        arabic = normalize_name(row.get("name_ar", ""))
        english = title_case_english(normalize_name(row.get("name_en", "")))
        sku = normalize_name(row.get("sku", "")).upper()
        key = (sku or english.lower() or arabic)
        record = {"sku": sku, "name_ar": arabic, "name_en": english,
                  "price": normalize_name(row.get("price", "")),
                  "category": title_case_english(normalize_name(row.get("category", "")))}
        if key in seen:
            duplicates.append({"row": index, "duplicate_of_row": seen[key], "key": key})
        else:
            seen[key] = index
            cleaned.append(record)
    report = {"input_rows": len(rows), "output_rows": len(cleaned),
              "duplicates_removed": len(duplicates), "duplicates": duplicates,
              "missing_arabic": sum(not r["name_ar"] for r in cleaned),
              "missing_english": sum(not r["name_en"] for r in cleaned)}
    return cleaned, report

def main():
    parser = argparse.ArgumentParser(description="Clean a bilingual product catalogue CSV")
    parser.add_argument("input")
    parser.add_argument("--output", default="cleaned.csv")
    parser.add_argument("--report", default="qa-report.json")
    args = parser.parse_args()
    with open(args.input, newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    cleaned, report = clean_rows(rows)
    with open(args.output, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["sku", "name_ar", "name_en", "price", "category"])
        writer.writeheader(); writer.writerows(cleaned)
    Path(args.report).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))

if __name__ == "__main__":
    main()
