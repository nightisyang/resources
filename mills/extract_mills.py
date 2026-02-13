#!/usr/bin/env python3
"""Extract Malaysian palm oil mill data from downloaded PDFs using pdfplumber.
Handles large/complex PDFs gracefully with per-page processing and timeout."""

import json
import os
import re
import signal
import sys
import traceback
import pdfplumber

PDF_DIR = os.path.expanduser("~/malaysia-palm-oil-mills/downloaded_pdfs")
OUT_DIR = os.path.expanduser("~/malaysia-palm-oil-mills/extracted")

# Per-PDF timeout in seconds
PDF_TIMEOUT = 120

MALAYSIAN_STATES = [
    "johor", "kedah", "kelantan", "melaka", "malacca",
    "negeri sembilan", "pahang", "penang", "pulau pinang",
    "perak", "perlis", "sabah", "sarawak", "selangor",
    "terengganu", "kuala lumpur", "putrajaya", "labuan",
]

STATE_NORMALIZE = {
    "malacca": "Melaka",
    "pulau pinang": "Penang",
    "p. pinang": "Penang",
    "p.pinang": "Penang",
    "n. sembilan": "Negeri Sembilan",
    "n.sembilan": "Negeri Sembilan",
    "negeri sembilan": "Negeri Sembilan",
    "johor": "Johor",
    "kedah": "Kedah",
    "kelantan": "Kelantan",
    "melaka": "Melaka",
    "pahang": "Pahang",
    "penang": "Penang",
    "perak": "Perak",
    "perlis": "Perlis",
    "sabah": "Sabah",
    "sarawak": "Sarawak",
    "selangor": "Selangor",
    "terengganu": "Terengganu",
    "trengganu": "Terengganu",
    "kuala lumpur": "Kuala Lumpur",
    "labuan": "Labuan",
    "putrajaya": "Putrajaya",
}


class TimeoutError(Exception):
    pass


def timeout_handler(signum, frame):
    raise TimeoutError("PDF processing timed out")


def normalize_state(s):
    if not s:
        return None
    s_clean = s.strip().lower()
    for key, val in STATE_NORMALIZE.items():
        if key in s_clean:
            return val
    return s.strip()


def is_malaysian(row_dict):
    country = (row_dict.get("country") or "").strip().lower()
    state = (row_dict.get("state") or "").strip().lower()
    if "malaysia" in country:
        return True
    if country and "malaysia" not in country:
        return False
    for ms in MALAYSIAN_STATES:
        if ms in state:
            return True
    return False


def parse_gps(val):
    if not val:
        return None
    val = str(val).strip()
    if not val or val in ("-", "N/A", "n/a", "NA", ""):
        return None
    # Remove degree symbols and other noise
    val = re.sub(r'[°º]', '', val)
    try:
        f = float(val)
        # Malaysian coords: lat ~1-7, lon ~100-119
        if f != 0:
            return round(f, 6)
        return None
    except ValueError:
        return None


def find_column(headers, candidates):
    for i, h in enumerate(headers):
        if not h:
            continue
        h_lower = h.strip().lower()
        for c in candidates:
            if c in h_lower:
                return i
    return None


def map_table_to_mills(table, source_name):
    if not table or len(table) < 2:
        return []

    headers = table[0]
    if not headers:
        return []
    headers = [str(h).strip() if h else "" for h in headers]

    # Skip if headers look like data (no recognizable column names)
    header_text = " ".join(headers).lower()
    has_mill_header = any(x in header_text for x in ["mill", "kilang", "factory", "plant", "name"])
    has_company_header = any(x in header_text for x in ["company", "group", "parent", "supplier", "syarikat"])
    if not has_mill_header and not has_company_header:
        return []

    col_mill = find_column(headers, ["mill name", "mill", "nama kilang", "factory name", "name of mill", "plant name"])
    col_company = find_column(headers, ["parent company", "company name", "company", "group name", "group", "parent", "supplier name", "supplier", "nama syarikat"])
    col_country = find_column(headers, ["country"])
    col_state = find_column(headers, ["state", "province", "state/province", "state / province", "negeri", "region"])
    col_lat = find_column(headers, ["latitude", "lat"])
    col_lon = find_column(headers, ["longitude", "long", "lng", "lon"])
    col_uml = find_column(headers, ["uml", "uml id", "uml_id"])
    col_rspo = find_column(headers, ["rspo", "certification", "rspo status", "cert status"])

    if col_mill is None and col_company is None:
        return []

    max_col = max(x for x in [col_mill, col_company, col_country, col_state, col_lat, col_lon, col_uml, col_rspo] if x is not None)

    mills = []
    for row in table[1:]:
        if not row:
            continue
        while len(row) <= max_col:
            row.append(None)

        def get(idx):
            if idx is not None and idx < len(row) and row[idx]:
                v = str(row[idx]).strip()
                if v and v not in ("-",):
                    return v
            return None

        mill_name = get(col_mill)
        if not mill_name:
            continue

        # Skip obvious header repetitions
        if mill_name.lower() in ("mill name", "mill", "nama kilang", "name"):
            continue

        record = {
            "mill_name": mill_name,
            "parent_company": get(col_company),
            "country": get(col_country),
            "state": get(col_state),
            "latitude": parse_gps(get(col_lat)),
            "longitude": parse_gps(get(col_lon)),
            "uml_id": get(col_uml),
            "rspo_status": get(col_rspo),
            "source": source_name,
        }

        if is_malaysian(record):
            record["state"] = normalize_state(record.get("state"))
            record["country"] = "Malaysia"
            mills.append(record)

    return mills


def process_pdf(filename):
    pdf_path = os.path.join(PDF_DIR, filename)
    source = filename.replace(".pdf", "")
    print(f"Processing: {filename}", flush=True)

    # Set timeout
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(PDF_TIMEOUT)

    all_mills = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            num_pages = len(pdf.pages)
            print(f"  Pages: {num_pages}", flush=True)

            # Carry over headers from page to page (tables often span pages)
            last_headers = None

            for page_num, page in enumerate(pdf.pages):
                try:
                    tables = page.extract_tables()
                    if not tables:
                        continue
                    for table in tables:
                        if not table or len(table) < 1:
                            continue

                        # If this table has only data rows (no header), prepend last_headers
                        first_row = table[0]
                        if first_row:
                            first_row_text = " ".join(str(c).lower() for c in first_row if c)
                            is_header = any(x in first_row_text for x in ["mill", "company", "country", "state", "latitude", "longitude", "supplier", "parent"])
                            if is_header:
                                last_headers = first_row
                            elif last_headers and not is_header:
                                # Prepend the last known headers
                                table = [last_headers] + table

                        mills = map_table_to_mills(table, source)
                        all_mills.extend(mills)
                except Exception as e:
                    print(f"  Warning: page {page_num+1} error: {e}", flush=True)
                    continue

    except TimeoutError:
        print(f"  TIMEOUT after {PDF_TIMEOUT}s (got {len(all_mills)} records so far)", flush=True)
    except Exception as e:
        print(f"  ERROR: {e}", flush=True)
    finally:
        signal.alarm(0)

    print(f"  Extracted {len(all_mills)} Malaysian mill records", flush=True)
    return all_mills


def deduplicate_mills(mills):
    seen = {}
    for m in mills:
        name = (m.get("mill_name") or "").strip().lower()
        # Normalize: remove punctuation, extra spaces
        name_key = re.sub(r'[^a-z0-9\s]', '', name)
        name_key = re.sub(r'\s+', ' ', name_key).strip()
        state = (m.get("state") or "unknown").strip().lower()
        key = (name_key, state)

        if key in seen:
            existing = seen[key]
            for field in ["latitude", "longitude", "uml_id", "rspo_status", "parent_company"]:
                if not existing.get(field) and m.get(field):
                    existing[field] = m[field]
            existing_sources = existing.get("sources", [])
            if m.get("source") and m["source"] not in existing_sources:
                existing_sources.append(m["source"])
            existing["sources"] = existing_sources
        else:
            m["sources"] = [m.get("source", "")]
            seen[key] = m

    result = list(seen.values())
    for r in result:
        r.pop("source", None)
    return result


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    # Process in priority order (most likely to have good mill data first)
    priority_order = [
        "cargill-mill-list-h1-2025.pdf",
        "vvf-mill-list-2024.pdf",
        "danone-mill-list-h1-2023.pdf",
        "pzcussons-mill-list-2022.pdf",
        "reckitt-mill-list-2020.pdf",
        "basf-mill-list-2020.pdf",
        "cofco-mill-list-2019.pdf",
        "ioi-full-mill-list.pdf",
        "fgv-iffco-supplier-mills-2023.pdf",
        "bld-kirana-mill-list.pdf",
        "kelloggs-mill-list.pdf",
        "colgate-mill-list-h1-2018.pdf",
        "wilmar-pasir-gudang.pdf",
        # Government/stats PDFs (may not have individual mill rows)
        "mpob-overview-2024.pdf",
        "mpob-overview-2023.pdf",
        "kpk-sawit-stats-2023.pdf",
        "usda-malaysia-oilseeds-2025.pdf",
        "isp-palm-oil-performance-2023.pdf",
        "mpob-lesen-criteria.pdf",
    ]

    available = set(os.listdir(PDF_DIR))
    pdfs = [p for p in priority_order if p in available]
    # Add any that weren't in priority list
    for f in sorted(available):
        if f.endswith(".pdf") and f not in pdfs:
            pdfs.append(f)

    print(f"Found {len(pdfs)} PDF files to process\n", flush=True)

    all_mills = []
    per_source = {}
    failed = []

    for pdf in pdfs:
        try:
            mills = process_pdf(pdf)
            if mills:
                per_source[pdf] = len(mills)
                source_name = pdf.replace(".pdf", "")
                with open(os.path.join(OUT_DIR, f"{source_name}.json"), "w") as f:
                    json.dump(mills, f, indent=2)
                all_mills.extend(mills)
            else:
                failed.append(pdf)
        except Exception as e:
            print(f"  FAILED {pdf}: {e}", flush=True)
            failed.append(pdf)
        print("", flush=True)

    print(f"\n{'='*60}")
    print(f"Total raw Malaysian mill records: {len(all_mills)}")

    unique_mills = deduplicate_mills(all_mills)
    print(f"After deduplication: {len(unique_mills)} unique mills")

    master_path = os.path.join(OUT_DIR, "all_mills_extracted.json")
    with open(master_path, "w") as f:
        json.dump(unique_mills, f, indent=2)
    print(f"Saved master file: {master_path}")

    by_state = {}
    for m in unique_mills:
        st = m.get("state") or "Unknown"
        by_state.setdefault(st, []).append(m)

    print(f"\n{'='*60}")
    print("Mills by state:")
    for state in sorted(by_state.keys()):
        count = len(by_state[state])
        gps_count = sum(1 for m in by_state[state] if m.get("latitude") and m.get("longitude"))
        print(f"  {state}: {count} mills ({gps_count} with GPS)")

    print(f"\n{'='*60}")
    print("Records per source:")
    for src, count in sorted(per_source.items(), key=lambda x: -x[1]):
        print(f"  {src}: {count}")

    if failed:
        print(f"\nFailed/empty PDFs: {', '.join(failed)}")

    gps_total = sum(1 for m in unique_mills if m.get("latitude") and m.get("longitude"))
    summary = {
        "total_raw": len(all_mills),
        "total_unique": len(unique_mills),
        "gps_coverage": gps_total,
        "gps_pct": round(100 * gps_total / len(unique_mills), 1) if unique_mills else 0,
        "by_state": {s: len(m) for s, m in sorted(by_state.items())},
        "per_source": per_source,
        "failed_pdfs": failed,
    }
    with open(os.path.join(OUT_DIR, "extraction_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    print(f"\nGPS coverage: {gps_total}/{len(unique_mills)} ({summary['gps_pct']}%)")
    print("Done!")


if __name__ == "__main__":
    main()
