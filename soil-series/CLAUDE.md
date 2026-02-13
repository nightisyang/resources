# Malaysia Soil Series Documentation Project

## Objective

Compile comprehensive documentation for 100 soil series found in Malaysia, including detailed soil profile data, characteristics, and agricultural suitability information.

## Status

**Project complete.** All 100 soil series documented (completed 2026-01-27). See `PROGRESS.md` for the full completion table.

## Project Structure

```
/home/pihome/malaysia-soil-series/
├── CLAUDE.md                              # This file - project overview
├── IMPORT_GUIDE.md                        # How to add series to the SQLite database
├── TASK_PROMPT.md                         # Prompt template used during research
├── TEMPLATE_soil_series.md                # Template for each soil series doc
├── PROGRESS.md                            # Completion record (100/100)
├── malaysia_soil_series_comprehensive_list.md  # Initial research compilation
├── resources/                             # Offline reference documents
│   ├── README.md                          # Resource index and usage guide
│   ├── extracted/                         # Chunked text from large PDFs
│   └── web_archive/                       # Archived web resources (~112 files)
└── series/                                # Individual soil series documents
    ├── akob_soil_series.md
    ├── ambun_soil_series.md
    └── ... (101 files total)
```

## Data Standards

- **If found**: Enter the actual value
- **If not found**: Enter "N/A"
- **Sources**: Always include URLs in References section
- **File naming**: lowercase with underscores (e.g., `rengam_soil_series.md`)

## Adding New Series

To add a new soil series:

1. Copy `TEMPLATE_soil_series.md` to `series/[name]_soil_series.md`
2. Research and populate all fields
3. Import to the database — see `IMPORT_GUIDE.md`

## Resources

Offline reference documents are in the `resources/` folder. See `resources/README.md` for:

- Quick reference table (which resource to use for which soil type)
- Soil series cross-reference index
- Extracted text file indexes for large PDFs
- Web archive contents

## Researching a Soil Series

### Step 1: Check Offline Resources First

Read the relevant PDFs and archived files in `resources/`. Use `resources/README.md` to find which files cover the series you need.

```
# For any Peninsular Malaysia soil
Read resources/Soils_of_Malaysia_Soil_Properties_Teh.pdf

# For Sabah soils
Read resources/Land_Capability_Classification_Sabah_Vol1.pdf
# Or use extracted text chunks:
Read resources/extracted/Sabah_Vol1_INDEX.md  # find relevant chunk
Read resources/extracted/Sabah_Vol1_part05.txt  # read that chunk

# For Sarawak soils
Read resources/Andriesse_Red_Yellow_Podzolic_Sarawak_Thesis.pdf

# Check web archive for HTML profiles
Read resources/web_archive/aarsb/soil-profiles-rengam.html
```

### Step 2: Search Online (if offline data is insufficient)

Use WebSearch and WebFetch for additional data:

```
# Search for the soil series
WebSearch: "[Series Name] soil series Malaysia classification"
WebSearch: "[Series Name] series Paramananthan parent material"

# Fetch specific pages
WebFetch: https://geotanih.doa.gov.my/compendium/1/XX
WebFetch: https://aarsb.com.my/soil-profiles-[name]
```

Key online sources:

| Source | URL | Best For |
|--------|-----|----------|
| DOA Geotanih | https://geotanih.doa.gov.my | Official classification, suitability |
| AARSB Soil Profiles | https://aarsb.com.my/soil-profiles-[name] | Horizon descriptions, photos |
| MSSS Journals | https://www.msss.com.my/mjss/ | Research papers |
| FAO Malaysia | https://www.fao.org/4/y5797e/y5797e05.htm | FAO classification mapping |

### Step 3: Use agent-browser for Complex Sites

Some sites require JavaScript rendering or login. Use `agent-browser` for these:

```bash
# Basic page fetch with rendering
agent-browser fetch "https://geotanih.doa.gov.my/compendium/1/50"

# Extract text from a page
agent-browser extract "https://geotanih.doa.gov.my/compendium/1/50" --selector ".content"

# Take a screenshot for visual data (maps, profile photos)
agent-browser screenshot "https://example.com/soil-map" --output resources/web_archive/screenshot.png

# Navigate multi-page sites (e.g., Scribd, paginated results)
agent-browser navigate "https://www.scribd.com/document/XXXXX" --actions "scroll,wait,extract"
```

Use agent-browser when:
- WebFetch returns empty or incomplete content (JavaScript-rendered pages)
- The site requires clicking through pages or accepting terms
- You need to capture screenshots of maps or soil profile photos
- Login-protected pages (Geotanih profile detail pages, ResearchGate)
