# Malaysia Palm Oil Mills — Master Index

> **Date:** 2026-02-08
> **Total MPOB-registered mills (2024):** ~450
> **Mills documented in this research:** 280+ (with varying completeness)
> **Data pipeline:** Markdown research → JSON seed data → SQLite → Go API → Frontend

---

## Mills by State

| # | State | MPOB Est. | Documented | File | Status |
|---|-------|-----------|-----------|------|--------|
| 1 | **Sabah** | 128 | ~95 | [sabah.md](mills_by_state/sabah.md) | Complete |
| 2 | **Sarawak** | 84 | ~58+ | [sarawak.md](mills_by_state/sarawak.md) | Complete |
| 3 | **Johor** | ~50 | 42 | [johor.md](mills_by_state/johor.md) | Complete |
| 4 | **Pahang** | ~50 | 50+ | [pahang.md](mills_by_state/pahang.md) | Complete |
| 5 | **Perak** | 43 | 35 | [perak.md](mills_by_state/perak.md) | Complete |
| 6 | **Terengganu** | ~15 | 14 | [terengganu.md](mills_by_state/terengganu.md) | Complete |
| 7 | **Negeri Sembilan** | ~15 | 14 | [negeri_sembilan.md](mills_by_state/negeri_sembilan.md) | Complete |
| 8 | **Selangor** | ~15 | 12 | [selangor.md](mills_by_state/selangor.md) | Complete |
| 9 | **Kelantan** | ~10 | 10* | [kelantan.md](mills_by_state/kelantan.md) | Partial* |
| 10 | **Kedah** | ~8 | 6 | [kedah.md](mills_by_state/kedah.md) | Complete |
| 11 | **Penang & Perlis** | ~3 | 7* | [penang_perlis.md](mills_by_state/penang_perlis.md) | Complete |
| 12 | **Melaka** | ~5 | 4 | [melaka.md](mills_by_state/melaka.md) | Complete |
| | **TOTAL** | **~450** | **~340+** | | |

*Penang/Perlis count includes refineries and kernel plants, not just FFB mills.

---

## Mills by Parent Company (Top 15)

| # | Parent Company | Est. Mills (MY) | Key States |
|---|---------------|----------------|-----------|
| 1 | FGV Holdings (FELDA) | ~66 | Pahang, Johor, N. Sembilan, Perak, Kelantan, Terengganu, Sabah, Sarawak |
| 2 | SD Guthrie (Sime Darby) | ~33 | All major states; SOUs 1-33 |
| 3 | KLK (Kuala Lumpur Kepong) | ~34* | Johor, Kedah, Kelantan, N.S., Pahang, Perak, Sabah, Selangor |
| 4 | IOI Corporation | ~10 | Sabah, Selangor, Johor |
| 5 | Wilmar International | ~10 | Sabah, Sarawak, Johor |
| 6 | Boustead Plantations | 10 | Pen. MY (3), Sabah (5), Sarawak (2) |
| 7 | Sawit Kinabalu | 8 | Sabah (state govt company) |
| 8 | BELL Group | 9 | Johor (4), Melaka (2), Pahang (1), N.S. (1), Sabah (2) |
| 9 | Genting Plantations | 7 | Sabah (6), Johor (1) |
| 10 | TH Plantations | 6 | Johor, Pahang, N.S., Sabah, Sarawak |
| 11 | FELCRA | 9 | Perak, Pahang, Sarawak, Terengganu, Kelantan |
| 12 | United Plantations | 4 | Perak (3), Selangor (1) |
| 13 | Hap Seng Plantations | 4 | Sabah |
| 14 | IJM Plantations | 4+ | Sabah |
| 15 | Sarawak Oil Palms (SOP) | 7 | Sarawak |

*KLK figure includes global mills; Malaysia-specific count may differ.

---

## Data Completeness Assessment

| Data Field | Coverage | Notes |
|-----------|----------|-------|
| **Mill Name** | ~95% | Nearly all mills identified by name |
| **Operating Company** | ~90% | Most have company identified |
| **Parent Company** | ~85% | Corporate ownership well documented |
| **State** | 100% | All organized by state |
| **District** | ~80% | Most have district/region |
| **Address** | ~60% | Many have partial addresses |
| **GPS Coordinates** | ~40% | Best coverage for RSPO-certified mills |
| **Phone/Contact** | ~25% | Difficult to obtain publicly |
| **Capacity (MT/hr)** | ~35% | Mostly from company reports |
| **RSPO Status** | ~50% | From RSPO database |
| **MSPO Status** | ~30% | Mandatory but not always listed |
| **Year Established** | ~15% | Rarely documented |

---

## Key Data Sources Used

1. **MPOB** — National statistics and mill counts
2. **GFW Universal Mill List (UML)** — 503 Malaysia mills with GPS (to be downloaded for Phase 2)
3. **RSPO Database** — Certified mills with coordinates and audit reports
4. **Corporate Supply Chain Lists** — Unilever, Cargill, Wilmar, PepsiCo, Colgate-Palmolive, PZ Cussons, Reckitt, Danone, General Mills, BASF, Kellogg's
5. **Company Websites** — SD Guthrie, FGV, IOI, KLK, Genting, Boustead, TH, BELL, etc.
6. **SPOTT.org** — Company sustainability assessments
7. **IndustryAbout.com** — Individual mill profiles
8. **etawau.com** — Sabah plantation/mill data
9. **Scribd Documents** — Historical mill directories (Perak, Sarawak, Felda)

---

## Next Steps

### Phase 2: Data Enrichment
- [ ] Download GFW Universal Mill List (503 mills, all with GPS)
- [ ] Cross-reference UML data with our research to fill GPS gaps
- [ ] Contact MPOB for official licensed mill list
- [ ] Verify addresses via Google Maps
- [ ] Fill in Kelantan data when research completes

### Phase 3: Data Conversion
- [ ] Create JSON schema for mills (following soil series pattern)
- [ ] Write Python parser: markdown → JSON seed data
- [ ] Create SQLite schema (mills, mill_companies, mill_certifications)
- [ ] Build Go models and UPSERT seeder

### Phase 4: API Development
- [ ] `GET /mills` — list all with filters (state, district, company, capacity)
- [ ] `GET /mills/{id}` — full mill details
- [ ] `GET /mills/nearby?lat=X&lon=Y&radius=Z` — nearest mills by GPS
- [ ] `GET /mills/companies` — list parent companies
- [ ] `GET /mills/states` — mills by state summary
- [ ] Add FFB pricing endpoints (future: miller-submitted prices)

### Phase 5: Frontend
- [ ] Mill Browser component (list + detail + map view)
- [ ] "Find Nearest Mill" feature using device GPS
- [ ] Price comparison table (when pricing data available)

---

## File Structure

```
malaysia-palm-oil-mills/
├── MASTER_INDEX.md              ← This file
├── RESEARCH_METHODOLOGY.md      ← Research approach and sources
├── NATIONAL_STATISTICS.md       ← MPOB national data
├── COMPANY_REFERENCE.md         ← Company mill counts and details
├── TEMPLATE_palm_oil_mill.md    ← Per-mill detail template
└── mills_by_state/
    ├── johor.md                 ← 42 mills
    ├── sabah.md                 ← ~95 mills documented (128 MPOB)
    ├── sarawak.md               ← ~58+ mills documented (84 MPOB)
    ├── pahang.md                ← 50+ mills
    ├── perak.md                 ← 35 mills documented (43 MPOB)
    ├── terengganu.md            ← 14 mills
    ├── negeri_sembilan.md       ← 14 mills
    ├── selangor.md              ← 12 mills
    ├── kelantan.md              ← 10 mills (partial, needs enrichment)
    ├── kedah.md                 ← 6 mills
    ├── penang_perlis.md         ← 7 mills/refineries
    └── melaka.md                ← 4 mills
```
