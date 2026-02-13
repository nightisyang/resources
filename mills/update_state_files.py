#!/usr/bin/env python3
"""Update state markdown files with extracted PDF data.
1. Fill GPS coordinates for existing mills that are missing them.
2. Append new mills from PDF extraction.
Only adds mills with sufficient data quality (name + at least GPS or UML ID)."""

import json
import os
import re
from datetime import date

MILLS_DIR = os.path.expanduser("~/malaysia-palm-oil-mills/mills_by_state")
EXTRACTED = os.path.expanduser("~/malaysia-palm-oil-mills/extracted/all_mills_extracted.json")
CROSS_REF = os.path.expanduser("~/malaysia-palm-oil-mills/extracted/cross_reference.json")

STATE_FILE_MAP = {
    "Johor": "johor.md",
    "Kedah": "kedah.md",
    "Kelantan": "kelantan.md",
    "Melaka": "melaka.md",
    "Negeri Sembilan": "negeri_sembilan.md",
    "Pahang": "pahang.md",
    "Penang": "penang_perlis.md",
    "Perlis": "penang_perlis.md",
    "Perak": "perak.md",
    "Sabah": "sabah.md",
    "Sarawak": "sarawak.md",
    "Selangor": "selangor.md",
    "Terengganu": "terengganu.md",
    "Kuala Lumpur": "selangor.md",
    "Labuan": "sabah.md",
}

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


def fill_gps_in_content(content, gps_fills):
    """Fill GPS coordinates for existing mills that are missing them."""
    fills_done = 0

    for fill in gps_fills:
        mill_name = fill["existing_name"]
        lat = fill["lat"]
        lon = fill["lon"]

        # Find the mill's GPS field and update it
        # Pattern: | **GPS Coordinates** | -- | or | **GPS Coordinates** | Unknown |
        # We need to find the right one (near the mill name)

        # Find the section for this mill
        escaped_name = re.escape(mill_name)
        # Look for the mill name in a table row or heading
        section_pattern = re.compile(
            rf'({escaped_name}.*?(?:\|\s*\*\*GPS Coordinates?\*\*\s*\|\s*)(--|\s*Unknown\s*|\s*Not available\s*|\s*)(\s*\|))',
            re.DOTALL | re.IGNORECASE
        )

        match = section_pattern.search(content)
        if match:
            old = match.group(0)
            # Replace the GPS value
            new = re.sub(
                r'(\|\s*\*\*GPS Coordinates?\*\*\s*\|\s*)(--|\s*Unknown\s*|\s*Not available\s*|\s*)(\s*\|)',
                rf'\g<1>{lat}, {lon}\3',
                old,
                count=1
            )
            if old != new:
                content = content.replace(old, new, 1)
                fills_done += 1

    return content, fills_done


def generate_mill_entry(mill, number):
    """Generate a markdown entry for a new mill using simplified format."""
    name = mill.get("mill_name", "Unknown Mill")
    company = mill.get("parent_company", "--")
    lat = mill.get("latitude")
    lon = mill.get("longitude")
    gps = f"{lat}, {lon}" if lat and lon else "--"
    uml = mill.get("uml_id", "--") or "--"
    rspo = mill.get("rspo_status", "--") or "--"
    sources = ", ".join(mill.get("sources", []))

    entry = f"""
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
    return entry


def count_existing_mills(content):
    """Count the number of existing mill entries (### N. headings)."""
    matches = re.findall(r'###\s+(\d+)\.', content)
    if matches:
        return max(int(m) for m in matches)
    return 0


def update_header_count(content, new_total):
    """Update the total mills count in the header."""
    content = re.sub(
        r'(\*\*Total Mills Identified:\*\*)\s*\d+',
        rf'\1 {new_total}',
        content
    )
    content = re.sub(
        r'(\*\*Last Updated:\*\*)\s*[\d-]+',
        rf'\1 {TODAY}',
        content
    )
    return content


def main():
    with open(EXTRACTED) as f:
        all_mills = json.load(f)

    with open(CROSS_REF) as f:
        cross_ref = json.load(f)

    # Group mills by state file
    by_file = {}
    for m in all_mills:
        state = m.get("state")
        if not state:
            continue
        filename = STATE_FILE_MAP.get(state)
        if filename:
            by_file.setdefault(filename, []).append(m)

    # Group GPS fills by state file
    gps_by_file = {}
    for fill in cross_ref.get("gps_fills", []):
        filename = fill["file"]
        gps_by_file.setdefault(filename, []).append(fill)

    total_gps_filled = 0
    total_new_added = 0

    for filename in sorted(set(STATE_FILE_MAP.values())):
        filepath = os.path.join(MILLS_DIR, filename)
        if not os.path.exists(filepath):
            continue

        with open(filepath, 'r') as f:
            content = f.read()

        original_content = content

        # 1. Fill GPS coordinates
        gps_fills = gps_by_file.get(filename, [])
        if gps_fills:
            # Deduplicate GPS fills — pick first GPS for each mill name
            seen_fills = {}
            for fill in gps_fills:
                key = fill["existing_name"]
                if key not in seen_fills:
                    seen_fills[key] = fill
            unique_fills = list(seen_fills.values())

            content, fills_done = fill_gps_in_content(content, unique_fills)
            total_gps_filled += fills_done
            if fills_done:
                print(f"  {filename}: filled {fills_done} GPS coordinates")

        # 2. Add new mills
        pdf_mills = by_file.get(filename, [])
        if not pdf_mills:
            if content != original_content:
                with open(filepath, 'w') as f:
                    f.write(content)
            continue

        # Parse existing mill names for dedup
        existing_names = set()
        for match in re.finditer(r'\|\s*\*\*Mill Name\*\*\s*\|\s*(.+?)\s*\|', content, re.IGNORECASE):
            existing_names.add(normalize_name(match.group(1)))
        # Also from table format
        for match in re.finditer(r'\|\s*\d+\s*\|\s*(.+?)\s*\|', content):
            existing_names.add(normalize_name(match.group(1)))
        # From headings
        for match in re.finditer(r'###\s+\d+\.\s+(.+)', content):
            existing_names.add(normalize_name(match.group(1)))

        # Find new mills (not matching any existing)
        new_mills = []
        for m in pdf_mills:
            m_name = normalize_name(m.get("mill_name"))
            if not m_name:
                continue

            # Check if already exists
            is_existing = False
            for ex in existing_names:
                if fuzzy_match(m_name, ex):
                    is_existing = True
                    break

            if not is_existing:
                # Only add mills with sufficient data quality
                has_gps = m.get("latitude") is not None and m.get("longitude") is not None
                has_uml = m.get("uml_id") is not None and str(m.get("uml_id", "")).startswith("PO")
                has_good_name = len(m.get("mill_name", "")) > 3 and not m.get("mill_name", "").startswith("po mill id")

                if has_good_name and (has_gps or has_uml):
                    new_mills.append(m)

        # Deduplicate new mills by normalized name
        seen_new = {}
        for m in new_mills:
            key = normalize_name(m.get("mill_name"))
            if key not in seen_new:
                seen_new[key] = m
            else:
                # Merge data into existing
                existing = seen_new[key]
                for field in ["latitude", "longitude", "uml_id", "rspo_status", "parent_company"]:
                    if not existing.get(field) and m.get(field):
                        existing[field] = m[field]

        new_mills = list(seen_new.values())

        if new_mills:
            # Sort by name
            new_mills.sort(key=lambda x: x.get("mill_name", ""))

            # Get current highest mill number
            current_max = count_existing_mills(content)

            # Append new mills section
            content += f"\n\n---\n\n## Mills Added from PDF Extraction ({TODAY})\n\n"
            content += f"> The following {len(new_mills)} mills were extracted from corporate palm oil mill list PDFs.\n"
            content += "> Data sources include Cargill, Danone, COFCO, Colgate, PZ Cussons, IOI, BASF, FGV IFFCO, BLD, VVF.\n\n"

            for i, m in enumerate(new_mills, start=current_max + 1):
                content += generate_mill_entry(m, i)

            total_new_added += len(new_mills)
            print(f"  {filename}: added {len(new_mills)} new mills")

            # Update header count
            new_total = current_max + len(new_mills)
            content = update_header_count(content, new_total)

        # Write if changed
        if content != original_content:
            with open(filepath, 'w') as f:
                f.write(content)

    print(f"\nTotal GPS coordinates filled: {total_gps_filled}")
    print(f"Total new mills added: {total_new_added}")


if __name__ == "__main__":
    main()
