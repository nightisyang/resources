#!/usr/bin/env python3
"""Assign Malaysian states to mills based on GPS coordinates using bounding boxes."""

import json
import os

OUT_DIR = os.path.expanduser("~/malaysia-palm-oil-mills/extracted")

# Approximate bounding boxes for Malaysian states (lat_min, lat_max, lon_min, lon_max)
# These are rough but good enough for state assignment
STATE_BOXES = {
    # Peninsular Malaysia
    "Perlis": (6.38, 6.73, 100.10, 100.45),
    "Kedah": (5.40, 6.73, 100.10, 101.20),
    "Penang": (5.10, 5.60, 100.15, 100.55),
    "Perak": (3.65, 5.85, 100.50, 101.80),
    "Kelantan": (4.50, 6.30, 101.50, 102.60),
    "Terengganu": (3.90, 5.85, 102.30, 103.55),
    "Pahang": (2.80, 4.80, 101.30, 103.55),
    "Selangor": (2.60, 3.85, 100.80, 102.00),
    "Kuala Lumpur": (3.05, 3.25, 101.60, 101.80),
    "Negeri Sembilan": (2.40, 3.10, 101.70, 102.60),
    "Melaka": (2.05, 2.50, 101.90, 102.50),
    "Johor": (1.20, 2.80, 102.40, 104.40),
    # Borneo
    "Sabah": (4.00, 7.40, 115.00, 119.30),
    "Sarawak": (0.85, 5.10, 109.50, 115.80),
    "Labuan": (5.20, 5.40, 115.15, 115.35),
}


def assign_state(lat, lon):
    """Assign state based on GPS coordinates using bounding boxes.
    Returns best matching state or None."""
    if not lat or not lon:
        return None

    candidates = []
    for state, (lat_min, lat_max, lon_min, lon_max) in STATE_BOXES.items():
        if lat_min <= lat <= lat_max and lon_min <= lon <= lon_max:
            candidates.append(state)

    if len(candidates) == 1:
        return candidates[0]
    elif len(candidates) > 1:
        # Overlapping boxes — pick the smallest area
        best = min(candidates, key=lambda s: (
            (STATE_BOXES[s][1] - STATE_BOXES[s][0]) *
            (STATE_BOXES[s][3] - STATE_BOXES[s][2])
        ))
        return best

    # No match — check if it's roughly in Malaysia
    if 0.5 <= lat <= 7.5 and 99 <= lon <= 120:
        # In Malaysia but not assigned — return closest state
        min_dist = float('inf')
        best_state = None
        for state, (lat_min, lat_max, lon_min, lon_max) in STATE_BOXES.items():
            center_lat = (lat_min + lat_max) / 2
            center_lon = (lon_min + lon_max) / 2
            dist = ((lat - center_lat) ** 2 + (lon - center_lon) ** 2) ** 0.5
            if dist < min_dist:
                min_dist = dist
                best_state = state
        if min_dist < 1.5:  # Within ~1.5 degrees
            return best_state

    return None


def main():
    master_path = os.path.join(OUT_DIR, "all_mills_extracted.json")
    with open(master_path) as f:
        mills = json.load(f)

    assigned = 0
    already_had = 0
    no_gps = 0
    cant_assign = 0

    for m in mills:
        state = m.get("state")
        lat = m.get("latitude")
        lon = m.get("longitude")

        if state and state != "Unknown":
            already_had += 1
            continue

        if not lat or not lon:
            no_gps += 1
            continue

        new_state = assign_state(lat, lon)
        if new_state:
            m["state"] = new_state
            assigned += 1
        else:
            cant_assign += 1

    print(f"Already had state: {already_had}")
    print(f"Assigned by GPS: {assigned}")
    print(f"No GPS: {no_gps}")
    print(f"Could not assign: {cant_assign}")

    # Re-sort
    mills.sort(key=lambda x: (x.get("state") or "ZZZ", x.get("mill_name") or ""))

    # Save
    with open(master_path, "w") as f:
        json.dump(mills, f, indent=2)

    # Stats
    by_state = {}
    for m in mills:
        st = m.get("state") or "Unknown"
        by_state.setdefault(st, []).append(m)

    print(f"\nFinal mills by state:")
    total = 0
    gps_total = 0
    for state in sorted(by_state.keys()):
        count = len(by_state[state])
        gps = sum(1 for m in by_state[state] if m.get("latitude"))
        total += count
        gps_total += gps
        print(f"  {state}: {count} mills ({gps} with GPS)")
    print(f"\nTotal: {total} mills ({gps_total} with GPS, {100*gps_total/total:.1f}%)")

    # Update summary
    summary = {
        "total_unique": len(mills),
        "gps_coverage": gps_total,
        "gps_pct": round(100 * gps_total / total, 1),
        "by_state": {s: len(m) for s, m in sorted(by_state.items())},
    }
    with open(os.path.join(OUT_DIR, "extraction_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
