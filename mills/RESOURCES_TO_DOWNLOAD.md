# Resources To Download — Palm Oil Mill Research

> These are PDFs, datasets, and JS-rendered portals that were identified during research
> but could NOT be accessed/parsed by web fetch. They contain potentially valuable mill data
> (names, GPS coordinates, company associations, capacities, RSPO status).
>
> **Action:** Download these manually or via `curl`/`wget` and extract data for Phase 2 enrichment.

---

## Priority 1: Comprehensive Mill Lists (GPS + Company + Mill Name)

### 1. GFW Universal Mill List (UML)
- **URL:** https://data.globalforestwatch.org/datasets/universal-mill-list
- **Alt:** https://hub.arcgis.com/documents/gfw::universal-mill-list
- **ArcGIS Item:** https://www.arcgis.com/home/item.html?id=ca22b7af8c694d94b970026347a62bbe
- **Feature Layer (explore):** https://data.globalforestwatch.org/datasets/universal-mill-list-feature-layer/explore
- **Why:** 503 mills in Malaysia, ALL with satellite-verified GPS coordinates, mill names, parent companies, UML IDs
- **License:** CC-BY 4.0
- **Format:** GeoJSON / CSV / Shapefile (via ArcGIS REST API download)
- **Issue:** JS-rendered portal, no direct file link visible
- **Action:** Try ArcGIS REST API query or request download from palmoil.io Airtable
- **Airtable (palmoil.io):** https://airtable.com/embed/shr7SdabO7VkepHNw
- **Request access form:** https://airtable.com/appN3g19bYNgOnx6m/pagEWuq660VZsCZhA/form

### 2. Cargill Global Mill List (H1 2025)
- **URL:** https://www.cargill.com/doc/1432132443976/cargill-palm-mill-list.pdf
- **Why:** Major trader's full supply chain mill list — Malaysia mills with GPS coordinates, parent company, RSPO status
- **Format:** PDF
- **Expected data:** Mill Name, Parent Company, Country, State/Province, Latitude, Longitude, UML ID, RSPO Status

### 3. Unilever Palm Oil Mill List (2022)
- **URL:** https://www.unilever.com/files/8924ecaf-b04a-4777-a0c5-5e62e718d998/unilever-palm-oil-mill-list-2022.pdf
- **Alt (2021):** https://www.unilever.com/files/8924ecaf-b04a-4777-a0c5-5e62e718d998/unilever-palm-oil-mills-list-2021.pdf
- **Why:** One of the most comprehensive corporate mill lists — hundreds of Malaysia mills with GPS
- **Format:** PDF
- **Expected data:** Parent Company, Mill Name, RSPO Status, Country, Province, Latitude, Longitude

### 4. VVF Ltd Palm Oil Mill List (2024)
- **URL:** https://vvfltd.com/PDF/sustainability/Palm-Oil-Mill-List-2024.pdf
- **Why:** 2024 data with UML IDs and RSPO status
- **Format:** PDF
- **Expected data:** Parent Company Name, Mill Name, UML ID, RSPO Status, Country

---

## Priority 2: Company-Specific Mill Lists

### 5. IOI Corporation Full Mill List
- **URL:** https://www.ioigroup.com/content/Business/PDF/IOI%20Full%20Mill%20List.pdf
- **Scribd mirror:** https://www.scribd.com/document/655259725/IOI-Full-Mill-List
- **Alt Scribd:** https://www.scribd.com/document/614032736/IOI-Full-Mill-List
- **Why:** IOI's complete mill list with supplier plants, GPS coordinates
- **Format:** PDF

### 6. Wilmar International Supply Chain Map / Mill List
- **URL:** https://www.wilmar-international.com/docs/default-source/default-document-library/pgeo-pasir-gudang_250507.pdf
- **Supply Chain Map:** https://www.wilmar-international.com/sustainability/supply-chain-transformation/traceability/supply-chain-map
- **Why:** Major trader + refiner, GPS for all supplier mills in Malaysia
- **Format:** PDF + interactive JS map

### 7. FGV IFFCO Supplier Mills List (2023)
- **URL:** https://fgviffco.com/wp-content/uploads/2024/07/latest-FGV-IFFCO-Supplier-Mills-List-for-Year-2023.pdf
- **Why:** FGV (largest operator, ~66 mills) supplier mill list with mill names and locations
- **Format:** PDF

### 8. FELDA Palm Oil Mill Directory (Scribd)
- **URL:** https://www.scribd.com/document/614032578/Felda-Palm-Oil-Mill-Directory
- **Why:** Complete FELDA/FGV mill directory — historically ~70 mills across Malaysia
- **Format:** Scribd document (may need Scribd account)

### 9. SD Guthrie / Sime Darby Plantation Mill Map
- **Website:** https://www.sdguthrie.com/
- **RSPO member page:** https://rspo.org/members/1-0008-04-000-00/
- **Why:** 33 Malaysian mills with SOU numbers. Company says GPS published on website but behind JS rendering
- **Format:** Interactive website

### 10. BLD Plantation (Kirana Refinery) Mill List
- **URL:** https://www.bldpb.com.my/downloads/mill_list.pdf
- **Why:** BLD's supplier mill list for Kirana Palm Oil Refinery — Malaysian mills with UML IDs
- **Format:** PDF

---

## Priority 3: Additional Corporate Supply Chain Lists

### 11. PZ Cussons Palm Oil Mill List (Jan 2022)
- **URL:** https://www.pzcussons.com/wp-content/uploads/2022/01/PZC-palm-Oil-Mill-List-January-2022.pdf
- **Why:** Mill Name, Company Name, GPS, Country, RSPO Status
- **Format:** PDF

### 12. PepsiCo Palm Oil Mill List (2021 & 2023)
- **2021:** https://www.pepsico.com/docs/default-source/sustainability-and-esg-topics/pepsico-palm-oil-mill-list-2021.pdf
- **2023:** https://www.pepsico.com/docs/default-source/sustainability-and-esg-topics/2023-global-palm-oil-mill-list.pdf
- **Why:** Large FMCG company, comprehensive mill coverage with GPS
- **Format:** PDF

### 13. Reckitt Palm Oil Mill List (2020)
- **URL:** https://www.reckitt.com/media/8883/rb-overall-master-mill-list-2020_external-final.pdf
- **Alt:** https://www.reckitt.com/media/4521/rb-_palm-oil.pdf
- **Why:** Detailed mill list with parent company and location data
- **Format:** PDF

### 14. Colgate-Palmolive Mill List (H1 2018)
- **URL:** https://www.colgatepalmolive.com/content/dam/cp-sites/corporate/corporate/en_us/corp/locale-assets/pdf/Colgate-Palmolive-List-of-Mills-2018H1.pdf
- **Why:** Direct supplier mills with company info and locations
- **Format:** PDF

### 15. Danone Palm Oil Mill & Supplier List (H1 2023)
- **URL:** https://www.danone.com/content/dam/corp/global/danonecom/about-us-impact/policies-and-commitments/en/2024/danone-overall-mill-list-h1-2023.pdf
- **Why:** Recent 2023 data with mill names and locations
- **Format:** PDF

### 16. COFCO International Palm Mill List (2019)
- **URL:** https://www.cofcointernational.com/media/4plnccrx/cofco-international-2019-palm-mill-list.pdf
- **Why:** Major Chinese trader's supply chain mills
- **Format:** PDF

### 17. BASF Global Palm Oil Mill List (2020)
- **URL:** https://www.basf.com/dam/jcr:3a9f3cd0-7e00-345b-82d9-281fedee096c/BASF%20Global%20Palm%20Oil%20Mill%20List%20for%202020.pdf
- **Why:** Chemical company with extensive palm oil sourcing
- **Format:** PDF

### 18. Kellogg's Supplier Mill List
- **URL:** http://filecache.mediaroom.com/mr5mr_kelloggscsr/178051/download/Kellogg%20Supplier%20Mill%20List.pdf
- **Why:** Additional corporate mill list with company/location data
- **Format:** PDF

### 19. Flora Food Group (Upfield) Palm Oil Mill List
- **URL:** https://www.florafoodgroup.com/-/media/project/upfield/corporate/upfield%20corporate/supplier%20centre/pdfs/palm-oil-mill-list.pdf
- **Why:** Verified by Proforest — likely high-quality GPS data
- **Format:** PDF (Excel converted)

---

## Priority 4: Official Malaysian Government / Regulatory Sources

### 20. MPOB Overview of Malaysian Oil Palm Industry (2024)
- **URL:** https://bepi.mpob.gov.my/images/overview/Overview2024.pdf
- **Alt (2023):** https://bepi.mpob.gov.my/images/overview/Overview2023.pdf
- **Alt (2022):** https://bepi.mpob.gov.my/images/overview/Overview2022.pdf
- **Why:** Official MPOB data — mills by state, capacity, processing volumes
- **Format:** PDF

### 21. MPOB E-Lesen (Licensing Portal)
- **URL:** https://e-lesen.mpob.gov.my/
- **Why:** Official mill licensing data — every licensed mill in Malaysia
- **Format:** Web portal (requires search/interaction)

### 22. MPOB SIMS (Sawit Intelligent Management System)
- **URL:** https://sims.mpob.gov.my/
- **Why:** Integrated industry data system
- **Format:** Web portal

### 23. MPOB Prestasi Sawit (Performance Dashboard)
- **URL:** https://prestasisawit.mpob.gov.my/en/bts
- **OER data:** https://prestasisawit.mpob.gov.my/en/oer
- **Why:** Mill performance data, OER by mill
- **Format:** Web dashboard (JS-rendered)

### 24. MPOB Lesen Criteria Document
- **URL:** https://e-lesen.mpob.gov.my/document/NASKHAH_BUKU_KRITERIA_LESEN_MPOB_MalayVersion_latest.pdf
- **Why:** Licensing criteria — includes mill categories and requirements
- **Format:** PDF

### 25. KPK (Ministry) Palm Oil Statistics 2023
- **URL:** https://www.kpk.gov.my/kpk/images/mpi_statistik/2023_statistik_on_commodity/Sawit_2023.pdf
- **Why:** Government statistics on palm oil by state, including mills
- **Format:** PDF

### 26. USDA Oilseeds Report — Malaysia (2025)
- **URL:** https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Oilseeds+and+Products+Annual_Kuala+Lumpur_Malaysia_MY2025-0004.pdf
- **Why:** USDA analysis of Malaysian palm oil sector, capacity data
- **Format:** PDF

---

## Priority 5: Certification Databases

### 27. MSPO Certification Database
- **URL:** https://mspo.mpob.gov.my/
- **Why:** ALL Malaysian mills must be MSPO certified since 2019 — complete registry
- **Format:** Web portal (searchable)

### 28. RSPO Member/Mill Database
- **URL:** https://rspo.org/members/
- **Why:** Certified mills with GPS, audit reports, and supply chain data
- **Example:** https://rspo.org/p-c-announcement/sd-guthrie-berhad-strategic-operating-unit-sou-28-binuang-palm-oil-mill/
- **Format:** Web portal (searchable)

### 29. Sime Darby / SD Guthrie RSPO Audit Reports (BSI Group)
- **Example:** https://www.bsigroup.com/globalassets/localfiles/en-my/mspo/psr-2018/sime-darby-plantation-berhad--sou-melalap-palm-oil-mill--melalap-estates--initial-assessment-7-march.pdf
- **Why:** Individual mill audit reports with exact addresses and GPS
- **Format:** PDF (one per SOU/mill)

---

## Priority 6: Industry Portals & Research

### 30. SPOTT.org — Company Palm Oil Assessments
- **URL:** https://www.spott.org/palm-oil/
- **Example:** https://www.spott.org/palm-oil/genting-plantations-bhd/
- **Why:** Sustainability assessments with mill and estate data
- **Format:** Web (JS-rendered)

### 31. Scribd — Perak/Malaysia Mill Lists
- **URL:** https://www.scribd.com/document/614032742/mill-list
- **Why:** Historical mill directory documents uploaded by users — 43 mills in Perak etc.
- **Format:** Scribd documents (may need account)

### 32. Sarawak Oil Palms — Mill Location Map
- **URL:** https://sop.com.my/sustainability2023/mill_location.php
- **Estate map:** https://sop.com.my/sustainability/sopb-estates-location-map/
- **Why:** SOP's mill locations in Sarawak with map
- **Format:** Web page with embedded map

### 33. Malaysian Palm Oil Industry Performance 2023 (ISP)
- **URL:** https://isp.org.my/v4/wp-content/uploads/2024/01/Malaysian-Palm-Oil-Industry.pdf
- **Why:** Comprehensive industry performance data with mill statistics
- **Format:** PDF

### 34. BEPI MPOB Summary Pages
- **2025:** https://bepi.mpob.gov.my/index.php/summary-2/333-2025/1222-summary-of-the-malaysian-palm-oil-industry-2025
- **2024:** https://bepi.mpob.gov.my/index.php/summary-2/320-2024/1187-summary-of-the-malaysian-palm-oil-industry-2024
- **Production:** https://bepi.mpob.gov.my/index.php/production
- **Why:** Official MPOB summary statistics (mills by state, capacity)
- **Format:** Web page (HTML tables)

---

## Download Strategy

### Quick Wins (curl-able PDFs)
```bash
mkdir -p ~/malaysia-palm-oil-mills/downloaded_pdfs

# Priority 1 — comprehensive lists
curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/cargill-mill-list-h1-2025.pdf \
  "https://www.cargill.com/doc/1432132443976/cargill-palm-mill-list.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/unilever-mill-list-2022.pdf \
  "https://www.unilever.com/files/8924ecaf-b04a-4777-a0c5-5e62e718d998/unilever-palm-oil-mill-list-2022.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/vvf-mill-list-2024.pdf \
  "https://vvfltd.com/PDF/sustainability/Palm-Oil-Mill-List-2024.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/ioi-full-mill-list.pdf \
  "https://www.ioigroup.com/content/Business/PDF/IOI%20Full%20Mill%20List.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/fgv-iffco-supplier-mills-2023.pdf \
  "https://fgviffco.com/wp-content/uploads/2024/07/latest-FGV-IFFCO-Supplier-Mills-List-for-Year-2023.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/bld-kirana-mill-list.pdf \
  "https://www.bldpb.com.my/downloads/mill_list.pdf"

# Priority 3 — additional corporate lists
curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/pzcussons-mill-list-2022.pdf \
  "https://www.pzcussons.com/wp-content/uploads/2022/01/PZC-palm-Oil-Mill-List-January-2022.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/pepsico-mill-list-2023.pdf \
  "https://www.pepsico.com/docs/default-source/sustainability-and-esg-topics/2023-global-palm-oil-mill-list.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/reckitt-mill-list-2020.pdf \
  "https://www.reckitt.com/media/8883/rb-overall-master-mill-list-2020_external-final.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/danone-mill-list-h1-2023.pdf \
  "https://www.danone.com/content/dam/corp/global/danonecom/about-us-impact/policies-and-commitments/en/2024/danone-overall-mill-list-h1-2023.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/basf-mill-list-2020.pdf \
  "https://www.basf.com/dam/jcr:3a9f3cd0-7e00-345b-82d9-281fedee096c/BASF%20Global%20Palm%20Oil%20Mill%20List%20for%202020.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/flora-upfield-mill-list.pdf \
  "https://www.florafoodgroup.com/-/media/project/upfield/corporate/upfield%20corporate/supplier%20centre/pdfs/palm-oil-mill-list.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/cofco-mill-list-2019.pdf \
  "https://www.cofcointernational.com/media/4plnccrx/cofco-international-2019-palm-mill-list.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/colgate-mill-list-h1-2018.pdf \
  "https://www.colgatepalmolive.com/content/dam/cp-sites/corporate/corporate/en_us/corp/locale-assets/pdf/Colgate-Palmolive-List-of-Mills-2018H1.pdf"

# Priority 4 — MPOB/government
curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/mpob-overview-2024.pdf \
  "https://bepi.mpob.gov.my/images/overview/Overview2024.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/mpob-overview-2023.pdf \
  "https://bepi.mpob.gov.my/images/overview/Overview2023.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/kpk-sawit-stats-2023.pdf \
  "https://www.kpk.gov.my/kpk/images/mpi_statistik/2023_statistik_on_commodity/Sawit_2023.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/usda-malaysia-oilseeds-2025.pdf \
  "https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Oilseeds+and+Products+Annual_Kuala+Lumpur_Malaysia_MY2025-0004.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/isp-palm-oil-performance-2023.pdf \
  "https://isp.org.my/v4/wp-content/uploads/2024/01/Malaysian-Palm-Oil-Industry.pdf"

curl -L -o ~/malaysia-palm-oil-mills/downloaded_pdfs/mpob-lesen-criteria.pdf \
  "https://e-lesen.mpob.gov.my/document/NASKHAH_BUKU_KRITERIA_LESEN_MPOB_MalayVersion_latest.pdf"
```

### Requires Special Access
- GFW UML dataset — request via palmoil.io Airtable form or ArcGIS REST API
- MPOB E-Lesen portal — interactive web search
- MSPO certification database — searchable web portal
- RSPO member database — searchable web portal
- Scribd documents — may need account
- SD Guthrie website mill map — JS-rendered
- Wilmar Supply Chain Map — JS-rendered interactive map
- MPOB Prestasi Sawit dashboard — JS-rendered

---

## PDF Extraction Notes

Once downloaded, these PDFs contain tabular data. Extract with:
- `pdftotext -layout file.pdf` (basic text extraction)
- `tabula` or `camelot` Python libraries (table extraction)
- `pdfplumber` (Python, good for structured tables)
- Or manually copy/paste from PDF viewer

Most corporate mill lists follow a standard format:
```
Parent Company | Mill Name | Country | State/Province | Latitude | Longitude | UML ID | RSPO Status
```

This means a single Python script could parse all of them into a unified JSON format.
