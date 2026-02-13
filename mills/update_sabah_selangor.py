#!/usr/bin/env python3
"""Update Sabah, Sarawak, and Selangor files that use different formats.
Sabah uses table-based format with grouped company sections.
These files need new mills appended using the standard ### heading format."""

import json
import os
import re
from datetime import date

MILLS_DIR = os.path.expanduser("~/malaysia-palm-oil-mills/mills_by_state")
EXTRACTED = os.path.expanduser("~/malaysia-palm-oil-mills/extracted/all_mills_extracted.json")
TODAY = date.today().isoformat()


def normalize_name(name):
    if not name:
        return ""
    n = name.strip().lower()
    for s in ["sdn bhd", "sdn. bhd.", "bhd", "palm oil mill", "oil mill",
              "p.o.m.", "pom", "(m)", "mill", "kilang sawit", "kilang"]:
        n = n.replace(s, "")
    n = re.sub(r'[^a-z0-9\s]', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n


def fuzzy_match(name1, name2):
    if name1 == name2:
        return True
    if name1 in name2 or name2 in name1:
        return True
    words1 = set(name1.split())
    words2 = set(name2.split())
    if not words1 or not words2:
        return False
    overlap = words1 & words2
    shorter = min(len(words1), len(words2))
    if shorter > 0 and len(overlap) / shorter >= 0.6:
        return True
    return False


def get_existing_names(content):
    """Extract all mill names from the file in any format."""
    names = set()

    # From field tables: | **Mill Name** | value |
    for m in re.finditer(r'\|\s*\*\*Mill Name\*\*\s*\|\s*(.+?)\s*\|', content, re.IGNORECASE):
        names.add(normalize_name(m.group(1)))

    # From data tables: | # | Mill Name | ...
    for m in re.finditer(r'\|\s*\d+\s*\|\s*(.+?)\s*\|', content):
        n = normalize_name(m.group(1))
        if n and n not in ("mill name", "district", "region"):
            names.add(n)

    # From headings: ### N. Mill Name
    for m in re.finditer(r'###\s+\d+\.\s+(.+)', content):
        names.add(normalize_name(m.group(1)))

    # From ## headings with company/group names
    for m in re.finditer(r'##\s+\d+\.\s+(.+)', content):
        names.add(normalize_name(m.group(1)))

    return names


def generate_mill_entry(mill, number):
    name = mill.get("mill_name", "Unknown Mill")
    company = mill.get("parent_company", "--") or "--"
    lat = mill.get("latitude")
    lon = mill.get("longitude")
    gps = f"{lat}, {lon}" if lat and lon else "--"
    uml = mill.get("uml_id", "--") or "--"
    rspo = mill.get("rspo_status", "--") or "--"
    sources = ", ".join(mill.get("sources", []))

    return f"""
---

### {number}. {name}

| Field | Details |
|-------|---------|
| **Mill Name** | {name} |
| **Operating Company** | -- |
| **Parent Company** | {company} |
| **Address** | -- |
| **District** | -- |
| **GPS Coordinates** | {gps} |
| **Phone** | -- |
| **MSPO Certified** | Unknown |
| **RSPO Status** | {rspo} |
| **Capacity** | Unknown |
| **UML ID** | {uml} |
| **Notes** | Added from PDF extraction ({sources}). Data collected: {TODAY} |
"""


def process_file(filename, state_name):
    filepath = os.path.join(MILLS_DIR, filename)
    if not os.path.exists(filepath):
        return 0

    with open(filepath) as f:
        content = f.read()

    existing_names = get_existing_names(content)

    # Load extracted mills for this state
    with open(EXTRACTED) as f:
        all_mills = json.load(f)

    state_mills = [m for m in all_mills if m.get("state") == state_name]

    # Find new mills
    new_mills = []
    for m in state_mills:
        m_name = normalize_name(m.get("mill_name"))
        if not m_name:
            continue

        is_existing = any(fuzzy_match(m_name, ex) for ex in existing_names)
        if not is_existing:
            has_gps = m.get("latitude") is not None
            has_uml = m.get("uml_id") is not None and str(m.get("uml_id", "")).startswith("PO")
            has_good_name = len(m.get("mill_name", "")) > 3 and not m.get("mill_name", "").startswith("po mill id")
            if has_good_name and (has_gps or has_uml):
                new_mills.append(m)

    # Deduplicate
    seen = {}
    for m in new_mills:
        key = normalize_name(m.get("mill_name"))
        if key not in seen:
            seen[key] = m
        else:
            for field in ["latitude", "longitude", "uml_id", "rspo_status", "parent_company"]:
                if not seen[key].get(field) and m.get(field):
                    seen[key][field] = m[field]
    new_mills = sorted(seen.values(), key=lambda x: x.get("mill_name", ""))

    if not new_mills:
        print(f"  {filename}: no new mills to add")
        return 0

    # Find highest existing number
    numbers = re.findall(r'(?:###|##)\s+(\d+)\.', content)
    if numbers:
        max_num = max(int(n) for n in numbers)
    else:
        max_num = 0

    # Also check table rows for max number
    table_nums = re.findall(r'\|\s*(\d+)\s*\|', content)
    if table_nums:
        table_max = max(int(n) for n in table_nums if int(n) < 1000)
        max_num = max(max_num, table_max)

    # Append new section
    content += f"\n\n---\n\n## Mills Added from PDF Extraction ({TODAY})\n\n"
    content += f"> The following {len(new_mills)} mills were extracted from corporate palm oil mill list PDFs.\n"
    content += "> Data sources include Cargill, Danone, COFCO, Colgate, PZ Cussons, IOI, BASF, FGV IFFCO, BLD, VVF.\n\n"

    for i, m in enumerate(new_mills, start=max_num + 1):
        content += generate_mill_entry(m, i)

    # Update date
    content = re.sub(
        r'(\*\*Last Updated:\*\*)\s*[\d-]+',
        rf'\1 {TODAY}',
        content
    )

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"  {filename}: added {len(new_mills)} new mills (starting at #{max_num + 1})")
    return len(new_mills)


def main():
    total = 0
    total += process_file("sabah.md", "Sabah")
    total += process_file("selangor.md", "Selangor")
    # Sarawak was already handled but check
    # Also do Labuan -> sabah.md and KL -> selangor.md
    print(f"\nTotal new mills added: {total}")


if __name__ == "__main__":
    main()
