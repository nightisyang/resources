# Malaysia Weeds Research Project

## Objective

Compile comprehensive raw research documentation for weeds affecting oil palm and other major crops in Malaysia. Each weed gets its own markdown file with detailed information including herbicide recommendations per crop, application methods, adjuvant requirements, and regulatory status.

## Status

**Planning phase.** Research not yet started.

## Project Structure

```
/home/pihome/malaysia-weeds/
├── CLAUDE.md                    # This file - project overview
├── TASK_PROMPT.md               # Prompt template for each research session
├── TEMPLATE_weed.md             # Template for weed entries
├── MASTER_LIST.md               # Complete list of weeds to research
├── PROGRESS.md                  # Completion tracking
└── weeds/                       # Individual weed research files
    ├── asystasia_intrusa.md
    ├── imperata_cylindrica.md
    └── ...
```

## Data Standards

- **Raw research**: Include all information found, even if redundant across sources
- **References**: Always include source URLs, paper titles, authors, and year
- **If found**: Enter the actual value/information
- **If not found**: Enter "N/A"
- **File naming**: lowercase with underscores (e.g., `asystasia_intrusa.md`)
- **No summarization yet**: Capture everything; summarization is a separate later step

## Scope

Weeds relevant to Malaysian agriculture, with emphasis on:
1. **Oil palm** plantations (mature and immature)
2. **Rubber** plantations
3. **Cocoa** plantations
4. **Rice** paddies (where herbicides overlap)
5. **Vegetables / mixed crops** (where relevant)

Includes both noxious weeds and beneficial ground cover species.

## Key Herbicide Information to Capture

For every herbicide mentioned per weed:
- Active ingredient, formulation type, MOA group (HRAC)
- **Rate per crop** (different crops have different label rates)
- **Application method** (knapsack, boom, drone, wiping)
- **Weed growth stage** at application
- **Adjuvant requirements** (surfactant type, rate, when needed vs built-in)
- Registration status in Malaysia
- MSPO/RSPO/ISCC restrictions
- Resistance status (any confirmed resistant populations)

## Key Online Sources

| Source | URL Domain | Best For |
|--------|-----------|----------|
| MPOB | mpob.gov.my | Oil palm weed management guidelines |
| DOA Malaysia | doa.gov.my | Registered pesticides, advisories |
| Pesticide Board Malaysia | doa.gov.my/maklumat-racun-perosak | Registration data |
| MARDI | mardi.gov.my | Crop-specific weed research |
| Weed Science Society of Malaysia | - | Local weed science publications |
| UPM Repository | psasir.upm.edu.my | Academic papers |
| HRAC | hracglobal.com | Herbicide MOA classification |
| CABI Invasive Species | cabi.org/isc | Weed biology datasheets |
| Plantwise | plantwise.org | Weed management guides |
| FRIM | frim.gov.my | Invasive species in Malaysia |

## Processing Order

1. **Major oil palm weeds** (highest economic impact / most common)
2. **Beneficial ground covers** (important for IPM advice)
3. **Cross-crop weeds** (shared with rubber, cocoa, rice)
4. **Sedges and aquatic weeds** (waterway / drainage relevance)
5. **Woody weeds and climbers** (difficult-to-control species)
