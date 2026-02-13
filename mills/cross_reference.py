#!/usr/bin/env python3
"""Cross-reference extracted PDF data with existing state markdown files.
Identifies: new mills, GPS gaps to fill, data enrichment opportunities."""

import json
import os
import re

MILLS_DIR = os.path.expanduser("~/malaysia-palm-oil-mills/mills_by_state")
EXTRACTED = os.path.expanduser("~/malaysia-palm-oil-mills/extracted/all_mills_extracted.json")
REPORT_PATH = os.path.expanduser("~/malaysia-palm-oil-mills/EXTRACTION_REPORT.md")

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


def normalize_name(name):
    """Normalize mill name for matching."""
    if not name:
        return ""
    n = name.strip().lower()
    # Remove common suffixes
    for s in ["sdn bhd", "sdn. bhd.", "bhd", "palm oil mill", "oil mill",
              "p.o.m.", "pom", "(m)", "mill", "kilang sawit", "kilang"]:
        n = n.replace(s, "")
    n = re.sub(r'[^a-z0-9\s]', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    return n


def extract_mills_from_md(filepath):
    """Parse existing mill names and data from a state markdown file."""
    with open(filepath, 'r') as f:
        content = f.read()

    mills = {}

    # Find mill names in table rows: | **Mill Name** | <value> |
    mill_name_pattern = re.compile(r'\|\s*\*\*Mill Name\*\*\s*\|\s*(.+?)\s*\|', re.IGNORECASE)
    gps_pattern = re.compile(r'\|\s*\*\*GPS Coordinates?\*\*\s*\|\s*(.+?)\s*\|', re.IGNORECASE)
    uml_pattern = re.compile(r'\|\s*\*\*UML ID[^|]*\*\*\s*\|\s*(.+?)\s*\|', re.IGNORECASE)
    rspo_pattern = re.compile(r'\|\s*\*\*RSPO[^|]*\*\*\s*\|\s*(.+?)\s*\|', re.IGNORECASE)
    company_pattern = re.compile(r'\|\s*\*\*(?:Parent|Operating)[^|]*Company\*\*\s*\|\s*(.+?)\s*\|', re.IGNORECASE)

    # Also look for table format: | # | Mill Name | District | ...
    table_row_pattern = re.compile(r'\|\s*\d+\s*\|\s*(.+?)\s*\|(.+?)\|', re.MULTILINE)

    # Extract individual mill entries (### heading based)
    sections = re.split(r'(?=###\s+\d+\.)', content)

    for section in sections:
        name_match = mill_name_pattern.search(section)
        if not name_match:
            # Try heading: ### 1. Mill Name
            heading_match = re.search(r'###\s+\d+\.\s+(.+)', section)
            if heading_match:
                raw_name = heading_match.group(1).strip()
            else:
                continue
        else:
            raw_name = name_match.group(1).strip()

        normalized = normalize_name(raw_name)
        if not normalized:
            continue

        gps_match = gps_pattern.search(section)
        has_gps = False
        if gps_match:
            gps_val = gps_match.group(1).strip()
            has_gps = gps_val and gps_val not in ("--", "Unknown", "Not available", "")

        uml_match = uml_pattern.search(section)
        has_uml = False
        if uml_match:
            uml_val = uml_match.group(1).strip()
            has_uml = uml_val and uml_val.startswith("PO") and len(uml_val) > 5

        rspo_match = rspo_pattern.search(section)
        has_rspo = False
        if rspo_match:
            rspo_val = rspo_match.group(1).strip()
            has_rspo = rspo_val and rspo_val not in ("--", "Unknown", "Not available", "")

        mills[normalized] = {
            "raw_name": raw_name,
            "has_gps": has_gps,
            "has_uml": has_uml,
            "has_rspo": has_rspo,
        }

    # Also parse table-format mills (Sabah, Sarawak use this)
    table_sections = re.findall(r'\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|', content)
    for row in table_sections:
        cells = [c.strip() for c in row.split("|") if c.strip()]
        if len(cells) >= 2:
            # Check if first cell is a number
            if cells[0].isdigit() or cells[0].replace("-", "").replace(",", "").isdigit():
                raw_name = cells[1].strip()
                normalized = normalize_name(raw_name)
                if normalized and normalized not in mills:
                    # Check if GPS exists in this row
                    has_gps = any(re.search(r'\d+\.\d+.*,.*\d+\.\d+', c) for c in cells)
                    mills[normalized] = {
                        "raw_name": raw_name,
                        "has_gps": has_gps,
                        "has_uml": any("PO100" in c for c in cells),
                        "has_rspo": any("rspo" in c.lower() or "certified" in c.lower() for c in cells),
                    }

    return mills


def fuzzy_match(name1, name2):
    """Check if two normalized names are similar enough to be the same mill."""
    if name1 == name2:
        return True
    # Check containment (one name is a substring of the other)
    if name1 in name2 or name2 in name1:
        return True
    # Check word overlap
    words1 = set(name1.split())
    words2 = set(name2.split())
    if not words1 or not words2:
        return False
    overlap = words1 & words2
    # If >60% of the shorter name's words match
    shorter = min(len(words1), len(words2))
    if shorter > 0 and len(overlap) / shorter >= 0.6:
        return True
    return False


def main():
    # Load extracted mills
    with open(EXTRACTED) as f:
        extracted = json.load(f)

    print(f"Loaded {len(extracted)} extracted mills")

    # Group by state
    by_state = {}
    for m in extracted:
        st = m.get("state")
        if st:
            by_state.setdefault(st, []).append(m)

    # Process each state
    report_lines = [
        "# PDF Extraction Report",
        "",
        f"> **Date:** 2026-02-13",
        f"> **Total unique mills extracted from PDFs:** {len(extracted)}",
        f"> **GPS coverage:** {sum(1 for m in extracted if m.get('latitude'))}/{len(extracted)} ({100*sum(1 for m in extracted if m.get('latitude'))/len(extracted):.1f}%)",
        "",
        "## Sources Processed",
        "",
        "| Source PDF | Malaysian Mills |",
        "|-----------|----------------|",
    ]

    # Source counts
    source_counts = {}
    for m in extracted:
        for s in m.get("sources", []):
            source_counts[s] = source_counts.get(s, 0) + 1
    for src, cnt in sorted(source_counts.items(), key=lambda x: -x[1]):
        report_lines.append(f"| {src} | {cnt} |")

    report_lines.extend([
        "",
        "## Failed Downloads",
        "",
        "- Unilever (redirected to HTML)",
        "- PepsiCo 2021 & 2023 (access denied)",
        "- Flora/Upfield (connection timeout)",
        "- MPOB Overview 2024/2023 (connection timeout)",
        "",
        "---",
        "",
        "## Cross-Reference by State",
        "",
    ])

    total_new = 0
    total_gps_fills = 0
    total_enriched = 0
    state_summaries = []

    for state in sorted(by_state.keys()):
        filename = STATE_FILE_MAP.get(state)
        if not filename:
            continue

        filepath = os.path.join(MILLS_DIR, filename)
        if not os.path.exists(filepath):
            continue

        existing = extract_mills_from_md(filepath)
        pdf_mills = by_state[state]

        new_mills = []
        gps_fills = []
        enrichments = []
        matched = 0

        for pm in pdf_mills:
            pm_name = normalize_name(pm.get("mill_name"))
            if not pm_name:
                continue

            # Try to match with existing
            found = False
            for ex_name, ex_data in existing.items():
                if fuzzy_match(pm_name, ex_name):
                    found = True
                    matched += 1

                    # Check for GPS fill opportunity
                    if not ex_data["has_gps"] and pm.get("latitude") and pm.get("longitude"):
                        gps_fills.append({
                            "existing_name": ex_data["raw_name"],
                            "lat": pm["latitude"],
                            "lon": pm["longitude"],
                            "source": pm.get("sources", [""])[0],
                        })

                    # Check for UML fill
                    if not ex_data["has_uml"] and pm.get("uml_id"):
                        enrichments.append({
                            "existing_name": ex_data["raw_name"],
                            "field": "UML ID",
                            "value": pm["uml_id"],
                            "source": pm.get("sources", [""])[0],
                        })

                    # Check for RSPO fill
                    if not ex_data["has_rspo"] and pm.get("rspo_status"):
                        enrichments.append({
                            "existing_name": ex_data["raw_name"],
                            "field": "RSPO Status",
                            "value": pm["rspo_status"],
                            "source": pm.get("sources", [""])[0],
                        })

                    # Check for parent company
                    if pm.get("parent_company"):
                        enrichments.append({
                            "existing_name": ex_data["raw_name"],
                            "field": "Parent Company",
                            "value": pm["parent_company"],
                            "source": pm.get("sources", [""])[0],
                        })

                    break

            if not found:
                new_mills.append(pm)

        total_new += len(new_mills)
        total_gps_fills += len(gps_fills)
        total_enriched += len(enrichments)

        report_lines.append(f"### {state}")
        report_lines.append("")
        report_lines.append(f"- **Existing mills in docs:** {len(existing)}")
        report_lines.append(f"- **Extracted from PDFs:** {len(pdf_mills)}")
        report_lines.append(f"- **Matched to existing:** {matched}")
        report_lines.append(f"- **New mills (not in docs):** {len(new_mills)}")
        report_lines.append(f"- **GPS fills available:** {len(gps_fills)}")
        report_lines.append(f"- **Other enrichments:** {len(enrichments)}")
        report_lines.append("")

        if gps_fills:
            report_lines.append("**GPS coordinates to add:**")
            report_lines.append("")
            report_lines.append("| Mill | Latitude | Longitude | Source |")
            report_lines.append("|------|----------|-----------|--------|")
            for g in gps_fills[:20]:
                report_lines.append(f"| {g['existing_name']} | {g['lat']} | {g['lon']} | {g['source']} |")
            if len(gps_fills) > 20:
                report_lines.append(f"| ... | ({len(gps_fills)-20} more) | | |")
            report_lines.append("")

        if new_mills:
            report_lines.append(f"**New mills to add ({len(new_mills)}):**")
            report_lines.append("")
            report_lines.append("| Mill Name | Parent Company | GPS | UML ID | Source |")
            report_lines.append("|-----------|---------------|-----|--------|--------|")
            for nm in sorted(new_mills, key=lambda x: x.get("mill_name", "")):
                gps_str = f"{nm.get('latitude', '--')}, {nm.get('longitude', '--')}" if nm.get("latitude") else "--"
                report_lines.append(f"| {nm.get('mill_name', '')} | {nm.get('parent_company', '--')} | {gps_str} | {nm.get('uml_id', '--')} | {nm.get('sources', [''])[0]} |")
            report_lines.append("")

        report_lines.append("---")
        report_lines.append("")

        state_summaries.append({
            "state": state,
            "existing": len(existing),
            "extracted": len(pdf_mills),
            "matched": matched,
            "new_mills": len(new_mills),
            "gps_fills": len(gps_fills),
        })

    # Summary
    report_lines.insert(7, "")
    report_lines.insert(7, f"> **New mills identified:** {total_new}")
    report_lines.insert(7, f"> **GPS coordinates to fill:** {total_gps_fills}")

    report_lines.extend([
        "",
        "## Summary",
        "",
        "| State | Existing | Extracted | Matched | New | GPS Fills |",
        "|-------|----------|-----------|---------|-----|-----------|",
    ])
    for ss in state_summaries:
        report_lines.append(f"| {ss['state']} | {ss['existing']} | {ss['extracted']} | {ss['matched']} | {ss['new_mills']} | {ss['gps_fills']} |")

    report_lines.extend([
        "",
        f"**Totals:** {total_new} new mills, {total_gps_fills} GPS fills, {total_enriched} data enrichments",
        "",
    ])

    # Write report
    with open(REPORT_PATH, "w") as f:
        f.write("\n".join(report_lines))

    print(f"\nReport written to: {REPORT_PATH}")
    print(f"New mills: {total_new}")
    print(f"GPS fills: {total_gps_fills}")
    print(f"Enrichments: {total_enriched}")

    # Also save cross-ref data as JSON for the update script
    cross_ref = {
        "new_mills": [],
        "gps_fills": [],
        "enrichments": [],
    }

    for state in sorted(by_state.keys()):
        filename = STATE_FILE_MAP.get(state)
        if not filename:
            continue
        filepath = os.path.join(MILLS_DIR, filename)
        if not os.path.exists(filepath):
            continue

        existing = extract_mills_from_md(filepath)
        pdf_mills = by_state[state]

        for pm in pdf_mills:
            pm_name = normalize_name(pm.get("mill_name"))
            if not pm_name:
                continue

            found = False
            for ex_name, ex_data in existing.items():
                if fuzzy_match(pm_name, ex_name):
                    found = True
                    if not ex_data["has_gps"] and pm.get("latitude"):
                        cross_ref["gps_fills"].append({
                            "state": state,
                            "file": filename,
                            "existing_name": ex_data["raw_name"],
                            "lat": pm["latitude"],
                            "lon": pm["longitude"],
                        })
                    break

            if not found:
                pm_copy = dict(pm)
                pm_copy["_state_file"] = filename
                cross_ref["new_mills"].append(pm_copy)

    with open(os.path.join(os.path.dirname(EXTRACTED), "cross_reference.json"), "w") as f:
        json.dump(cross_ref, f, indent=2)


if __name__ == "__main__":
    main()
