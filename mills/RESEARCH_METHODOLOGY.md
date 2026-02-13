# Oil Palm Mill Research - Malaysia

## Objective

Compile a comprehensive directory of all oil palm fresh fruit bunch (FFB) processing mills in Malaysia. This data will enable:
1. **Farmers** to find the nearest mills for FFB delivery
2. **Millers** to publish buying prices for FFB
3. **Price comparison** across mills by region
4. **Supply chain transparency** for the palm oil industry

## Scope

- All 13 states + 3 federal territories of Malaysia
- Focus on FFB processing mills (not refineries or kernel crushing plants unless co-located)
- Both FELDA/FGV and private sector mills
- Active and recently decommissioned mills

## Target Data Per Mill

### Essential (Phase 1)
- Mill name
- Operating company
- Parent/holding company
- State and district
- Address (as complete as possible)
- GPS coordinates (latitude, longitude)

### Important (Phase 2)
- Phone/contact information
- MSPO/RSPO certification status
- Processing capacity (MT/hr or MT/day)
- Year established

### Nice-to-have (Phase 3)
- Technical specifications (boiler, sterilizer type)
- Products produced
- OER (Oil Extraction Rate)
- Biogas/methane capture facilities
- Supply catchment area

## Research Sources

### Primary Sources
1. **MPOB** (Malaysian Palm Oil Board) - Official regulator, maintains mill licenses
2. **MSPO** (Malaysian Sustainable Palm Oil) - Certification database
3. **RSPO** (Roundtable on Sustainable Palm Oil) - Certified mill list with GPS
4. **Company websites** - Annual reports, sustainability reports

### Secondary Sources
5. **Consumer goods company mill lists** (Unilever, Cargill, Wilmar, Nestle, PZ Cussons, PepsiCo, Colgate-Palmolive, Reckitt)
6. **SPOTT.org** - Sustainability assessments
7. **Industry directories** (PalmOilLink, etawau.com)
8. **State investment agencies** (InvestSabah, InvestSarawak, etc.)

### Tertiary Sources
9. **Google Maps** - For address verification and GPS coordinates
10. **News articles** - For new mills, closures, acquisitions
11. **Academic papers** - Supply chain studies

## States by Priority (by number of mills)

| Priority | State | Est. Mills | Notes |
|----------|-------|-----------|-------|
| 1 | Sabah | 120+ | Largest producer |
| 2 | Sarawak | 70+ | Growing rapidly |
| 3 | Johor | 50+ | Dense plantation area |
| 4 | Pahang | 45+ | Many FELDA schemes |
| 5 | Perak | 43+ | United Plantations hub |
| 6 | Selangor | 20+ | Sime Darby headquarters region |
| 7 | Negeri Sembilan | 15+ | |
| 8 | Kedah | 10+ | |
| 9 | Kelantan | 10+ | |
| 10 | Terengganu | 10+ | TDM Berhad hub |
| 11 | Melaka | 5+ | Small state |
| 12 | Penang | 2-3 | Limited oil palm |
| 13 | Perlis | 0-1 | Minimal oil palm |

**Estimated total: ~450+ mills nationwide** (MPOB data indicates ~451 mills as of 2023)

## Major Parent Companies

| Company | Est. Mills | Notes |
|---------|-----------|-------|
| FGV Holdings (FELDA) | 70+ | Largest, ex-FELDA |
| Sime Darby Plantation / SD Guthrie | 40+ | 2nd largest |
| IOI Corporation | 14 | Premium operator |
| Wilmar International | 10+ | Also major refiner |
| KLK (Kuala Lumpur Kepong) | 34 | Diversified |
| Boustead Plantations | 15+ | |
| TH Plantations | 10+ | |
| Genting Plantations | 10+ | |
| Kulim (Malaysia) | 5+ | Johor Corp subsidiary |
| United Plantations | 5+ | Perak-focused |
| Hap Seng Plantations | 4 | Sabah |
| Sawit Kinabalu | 8 | Sabah state company |
| Sarawak Oil Palms (SOP) | 5+ | Sarawak |
| IJM Plantations | 4+ | Sabah |
| FELCRA | 5+ | Govt agency |
| Others (independent) | 100+ | Various |

## Data Format

Each state gets a markdown file: `mills_by_state/{state}.md`

Each mill entry follows the format:
```
### {number}. {Mill Name}
- **Company**: {Operating Company}
- **Parent**: {Parent/Holding Company}
- **District**: {District}
- **Address**: {Full address}
- **GPS**: {lat}, {lon}
- **Phone**: {phone}
- **Capacity**: {X} MT/hr
- **Certification**: MSPO / RSPO / None
- **Status**: Active / Inactive
- **Data completeness**: {percentage or notes on what's missing}
- **Sources**: {urls}
```

## Pipeline (following soil research pattern)

```
Phase 1: Web Research → Markdown files per state (THIS PHASE)
Phase 2: Markdown → JSON seed data
Phase 3: JSON → SQLite database + Go models
Phase 4: Go API handlers (/mills, /mills/{id}, /mills/nearby)
Phase 5: Frontend browser component
```

## Key Data Sources for Phase 2 Enrichment

### GFW Universal Mill List (UML)
- **URL**: https://data.globalforestwatch.org/datasets/universal-mill-list
- **Coverage**: 503 mills in Malaysia, 2000+ globally
- **Data**: GPS coordinates (satellite-verified), mill names, parent companies, UML IDs
- **License**: CC-BY 4.0
- **Access**: ArcGIS feature service, also available via palmoil.io Airtable
- **Note**: JS-rendered portal, need to download via ArcGIS REST API or request access
- **Action**: Download this dataset to cross-reference and fill GPS gaps in our research

### RSPO PalmTrace
- Certified mill database with coordinates
- Accessed via RSPO website

### Wilmar Supply Chain Map
- Interactive map with mill locations
- https://www.wilmar-international.com/sustainability/supply-chain-transformation/traceability/supply-chain-map

## Current Status

Research started: 2026-02-08
