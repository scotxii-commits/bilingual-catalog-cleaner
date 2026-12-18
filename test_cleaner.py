from cleaner import clean_rows, normalize_name

def test_normalize_arabic():
    assert normalize_name("  إسبرسو   عربي  ") == "اسبرسو عربي"

def test_dedupe_and_qa():
    rows = [
        {"sku": "a-1", "name_ar": "قهوة", "name_en": "coffee beans", "price": "5", "category": "drinks"},
        {"sku": "A-1", "name_ar": "قهوة", "name_en": "Coffee Beans", "price": "5", "category": "Drinks"},
        {"sku": "b-2", "name_ar": "", "name_en": "green tea", "price": "3", "category": "drinks"},
    ]
    cleaned, report = clean_rows(rows)
    assert len(cleaned) == 2
    assert cleaned[0]["sku"] == "A-1"
    assert report["duplicates_removed"] == 1
    assert report["missing_arabic"] == 1
