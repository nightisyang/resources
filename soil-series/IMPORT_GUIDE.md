# Importing Soil Series to the Database

## Overview

The data pipeline is:

```
Markdown files (series/) → Python parser → SQLite DB → Go API
```

- **Parser**: `/home/pihome/palm-advisory-services/ask-site-analysis/soil/parse_soil_series.py`
- **Database**: `/home/pihome/palm-advisory-services/ask-site-analysis/soil/soil_series.db`
- **API handlers**: `/home/pihome/palm-advisory-services/ask-site-analysis/soil/soil_series.go`

## Prerequisites

- Python 3 with `sqlite3` (stdlib), `json`, `re`, `pathlib`
- No external packages required

## Adding a New Series (Full Rebuild)

1. Create the markdown file from `TEMPLATE_soil_series.md`:

```bash
cp TEMPLATE_soil_series.md series/new_name_soil_series.md
# Edit the file with soil data
```

2. Run the parser (rebuilds the entire database from all markdown files):

```bash
python3 /home/pihome/palm-advisory-services/ask-site-analysis/soil/parse_soil_series.py
```

3. Restart the Go service to pick up the new database.

4. Verify:

```bash
curl localhost:8090/soil-series/New%20Name
```

## Adding a Single Series (Manual SQL)

If you want to add one series without rebuilding:

```sql
-- Insert the series
INSERT INTO soil_series (name, soil_order, parent_material, parent_material_raw, states, region, description, depth_cm)
VALUES ('New Name', 'Ultisol', 'granite', 'Granite, acid igneous rocks', '["Johor","Pahang"]', 'Peninsular Malaysia', 'Description here.', '>150 cm');

-- Get the new series ID
SELECT id FROM soil_series WHERE name = 'New Name';

-- Insert horizons (use the ID from above)
INSERT INTO soil_horizons (soil_series_id, name, original_name, depth, munsell, color_name, texture, order_index)
VALUES
    (101, 'A', 'A', '0-15 cm', '10YR 4/3', 'brown', 'Sandy clay loam', 1),
    (101, 'B', 'Bt', '15-80 cm', '7.5YR 5/6', 'strong brown', 'Clay', 2),
    (101, 'C', 'C', '80-150 cm', '10YR 6/4', 'light yellowish brown', 'Sandy clay', 3);
```

### Parent Material Categories

The `parent_material` column uses one of these normalized categories:

| Category | Keywords matched |
|----------|-----------------|
| `granite` | granite, acid igneous |
| `shale` | shale, iron-rich shale, iron-poor shale |
| `sandstone` | sandstone, crocker formation |
| `mixed_sedimentary` | interbedded, sandy shale, sandstones and shales |
| `alluvium` | riverine alluvium, recent alluvium, fluvial |
| `marine_clay` | marine clay, marine alluvium, coastal, estuarine, acid sulfate, sulfidic |
| `organic_peat` | organic, peat, hemic, fibric, sapric, histosol |
| `ultrabasic` | ultrabasic, serpentinite, peridotite |
| `volcanic` | volcanic, andesite, basalt, igneous |
| `metamorphic` | schist, quartzite, metamorphic, metasedimentary |
| `coastal_sand` | beach, bris, beach ridge, sandy marine |
| `limestone` | limestone, calcareous |
| `other` | Anything not matching above |
| `unknown` | Empty or "N/A" |

### States Field

Stored as a JSON array of Malaysian state names:

```json
["Johor", "Pahang", "Terengganu"]
```

State names used: Johor, Kedah, Kelantan, Melaka, Negeri Sembilan, Pahang, Perak, Perlis, Penang, Selangor, Terengganu, Sabah, Sarawak.

Note: "Malacca" is normalized to "Melaka", "Pulau Pinang" to "Penang".

## How the Parser Works

### Field Extraction

Fields are extracted from markdown tables using regex:

```
| **Field Name** | value |
```

Pattern: `\|\s*\*\*{field_name}\*\*\s*\|\s*(.+?)\s*\|`

### Parent Material Normalization

The raw `Parent Material` text is matched against keywords in `PARENT_MATERIAL_MAP` (checked in order). First match wins. If no keyword matches, returns `"other"`. If the field is empty or "N/A", returns `"unknown"`.

### Horizon Simplification

Original horizon names (A, Ap, Bt1, Bt2, Bhs, Cg, etc.) are simplified:

| Starts with / Contains | Simplified to |
|------------------------|---------------|
| `o`, "organic" | O |
| `a`, "topsoil" | A |
| `e`, "albic" | E |
| `b`, "subsoil", "argillic", "oxic" | B |
| `c`, "parent material", "saprolite" | C |
| `r`, "bedrock" | R |

Only the first occurrence of each simplified horizon is kept (e.g., Bt1 and Bt2 both become B, but only the first is stored).

### Description Extraction

The parser extracts the first 2 prose sentences from the `## Notes` section. It skips bullet points, headers, table rows, and numbered lists. Descriptions are capped at ~350 characters.

## Database Schema

```sql
CREATE TABLE soil_series (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    soil_order TEXT,
    parent_material TEXT,          -- Normalized category
    parent_material_raw TEXT,      -- Original text from markdown
    states TEXT,                   -- JSON array of state names
    region TEXT,
    description TEXT,
    depth_cm TEXT
);

CREATE TABLE soil_horizons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    soil_series_id INTEGER NOT NULL,
    name TEXT NOT NULL,            -- Simplified: A, B, C, O, E, R
    original_name TEXT,            -- Original name from markdown
    depth TEXT,
    munsell TEXT,                  -- Raw Munsell notation (hex conversion in Go)
    color_name TEXT,
    texture TEXT,
    order_index INTEGER,
    FOREIGN KEY (soil_series_id) REFERENCES soil_series(id)
);

-- Indexes
CREATE INDEX idx_parent_material ON soil_series(parent_material);
CREATE INDEX idx_region ON soil_series(region);
CREATE INDEX idx_soil_order ON soil_series(soil_order);
```

## Troubleshooting

### Missing fields parse as "N/A"

If the markdown table row doesn't match the regex pattern `| **Field** | value |`, the field defaults to "N/A". Check that field names in your markdown match exactly (including bold markers).

### Horizon regex mismatches

Horizons are found by this pattern:

```
### Horizon X (Description)
```

If your horizon section header doesn't follow this format, it won't be parsed.

### Verifying the database

```bash
# Check a specific series
sqlite3 /home/pihome/palm-advisory-services/ask-site-analysis/soil/soil_series.db \
  "SELECT name, soil_order, parent_material, states FROM soil_series WHERE name = 'Rengam'"

# Check horizons for a series
sqlite3 /home/pihome/palm-advisory-services/ask-site-analysis/soil/soil_series.db \
  "SELECT h.name, h.depth, h.munsell, h.texture FROM soil_horizons h JOIN soil_series s ON h.soil_series_id = s.id WHERE s.name = 'Rengam' ORDER BY h.order_index"

# Count all records
sqlite3 /home/pihome/palm-advisory-services/ask-site-analysis/soil/soil_series.db \
  "SELECT COUNT(*) FROM soil_series; SELECT COUNT(*) FROM soil_horizons;"
```

### Full rebuild

The parser always does a full rebuild — it deletes the existing database and recreates it from all markdown files in `series/`. There is no incremental mode.
