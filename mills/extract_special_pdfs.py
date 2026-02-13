#!/usr/bin/env python3
"""Special extraction for PDFs with non-standard table formats."""

import json
import os
import re
import pdfplumber

PDF_DIR = os.path.expanduser("~/malaysia-palm-oil-mills/downloaded_pdfs")
OUT_DIR = os.path.expanduser("~/malaysia-palm-oil-mills/extracted")

MALAYSIAN_STATES = [
    "johor", "kedah", "kelantan", "melaka", "malacca",
    "negeri sembilan", "pahang", "penang", "pulau pinang",
    "perak", "perlis", "sabah", "sarawak", "selangor",
    "terengganu", "kuala lumpur", "putrajaya", "labuan",
]

STATE_NORMALIZE = {
    "malacca": "Melaka", "pulau pinang": "Penang", "p. pinang": "Penang",
    "p.pinang": "Penang", "n. sembilan": "Negeri Sembilan",
    "n.sembilan": "Negeri Sembilan", "negeri sembilan": "Negeri Sembilan",
    "johor": "Johor", "kedah": "Kedah", "kelantan": "Kelantan",
    "melaka": "Melaka", "pahang": "Pahang", "penang": "Penang",
    "perak": "Perak", "perlis": "Perlis", "sabah": "Sabah",
    "sarawak": "Sarawak", "selangor": "Selangor", "terengganu": "Terengganu",
    "trengganu": "Terengganu", "kuala lumpur": "Kuala Lumpur",
    "labuan": "Labuan", "putrajaya": "Putrajaya",
}


def normalize_state(s):
    if not s:
        return None
    s_clean = s.strip().lower()
    for key, val in STATE_NORMALIZE.items():
        if key in s_clean:
            return val
    return s.strip()


def parse_gps(val):
    if not val:
        return None
    val = str(val).strip()
    if not val or val in ("-", "N/A", "n/a", "NA", ""):
        return None
    val = re.sub(r'[°º]', '', val)
    try:
        return round(float(val), 6)
    except ValueError:
        return None


def is_malaysian_name(mill_name):
    """Heuristic: check if mill name contains Malaysian keywords."""
    name_lower = mill_name.lower()
    malaysian_keywords = [
        "sdn bhd", "berhad", "felda", "felcra", "risda",
        "sawit", "kilang", "palm oil mill", "p.o.m", "pom",
        "malaysia", "sime darby", "ioi ", "kwantas", "kluang",
        "guthrie", "plantation", "felda", "sabah", "sarawak",
    ]
    return any(kw in name_lower for kw in malaysian_keywords)


def extract_basf():
    """BASF has: #, Palm Oil Mill name, Parent company, GPS (Lat,Long), UML ID
    No country column — need to identify Malaysian mills by context."""
    pdf_path = os.path.join(PDF_DIR, "basf-mill-list-2020.pdf")
    print("=== BASF Mill List 2020 ===")
    mills = []

    with pdfplumber.open(pdf_path) as pdf:
        first_page = True
        for page in pdf.pages:
            tables = page.extract_tables()
            for table in tables:
                if not table:
                    continue
                for row in table:
                    if not row or len(row) < 5:
                        continue
                    # Skip header row
                    if row[1] and "palm oil mill" in str(row[1]).lower():
                        first_page = False
                        continue

                    num, mill_name, parent, gps, uml = row[0], row[1], row[2], row[3], row[4] if len(row) > 4 else None

                    if not mill_name or not str(mill_name).strip():
                        continue

                    mill_name = str(mill_name).strip()
                    parent = str(parent).strip() if parent else None
                    uml = str(uml).strip() if uml else None

                    # Parse GPS "lat,long"
                    lat, lon = None, None
                    if gps and "," in str(gps):
                        parts = str(gps).strip().split(",")
                        if len(parts) == 2:
                            lat = parse_gps(parts[0])
                            lon = parse_gps(parts[1])

                    # Filter for Malaysian mills: lat 1-7, lon 100-119
                    is_malaysia = False
                    if lat and lon:
                        if 0.5 <= lat <= 7.5 and 99 <= lon <= 120:
                            is_malaysia = True
                    # Also check by name
                    if not is_malaysia and is_malaysian_name(mill_name):
                        is_malaysia = True

                    if is_malaysia:
                        mills.append({
                            "mill_name": mill_name,
                            "parent_company": parent,
                            "country": "Malaysia",
                            "state": None,
                            "latitude": lat,
                            "longitude": lon,
                            "uml_id": uml,
                            "rspo_status": None,
                            "source": "basf-mill-list-2020",
                        })

    print(f"  Extracted {len(mills)} Malaysian mills")
    return mills


def extract_fgv_iffco():
    """FGV IFFCO: Row 0 is merged header 'MILL INFORMATION', Row 1 is actual headers:
    NO, PARENT COMPANY NAME, MILL NAME, UML ID, ADDRESS, LATITUDE, LONGITUDE"""
    pdf_path = os.path.join(PDF_DIR, "fgv-iffco-supplier-mills-2023.pdf")
    print("=== FGV IFFCO Supplier Mills 2023 ===")
    mills = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            for table in tables:
                if not table or len(table) < 3:
                    continue

                # Find the actual header row
                header_idx = None
                for i, row in enumerate(table):
                    if row and any("MILL NAME" in str(c).upper() for c in row if c):
                        header_idx = i
                        break

                if header_idx is None:
                    continue

                headers = [str(c).strip().upper() if c else "" for c in table[header_idx]]

                # Map columns
                col_map = {}
                for i, h in enumerate(headers):
                    h_clean = h.replace("\n", " ")
                    if "MILL NAME" in h_clean:
                        col_map["mill"] = i
                    elif "PARENT" in h_clean or "COMPANY" in h_clean:
                        col_map["company"] = i
                    elif "UML" in h_clean:
                        col_map["uml"] = i
                    elif "ADDRESS" in h_clean:
                        col_map["address"] = i
                    elif "LATITUDE" in h_clean:
                        col_map["lat"] = i
                    elif "LONGITUDE" in h_clean:
                        col_map["lon"] = i

                for row in table[header_idx + 1:]:
                    if not row:
                        continue

                    def get(key):
                        idx = col_map.get(key)
                        if idx is not None and idx < len(row) and row[idx]:
                            return str(row[idx]).strip()
                        return None

                    mill_name = get("mill")
                    if not mill_name:
                        continue
                    if mill_name.upper() in ("MILL NAME", "NO"):
                        continue

                    lat = parse_gps(get("lat"))
                    lon = parse_gps(get("lon"))
                    address = get("address") or ""

                    # All FGV IFFCO supplier mills are in Malaysia context
                    # But filter by GPS if available
                    state = None
                    addr_lower = address.lower()
                    for ms_name, ms_norm in STATE_NORMALIZE.items():
                        if ms_name in addr_lower:
                            state = ms_norm
                            break

                    mills.append({
                        "mill_name": mill_name,
                        "parent_company": get("company"),
                        "country": "Malaysia",
                        "state": state,
                        "latitude": lat,
                        "longitude": lon,
                        "uml_id": get("uml"),
                        "rspo_status": None,
                        "source": "fgv-iffco-supplier-mills-2023",
                    })

    print(f"  Extracted {len(mills)} mills")
    return mills


def extract_bld():
    """BLD: UML ID, Parent Company, Company, Mill, Address, Latitude, Longtitude (typo)"""
    pdf_path = os.path.join(PDF_DIR, "bld-kirana-mill-list.pdf")
    print("=== BLD Kirana Mill List ===")
    mills = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            for table in tables:
                if not table or len(table) < 2:
                    continue

                headers = [str(h).strip().lower() if h else "" for h in table[0]]

                col_map = {}
                for i, h in enumerate(headers):
                    if "mill" in h:
                        col_map["mill"] = i
                    elif "parent" in h:
                        col_map["parent"] = i
                    elif "company" in h and "parent" not in h:
                        col_map["company"] = i
                    elif "uml" in h:
                        col_map["uml"] = i
                    elif "address" in h:
                        col_map["address"] = i
                    elif "lat" in h:
                        col_map["lat"] = i
                    elif "long" in h:  # catches "longtitude" typo too
                        col_map["lon"] = i

                for row in table[1:]:
                    if not row:
                        continue

                    def get(key):
                        idx = col_map.get(key)
                        if idx is not None and idx < len(row) and row[idx]:
                            return str(row[idx]).strip()
                        return None

                    mill_name = get("mill")
                    if not mill_name:
                        continue

                    address = get("address") or ""
                    state = None
                    addr_lower = address.lower()
                    for ms_name, ms_norm in STATE_NORMALIZE.items():
                        if ms_name in addr_lower:
                            state = ms_norm
                            break

                    mills.append({
                        "mill_name": mill_name,
                        "parent_company": get("parent"),
                        "country": "Malaysia",
                        "state": state,
                        "latitude": parse_gps(get("lat")),
                        "longitude": parse_gps(get("lon")),
                        "uml_id": get("uml"),
                        "rspo_status": None,
                        "source": "bld-kirana-mill-list",
                    })

    print(f"  Extracted {len(mills)} mills")
    return mills


def extract_kelloggs():
    """Kellogg's: text-based extraction since table parsing fails.
    Data format: Number Parent Company Mill Name Country State/Province District Latitude Longitude
    Each page has data rows with these fields crammed into cells."""
    pdf_path = os.path.join(PDF_DIR, "kelloggs-mill-list.pdf")
    print("=== Kellogg's Mill List ===")
    mills = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue
            lines = text.split("\n")
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                # Skip header lines
                if "Number" in line and "Parent Company" in line:
                    continue
                if "Kellogg" in line:
                    continue

                # Try to detect lines with "Malaysia"
                if "Malaysia" not in line:
                    continue

                # Pattern: number company millname Malaysia state district lat lon
                # This is hard to parse reliably with text. Try regex.
                # Look for lat/lon pattern at end of line
                m = re.search(r'(\d+\.?\d*)\s+(\d+\.?\d*)\s*$', line)
                if m:
                    lat = parse_gps(m.group(1))
                    lon = parse_gps(m.group(2))
                else:
                    lat, lon = None, None

                # Extract what we can
                # Remove the number prefix
                line_clean = re.sub(r'^\d+\s+', '', line)

                # Try to find "Malaysia" and split around it
                idx = line_clean.find("Malaysia")
                if idx > 0:
                    before = line_clean[:idx].strip()
                    after = line_clean[idx + len("Malaysia"):].strip()

                    # before should be "Parent Company Mill Name"
                    # after should be "State/Province District lat lon"
                    # Hard to split without more context, store as-is
                    state = None
                    after_lower = after.lower()
                    for ms_name, ms_norm in STATE_NORMALIZE.items():
                        if ms_name in after_lower:
                            state = ms_norm
                            break

                    mills.append({
                        "mill_name": before,  # approximate
                        "parent_company": None,
                        "country": "Malaysia",
                        "state": state,
                        "latitude": lat,
                        "longitude": lon,
                        "uml_id": None,
                        "rspo_status": None,
                        "source": "kelloggs-mill-list",
                    })

    print(f"  Extracted {len(mills)} Malaysian mills")
    return mills


def extract_reckitt():
    """Reckitt: try text-based extraction since table parsing produces garbage."""
    pdf_path = os.path.join(PDF_DIR, "reckitt-mill-list-2020.pdf")
    print("=== Reckitt Mill List 2020 ===")
    mills = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue
            # Look for "Malaysia" in the text
            if "Malaysia" not in text and "malaysia" not in text.lower():
                continue
            lines = text.split("\n")
            for line in lines:
                if "malaysia" in line.lower():
                    # Try to parse
                    mills.append({
                        "mill_name": line.strip()[:100],
                        "parent_company": None,
                        "country": "Malaysia",
                        "state": None,
                        "latitude": None,
                        "longitude": None,
                        "uml_id": None,
                        "rspo_status": None,
                        "source": "reckitt-mill-list-2020",
                        "_raw": line.strip(),
                    })

    print(f"  Found {len(mills)} lines mentioning Malaysia")
    return mills


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    all_mills = []

    # Extract from each special PDF
    for name, func in [
        ("basf-mill-list-2020", extract_basf),
        ("fgv-iffco-supplier-mills-2023", extract_fgv_iffco),
        ("bld-kirana-mill-list", extract_bld),
        ("kelloggs-mill-list", extract_kelloggs),
    ]:
        try:
            mills = func()
            if mills:
                with open(os.path.join(OUT_DIR, f"{name}.json"), "w") as f:
                    json.dump(mills, f, indent=2)
                all_mills.extend(mills)
        except Exception as e:
            print(f"  FAILED {name}: {e}")
        print()

    print(f"\nTotal from special PDFs: {len(all_mills)} mills")

    # Save
    with open(os.path.join(OUT_DIR, "special_pdfs_extracted.json"), "w") as f:
        json.dump(all_mills, f, indent=2)


if __name__ == "__main__":
    main()
