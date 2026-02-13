# Task Prompt: Soil Series Research

Use this prompt for each soil series research task. Replace `[NAME]` with the actual soil series name.

---

## Prompt Template

```
Research and populate soil series data for: [NAME]

OBJECTIVE:
Create a comprehensive soil profile document for the [NAME] soil series found in Malaysia.

TOOLS TO USE:
1. WebSearch - find relevant sources
2. WebFetch - extract data from web pages
3. agent-browser via Bash - for sites that need browser automation:
   - agent-browser open <url>
   - agent-browser snapshot (get page content)
   - agent-browser screenshot (capture visual if needed)

SEARCH STRATEGY:
1. Search: "[NAME] soil series Malaysia"
2. Search: "[NAME] soil profile characteristics"
3. Search: "[NAME] soil Paramananthan"
4. Check DOA Geotanih: https://geotanih.doa.gov.my
5. Search: "[NAME] soil horizon Malaysia"

SOURCES TO PRIORITIZE:
- DOA Malaysia / Geotanih database (geotanih.doa.gov.my)
- MARDI publications
- Academic papers (UPM, USM, UKM)
- FAO/JIRCAS reports
- Applied Agricultural Resources (aarsb.com.my)
- Malaysian Society of Soil Science (msss.com.my)
- Paramananthan's soil publications

FIELDS TO POPULATE:

1. General Information:
   - Series Name, Soil Order, Classification
   - Parent Material, Region, Distribution
   - Landform, Slope, Elevation
   - Climate Zone, Annual Rainfall

2. Physical Characteristics:
   - Texture Class, Drainage Class
   - Permeability, Total Depth
   - Water Table Depth, Flooding Risk
   - Erosion Hazard

3. Chemical Properties:
   - pH Range, CEC (cmol/kg)
   - Base Saturation, Organic Matter
   - Special Conditions (acid sulfate, saline, etc.)

4. Soil Profile Horizons (A, B, C):
   - Depth (cm)
   - Color (Munsell notation if available)
   - Texture
   - Structure
   - Consistence
   - Roots
   - Mottling
   - Boundary

5. Agricultural Suitability:
   - Oil Palm, Rubber, Rice, Cocoa
   - Vegetables, Fruit Trees

6. Limitations:
   - Check applicable: Low fertility, Poor drainage, High erosion risk
   - Shallow depth, Acid sulfate, Sandy texture, Steep slope, Flooding

7. Management Recommendations:
   - Fertilizer, Liming, Drainage
   - Erosion Control, Water Management

RULES:
- If data found: enter the value
- If not found: enter "N/A"
- Add ALL source URLs in References section
- Be thorough - check multiple sources

OUTPUT:
- File: /home/pihome/malaysia-soil-series/series/[name_lowercase]_soil_series.md
- Use template: /home/pihome/malaysia-soil-series/TEMPLATE_soil_series.md
- After completion, update: /home/pihome/malaysia-soil-series/PROGRESS.md
```

---

## Example Usage

For soil series "Rengam":
- Replace `[NAME]` with `Rengam`
- Output file: `/home/pihome/malaysia-soil-series/series/rengam_soil_series.md`

---

## Retry Instructions

If a task fails or needs to be retried:
1. Check PROGRESS.md for last completed series
2. Use this prompt with the next incomplete series
3. Resume alphabetically from where it stopped
