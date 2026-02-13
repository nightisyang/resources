# Task Prompt: Pest & Disease Research

Use this prompt for each research session. Replace `[NAME]` and `[TYPE]` as needed.

---

## Prompt Template

```
Research and populate data for: [NAME] ([TYPE]: pest or disease)

OBJECTIVE:
Create a comprehensive raw research document for [NAME] affecting oil palm in Malaysia.

TOOLS TO USE:
1. WebSearch - find relevant sources
2. WebFetch - extract data from web pages

SEARCH STRATEGY (run all searches):
1. "[NAME]" oil palm Malaysia
2. "[NAME]" Elaeis guineensis management control
3. "[NAME]" oil palm symptoms identification
4. "[NAME]" oil palm economic impact yield loss
5. "[NAME]" oil palm MPOB recommendations
6. "[NAME]" oil palm biological control IPM
7. "[SCIENTIFIC NAME]" oil palm (if scientific name known)
8. "[NAME]" oil palm census survey assessment severity
9. "[NAME]" oil palm drone detection remote sensing
10. "[NAME]" oil palm drone spraying mechanization
11. "[NAME]" oil palm registered pesticide Malaysia MSPO RSPO

SOURCES TO PRIORITIZE (fetch these):
- MPOB publications and TT series (mpob.gov.my)
- CABI Crop Protection Compendium (cabi.org/cpc)
- Academic papers from UPM, USM, UKM (psasir.upm.edu.my)
- DOA Malaysia advisories
- Plantwise Knowledge Bank
- CIRAD publications
- IOPRI (Indonesian Oil Palm Research Institute)
- Applied Agricultural Resources (aarsb.com.my)
- For Ganoderma: ganodermainoilpalm.com

FIELDS TO POPULATE:
Use the appropriate template:
- Pests: /home/pihome/oil-palm-pnd/TEMPLATE_pest.md
- Diseases: /home/pihome/oil-palm-pnd/TEMPLATE_disease.md

RULES:
- Capture ALL raw information found - do not summarize or condense
- Include full quotes from sources where relevant
- Enter actual values when found, "N/A" when not
- Add ALL source URLs in References table with access date
- Include conflicting information from different sources (note the conflict)
- Capture Malaysian-specific data (RM costs, local practices, MPOB guidelines)
- Note the palm age ranges affected
- Include any information about soil type relationships (links to our soil series data)
- For pests: capture natural enemy information thoroughly (important for IPM advice)
- For diseases: capture diagnostic methods thoroughly (important for farmer identification)
- CENSUS IS CRITICAL: capture detailed census/survey protocols including:
  - Step-by-step field procedure (walking pattern, palms sampled, what to count/inspect)
  - Severity scoring systems with exact criteria
  - Action thresholds and how they're calculated
  - Frequency and timing of census rounds
  - Any standardized forms or indices (MPOB damage index, etc.)
- TECHNOLOGY & MECHANIZATION: actively search for modern approaches:
  - Drone-based detection (multispectral, RGB, thermal, hyperspectral)
  - Drone spraying / treatment application
  - AI/ML models for automated detection from imagery
  - Mobile apps for digital census data collection
  - GIS/spatial analysis for outbreak mapping
  - Satellite remote sensing (Sentinel-2, Planet)
  - Automated or semi-automated ground equipment
  - Any precision agriculture approaches adopted in Malaysian plantations
- REGULATORY & COMPLIANCE: capture for every chemical/product mentioned:
  - Registration status in Malaysia (Pesticide Board)
  - Whether it's allowed under MSPO / RSPO / ISCC certification
  - Any banned or restricted chemicals relevant to this pest/disease
  - Notification/reporting requirements for outbreaks
  - Drone operation regulations (CAAM) if drone treatment is discussed
  - Biocontrol product registration status

OUTPUT:
- Pests: /home/pihome/oil-palm-pnd/pests/[name_lowercase].md
- Diseases: /home/pihome/oil-palm-pnd/diseases/[name_lowercase].md
- After completion: update /home/pihome/oil-palm-pnd/PROGRESS.md
```

---

## Batch Processing

Process items in this order (matching MASTER_LIST.md priority):

### Batch 1: Major Diseases
D1: Ganoderma BSR → D2: Upper Stem Rot → D3: Spear Rot → D4: Vascular Wilt → D5: Crown Disease

### Batch 2: Major Pests (Defoliators)
P1: Bagworm (Metisa) → P2: Bagworm (Pteroma) → P3: Bagworm (Mahasena) → P4-P6: Nettle Caterpillars

### Batch 3: Major Pests (Borers & Vertebrates)
P7: Rhinoceros Beetle → P8: Bunch Moth → P9: Red Palm Weevil → P11-P13: Rats

### Batch 4: Leaf & Trunk Diseases
D6-D13 (8 items)

### Batch 5: Nursery & Bunch Diseases
D14-D18 (5 items)

### Batch 6: Remaining Pests
P10, P14-P25 (13 items)

### Batch 7: Physiological Disorders
D19-D20 (2 items)

---

## Session Protocol

Each nightshift session:
1. Run `nightshift show pnd-research` to check progress
2. Pick the next batch/item from above
3. Research 3-5 items per session (depending on complexity)
4. Update `nightshift update pnd-research --progress "..." --notes "..."`
5. If rate-limited mid-item, save partial work and note where to resume

---

## Retry / Resume Instructions

If resuming mid-batch:
1. Check PROGRESS.md for last completed item
2. Check nightshift notes for any partial work
3. Continue from next incomplete item in the batch order
