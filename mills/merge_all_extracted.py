#!/usr/bin/env python3
"""Merge all extracted mill data into a single deduplicated master file.
Prioritizes country-verified sources (Cargill, Danone, etc.) over GPS-only sources (BASF)."""

import json
import os
import re

OUT_DIR = os.path.expanduser("~/malaysia-palm-oil-mills/extracted")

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

# Sources that have explicit Country=Malaysia filtering (high confidence)
VERIFIED_SOURCES = {
    "cargill-mill-list-h1-2025",
    "danone-mill-list-h1-2023",
    "colgate-mill-list-h1-2018",
    "cofco-mill-list-2019",
    "pzcussons-mill-list-2022",
    "ioi-full-mill-list",
    "vvf-mill-list-2024",
    "fgv-iffco-supplier-mills-2023",
    "bld-kirana-mill-list",
}

# Sources without country column (GPS-only filtering, may include Indonesia)
GPS_ONLY_SOURCES = {
    "basf-mill-list-2020",
    "kelloggs-mill-list",
}


def normalize_name(name):
    """Normalize mill name for dedup matching."""
    if not name:
        return ""
    n = name.strip().lower()
    n = re.sub(r'[^a-z0-9\s]', '', n)
    n = re.sub(r'\s+', ' ', n).strip()
    # Remove common suffixes
    for suffix in ["sdn bhd", "bhd", "palm oil mill", "pom", "mill"]:
        if n.endswith(suffix):
            n = n[:-len(suffix)].strip()
    return n


def normalize_state(s):
    if not s:
        return None
    s_clean = s.strip().lower()
    for key, val in STATE_NORMALIZE.items():
        if key in s_clean:
            return val
    return s.strip()


def main():
    # Load all per-source JSON files
    all_mills = []
    source_files = sorted([f for f in os.listdir(OUT_DIR) if f.endswith(".json")
                          and f not in ("all_mills_extracted.json", "extraction_summary.json", "special_pdfs_extracted.json")])

    for sf in source_files:
        with open(os.path.join(OUT_DIR, sf)) as f:
            mills = json.load(f)
        source = sf.replace(".json", "")
        for m in mills:
            m["_source"] = source
            m["_verified"] = source in VERIFIED_SOURCES
        all_mills.extend(mills)
        print(f"Loaded {len(mills)} from {sf}")

    print(f"\nTotal loaded: {len(all_mills)}")

    # Build dedup index: (normalized_name) -> best record
    # UML ID is the strongest dedup key
    by_uml = {}
    by_name = {}

    # First pass: verified sources
    verified = [m for m in all_mills if m.get("_verified")]
    unverified = [m for m in all_mills if not m.get("_verified")]

    print(f"Verified: {len(verified)}, Unverified: {len(unverified)}")

    # Index verified mills by name and UML
    seen = {}
    for m in verified:
        name_key = normalize_name(m.get("mill_name"))
        state = normalize_state(m.get("state")) or "unknown"
        key = (name_key, state.lower())

        uml = m.get("uml_id")
        if uml:
            uml = uml.strip()

        if key in seen:
            existing = seen[key]
            # Merge data
            for field in ["latitude", "longitude", "uml_id", "rspo_status", "parent_company", "state"]:
                if not existing.get(field) and m.get(field):
                    existing[field] = m[field]
            existing.setdefault("sources", [])
            src = m.get("_source") or m.get("source", "")
            if src not in existing["sources"]:
                existing["sources"].append(src)
        else:
            m["sources"] = [m.get("_source") or m.get("source", "")]
            seen[key] = m

        if uml and uml not in by_uml:
            by_uml[uml] = key

    # Second pass: unverified sources — only add if they match a known UML or name
    new_from_unverified = 0
    enriched_from_unverified = 0

    for m in unverified:
        uml = (m.get("uml_id") or "").strip()
        name_key = normalize_name(m.get("mill_name"))

        # Try UML match first
        matched_key = None
        if uml and uml in by_uml:
            matched_key = by_uml[uml]

        # Try name match
        if not matched_key:
            for state_guess in [normalize_state(m.get("state")), "unknown"]:
                guess_key = (name_key, (state_guess or "unknown").lower())
                if guess_key in seen:
                    matched_key = guess_key
                    break

        if matched_key:
            # Enrich existing record
            existing = seen[matched_key]
            for field in ["latitude", "longitude", "uml_id", "rspo_status", "parent_company"]:
                if not existing.get(field) and m.get(field):
                    existing[field] = m[field]
                    enriched_from_unverified += 1
            src = m.get("_source") or m.get("source", "")
            if src not in existing.get("sources", []):
                existing.setdefault("sources", []).append(src)
        else:
            # New mill from unverified source — only include if from BASF/Kellogg's
            # AND has a UML ID (stronger signal it's real)
            source = m.get("_source", "")
            if source in GPS_ONLY_SOURCES and uml:
                state = normalize_state(m.get("state")) or "unknown"
                key = (name_key, state.lower())
                if key not in seen:
                    m["sources"] = [source]
                    m["_gps_only"] = True
                    seen[key] = m
                    new_from_unverified += 1
                    if uml:
                        by_uml[uml] = key

    print(f"Enriched {enriched_from_unverified} fields from unverified sources")
    print(f"Added {new_from_unverified} new mills from unverified sources (with UML IDs)")

    # Clean up internal fields
    result = []
    for m in seen.values():
        record = {
            "mill_name": m.get("mill_name"),
            "parent_company": m.get("parent_company"),
            "country": "Malaysia",
            "state": normalize_state(m.get("state")),
            "latitude": m.get("latitude"),
            "longitude": m.get("longitude"),
            "uml_id": m.get("uml_id"),
            "rspo_status": m.get("rspo_status"),
            "sources": m.get("sources", []),
        }
        result.append(record)

    # Sort by state then name
    result.sort(key=lambda x: (x.get("state") or "ZZZ", x.get("mill_name") or ""))

    print(f"\nFinal unique mills: {len(result)}")

    # Stats
    gps_count = sum(1 for m in result if m.get("latitude") and m.get("longitude"))
    uml_count = sum(1 for m in result if m.get("uml_id"))
    state_count = sum(1 for m in result if m.get("state") and m["state"] != "Unknown")

    print(f"GPS coverage: {gps_count}/{len(result)} ({100*gps_count/len(result):.1f}%)")
    print(f"UML coverage: {uml_count}/{len(result)} ({100*uml_count/len(result):.1f}%)")
    print(f"State assigned: {state_count}/{len(result)} ({100*state_count/len(result):.1f}%)")

    # By state
    by_state = {}
    for m in result:
        st = m.get("state") or "Unknown"
        by_state.setdefault(st, []).append(m)

    print("\nMills by state:")
    for state in sorted(by_state.keys()):
        count = len(by_state[state])
        gps = sum(1 for m in by_state[state] if m.get("latitude") and m.get("longitude"))
        print(f"  {state}: {count} mills ({gps} with GPS)")

    # Save
    master_path = os.path.join(OUT_DIR, "all_mills_extracted.json")
    with open(master_path, "w") as f:
        json.dump(result, f, indent=2)
    print(f"\nSaved: {master_path}")

    # Save summary
    summary = {
        "total_unique": len(result),
        "gps_coverage": gps_count,
        "gps_pct": round(100 * gps_count / len(result), 1) if result else 0,
        "uml_coverage": uml_count,
        "state_assigned": state_count,
        "by_state": {s: len(m) for s, m in sorted(by_state.items())},
    }
    with open(os.path.join(OUT_DIR, "extraction_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    return result


if __name__ == "__main__":
    main()
