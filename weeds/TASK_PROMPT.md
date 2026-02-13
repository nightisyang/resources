# Task Prompt: Weed Research

Use this prompt for each research session. Replace `[NAME]` and `[SCIENTIFIC_NAME]` as needed.

---

## Prompt Template

```
Research and populate data for: [NAME] ([SCIENTIFIC_NAME])

OBJECTIVE:
Create a comprehensive raw research document for [NAME] as a weed in Malaysian agriculture,
covering oil palm, rubber, cocoa, rice, and other crops where relevant.

TOOLS TO USE:
1. WebSearch - find relevant sources
2. WebFetch - extract data from web pages

SEARCH STRATEGY (run all searches):
1. "[NAME]" OR "[SCIENTIFIC_NAME]" weed Malaysia
2. "[SCIENTIFIC_NAME]" oil palm weed management herbicide
3. "[SCIENTIFIC_NAME]" rubber plantation weed control
4. "[SCIENTIFIC_NAME]" weed biology ecology
5. "[SCIENTIFIC_NAME]" herbicide control rate recommendation
6. "[SCIENTIFIC_NAME]" herbicide resistance
7. "[NAME]" weed MPOB oil palm
8. "[SCIENTIFIC_NAME]" biological control biocontrol
9. "[SCIENTIFIC_NAME]" weed Malaysia MSPO RSPO
10. "[SCIENTIFIC_NAME]" integrated weed management plantation
11. "[SCIENTIFIC_NAME]" drone spraying herbicide
12. "[SCIENTIFIC_NAME]" adjuvant surfactant herbicide

SOURCES TO PRIORITIZE (fetch these):
- MPOB publications and TT series (mpob.gov.my)
- DOA Malaysia / Pesticide Board registration data
- MARDI publications (mardi.gov.my)
- Academic papers from UPM, USM, UKM (psasir.upm.edu.my)
- CABI Invasive Species Compendium (cabi.org/isc)
- Weed Science Society of America / Asia-Pacific Weed Science Society
- Plantwise Knowledge Bank
- HRAC (hracglobal.com) for MOA classification
- Applied Agricultural Resources (aarsb.com.my)

HERBICIDE DATA - CRITICAL:
For EVERY herbicide mentioned, capture:
- Active ingredient name and concentration
- Formulation type (SL, EC, WG, SC, etc.)
- MOA group (HRAC classification)
- Rate per hectare for EACH crop separately
- Application method (knapsack directed, blanket, boom, drone, wiper)
- Weed growth stage at application
- Adjuvant requirements (type, rate, when needed)
- Pre-harvest interval if applicable
- Tank mix partners commonly used
- Malaysian registration status
- MSPO/RSPO compliance status

FIELDS TO POPULATE:
Use template: /home/pihome/malaysia-weeds/TEMPLATE_weed.md

RULES:
- Capture ALL raw information found - do not summarize or condense
- Include full quotes from sources where relevant
- Enter actual values when found, "N/A" when not
- Add ALL source URLs in References table with access date
- Include conflicting information from different sources (note the conflict)
- Capture Malaysian-specific data (RM costs, local practices, local product names)
- Herbicide rates MUST be separated by crop - do not combine
- Note formulation type with rates (e.g., "3.0 L/ha of 41% IPA salt SL")
- Capture adjuvant information for each herbicide where mentioned
- Note any confirmed herbicide resistance cases

OUTPUT:
- File: /home/pihome/malaysia-weeds/weeds/[scientific_name_lowercase].md
- After completion: update /home/pihome/malaysia-weeds/PROGRESS.md
```

---

## Batch Processing

Process items in this order (matching MASTER_LIST.md priority):

### Batch 1: Major Oil Palm Weeds
W1-W8: Most economically important weeds in oil palm plantations

### Batch 2: Beneficial Ground Covers
W9-W12: Species managed as beneficial cover crops

### Batch 3: Grasses & Sedges
W13-W20: Important grass and sedge weeds

### Batch 4: Woody Weeds & Climbers
W21-W28: Difficult-to-control woody species and vines

### Batch 5: Cross-Crop & Other Weeds
W29-W35+: Weeds important in rubber, cocoa, rice that overlap with oil palm

---

## Session Protocol

Each nightshift session:
1. Run `nightshift show weed-research` to check progress
2. Pick the next batch/item from above
3. Research 3-5 items per session (depending on complexity)
4. Update `nightshift update weed-research --progress "..." --notes "..."`
5. If rate-limited mid-item, save partial work and note where to resume
