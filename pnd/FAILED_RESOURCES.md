# Failed Resources — Manual Access Needed

Resources that could not be accessed during automated research (403, TLS errors, PDF corruption, API blocks). Try accessing these manually and adding relevant data to the corresponding files.

## Format

Each entry: URL → target file → what information was expected.

---

## Previous Sessions (P1–P13, D1–D5)

| # | URL | Target File | Expected Info | Error Type |
|---|-----|-------------|---------------|------------|
| 1 | https://encyclopedia.pub/entry/38233 | Multiple pest files | Key Oil Palm Pests overview article | 403 Forbidden |
| 2 | https://palmoilis.mpob.gov.my/V2/wp-content/uploads/OPB/OPB74-p01-16.pdf | pests/rhinoceros_beetle.md | MPOB OPB 74 — rhinoceros beetle management | TLS certificate error |
| 3 | https://xeraya.com/wp-content/uploads/2024/07/OilPalmPestMgmt.pdf | Multiple pest files | Oil palm pest management guide | PDF corruption (binary/unreadable) |

## Session: P14–P18 (Vertebrate Pests)

| # | URL | Target File | Expected Info | Error Type |
|---|-----|-------------|---------------|------------|
| 4 | https://www.researchgate.net/publication/358366951_Survey_and_Study_of_Wild_Boar_Control_Management_on_Oil_Palm | pests/wild_boar.md | Full text: wild boar control methods, zinc plate SOP, Blue LED blinker trial data, damage statistics | 403 Forbidden |
| 5 | https://www.nature.com/articles/s41467-017-01920-7 | pests/wild_boar.md | Luskin et al. 2017 full text: population dynamics, Pasoh data, subsidy cascade quantification | 303 Redirect (paywall) |
| 6 | https://www.fao.org/4/ae944e/ae944e05.htm | pests/wild_boar.md | FAO: invasive species management in oil palm/rubber (vertebrate section) | No relevant vertebrate content found |
| 7 | https://www.intechopen.com/chapters/84893 | Multiple pest files | IntechOpen IPM chapter: wild boar and vertebrate pest details | Page loaded but content not extractable |
| 8 | https://jopr.mpob.gov.my/wp-content/uploads/2022/08/NORASMAH-BASAR-SUSTAINING-BEEHIVE-FENCE-TO-REDUCE-ELEPHANT-ENCROACHMENT-IN-OIL-PALM-PLANTATION.pdf | pests/elephant.md | MPOB JOPR: Beehive fence study — design, spacing, bee species, deterrence effectiveness, colony survival rates, cost | TLS certificate error |
| 9 | http://eprints.utar.edu.my/2011/1/The_porcupines,_the_common_bamboo_rat,_suqirrels_and_the_tree-shrew_as_secondary_pests_of_agriculture_in_Malaysia.pdf | pests/squirrels.md + pests/porcupine.md | UTAR: Porcupines, bamboo rat, squirrels, tree-shrew as secondary pests — species details, damage data, control methods | ECONNREFUSED |

## Session: D6–D13 (Leaf and Trunk Diseases)

| # | URL | Target File | Expected Info | Error Type |
|---|-----|-------------|---------------|------------|
| 10 | http://sawitsecure.mpob.gov.my/nursery-leaf-spot-disease/ | diseases/curvularia_leaf_spot.md, diseases/drechslera_leaf_blight.md | MPOB SawitSecure: nursery leaf spot disease — Curvularia, Drechslera symptoms, management recommendations | ECONNREFUSED |
| 11 | http://sawitsecure.mpob.gov.my/emerging-disease/nursery-diseases/ | diseases/drechslera_leaf_blight.md, diseases/anthracnose.md | MPOB SawitSecure: nursery diseases listing — Helminthosporium, anthracnose, management | ECONNREFUSED |
| 12 | http://sawitsecure.mpob.gov.my/algal-leaf-spot/ | diseases/algal_leaf_spot.md | MPOB SawitSecure: algal leaf spot — Cephaleuros virescens management in Malaysia | ECONNREFUSED (assumed — all SawitSecure pages down) |

## Session: D14–D18 (Nursery and Bunch Diseases)

| # | URL | Target File | Expected Info | Error Type |
|---|-----|-------------|---------------|------------|
| 13 | https://www.sciencedirect.com/topics/agricultural-and-biological-sciences/blast-disease | diseases/blast_disease.md | ScienceDirect overview: blast disease of oil palm — full detailed article | 403 Forbidden |
| 14 | http://sawitsecure.mpob.gov.my/bunch-rot/ | diseases/bunch_rot.md | MPOB SawitSecure: bunch rot — Marasmius palmivorus symptoms, management, MPOB guidelines | ECONNREFUSED |
| 15 | http://sawitsecure.mpob.gov.my/brown-germ/ | diseases/fruit_rot.md | MPOB SawitSecure: brown germ — Schizophyllum commune symptoms, management, MPOB guidelines | ECONNREFUSED |
| 16 | https://www.researchgate.net/publication/242259028 | diseases/fruit_rot.md | Dikin et al. 2003: Full text — biological control of S. commune with antagonistic bacteria | 403 Forbidden |

## Session: P19–P25 (Remaining Pests)

| # | URL | Target File | Expected Info | Error Type |
|---|-----|-------------|---------------|------------|
| 17 | https://jopr.mpob.gov.my/molecular-identification-of-a-mealybug-species-hemiptera-pseudococcidae-infesting-an-oil-palm-plantation-in-tawau-sabah/ | pests/mealybugs.md | MPOB JOPR: mealybug species identification in Sabah — DNA barcoding, species details | TLS certificate error |
| 18 | http://sawitsecure.mpob.gov.my/termite/ | pests/termites.md | MPOB SawitSecure: termite management — Coptotermes, control methods, MPOB guidelines | ECONNREFUSED |
