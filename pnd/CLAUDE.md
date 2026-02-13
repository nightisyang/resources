# Oil Palm Pests & Diseases Research Project (Malaysia)

## Objective

Compile comprehensive raw research documentation for pests and diseases affecting oil palm in Malaysia. Each pest/disease gets its own markdown file with detailed information and references. This data will later be summarized and integrated into the Palm Advisory Services app for agronomic advice.

## Status

**Planning phase.** Research not yet started.

## Project Structure

```
/home/pihome/oil-palm-pnd/
├── CLAUDE.md                    # This file - project overview
├── TASK_PROMPT.md               # Prompt template for each research session
├── TEMPLATE_pest.md             # Template for pest entries
├── TEMPLATE_disease.md          # Template for disease entries
├── MASTER_LIST.md               # Complete list of pests & diseases to research
├── PROGRESS.md                  # Completion tracking
├── resources/                   # Offline reference documents (PDFs, archived pages)
├── pests/                       # Individual pest research files
│   ├── rhinoceros_beetle.md
│   ├── bagworm.md
│   └── ...
└── diseases/                    # Individual disease research files
    ├── ganoderma_bsr.md
    ├── spear_rot.md
    └── ...
```

## Data Standards

- **Raw research**: Include all information found, even if redundant across sources
- **References**: Always include source URLs, paper titles, authors, and year
- **If found**: Enter the actual value/information
- **If not found**: Enter "N/A" or note "No data found"
- **File naming**: lowercase with underscores (e.g., `rhinoceros_beetle.md`, `ganoderma_bsr.md`)
- **No summarization yet**: Capture everything; summarization is a separate later step

## Research Methodology

### Step 1: WebSearch for each pest/disease
Search queries (replace [NAME] with pest/disease name):
1. `"[NAME]" oil palm Malaysia`
2. `"[NAME]" Elaeis guineensis management control`
3. `"[NAME]" oil palm symptoms identification`
4. `"[NAME]" oil palm economic impact losses`
5. `"[NAME]" oil palm IPM integrated pest management`

### Step 2: WebFetch key sources
Prioritize these sources:
- MPOB (Malaysian Palm Oil Board) publications
- DOA Malaysia advisories
- CABI Crop Protection Compendium
- Plantwise Knowledge Bank
- Academic papers (UPM, USM, UKM)
- CIRAD / IOPRI publications
- Ganoderma Disease in Oil Palm (for Ganoderma specifically)

### Step 3: Populate template
Fill in all fields from the appropriate template (pest or disease).

## Key Online Sources

| Source | URL Domain | Best For |
|--------|-----------|----------|
| MPOB | mpob.gov.my | Official guidelines, TT series, research |
| DOA Malaysia | doa.gov.my | Regulatory info, advisories |
| CABI | cabi.org | Comprehensive pest/disease datasheets |
| Plantwise | plantwise.org | Pest management guides |
| UPM Repository | psasir.upm.edu.my | Academic papers |
| IOPRI | iopri.org | Indonesian research (relevant to MY) |
| Ganoderma in Oil Palm | ganodermainoilpalm.com | Ganoderma-specific |
| PalmXchange | - | Industry knowledge |

## Processing Order

Research in this order of priority:
1. **Major diseases** (highest economic impact) - Ganoderma BSR, Spear Rot, etc.
2. **Major pests** (highest economic impact) - Bagworm, Rhinoceros Beetle, Rats, etc.
3. **Minor diseases** - Upper Stem Rot, Crown Disease, etc.
4. **Minor pests** - Nettle Caterpillars, Bunch Moths, etc.
5. **Emerging/Other** - Any new or less-documented issues

## Agronomic Context

This research feeds into an advisory app. Key information needed per pest/disease:
- **Identification**: How does a farmer/estate manager recognize it?
- **Impact**: What yield/economic losses does it cause?
- **Conditions**: When/where does it occur? What triggers outbreaks?
- **Management**: What IPM, chemical, biological, and cultural controls exist?
- **Census & Monitoring**: Detailed field census protocols, severity scoring, survey methods
- **Thresholds**: At what point should action be taken?
- **Technology**: Drone detection, drone spraying, remote sensing, digital census tools, AI/ML models
- **Mechanization**: Modern equipment for treatment application (replacing or supplementing manual labor)
