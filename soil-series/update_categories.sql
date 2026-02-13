-- Update parent_material categories to follow Paramananthan classification
-- Categories: sedentary_igneous, sedentary_sedimentary, sedentary_limestone,
--             reworked_older_alluvium, reworked_pediment,
--             riverine_recent, riverine_subrecent,
--             marine_bris, marine_acid_sulfate, marine_non_acid_sulfate,
--             organic_shallow, organic_deep

-- ============================================
-- TABLE 1: Sedentary - Igneous & High-Grade Metamorphic
-- (Granite, Granodiorite, Andesite, Basalt, Schist high-grade, Ultrabasic)
-- ============================================

-- Peninsular - Granite/Granodiorite
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Rengam';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Jerangau';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Tai Tak';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Kulai';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Nami';

-- Peninsular - Volcanic (Andesite, Basalt)
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Kuantan';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Lanchang';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Segamat';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Yong Peng';

-- Peninsular - High-grade metamorphic (Schist)
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Pengerang';

-- Peninsular - Ultrabasic
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Ambun';

-- Sabah - Volcanic/Igneous
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Apas';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Jarangan';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Table';
UPDATE soil_series SET parent_material = 'sedentary_igneous' WHERE name = 'Pinianakan';

-- ============================================
-- TABLE 2: Sedentary - Sedimentary & Low-Grade Metamorphic
-- (Shale, Sandstone, Quartzite, Low-grade schist)
-- ============================================

-- Peninsular - Shale
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Bungor';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Batu Anam';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Chat';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Durian';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Gol';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Kuala Brang';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Marang';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Munchong';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Prang';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Seremban';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Kemuning';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Malacca';

-- Peninsular - Sandstone
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Serdang';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Kekura';

-- Peninsular - Quartzite/Low-grade metamorphic
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Kedah';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Batang Merbau';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Biawak';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Ulu Dong';

-- Sabah - Shale/Sandstone
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Paliu';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Antulai';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Kapilit';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Tanjong Lipat';

-- Sarawak - Shale/Sandstone
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Bedup';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Bekenu';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Jakar';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Kumansi';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Merit';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Nyalau';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Keledang';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Kemahang';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Laab';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Tavy';
UPDATE soil_series SET parent_material = 'sedentary_sedimentary' WHERE name = 'Pohoi';

-- ============================================
-- TABLE 12: Sedentary - Limestone
-- ============================================

UPDATE soil_series SET parent_material = 'sedentary_limestone' WHERE name = 'Langkawi';
UPDATE soil_series SET parent_material = 'sedentary_limestone' WHERE name = 'Tangga';

-- ============================================
-- TABLE 3: Reworked - Older Alluvium
-- ============================================

UPDATE soil_series SET parent_material = 'reworked_older_alluvium' WHERE name = 'Harimau';
UPDATE soil_series SET parent_material = 'reworked_older_alluvium' WHERE name = 'Temerloh';

-- ============================================
-- TABLE 4: Reworked - Pediment (Lateritic)
-- ============================================

UPDATE soil_series SET parent_material = 'reworked_pediment' WHERE name = 'Changloon';
UPDATE soil_series SET parent_material = 'reworked_pediment' WHERE name = 'Gajah Mati';
UPDATE soil_series SET parent_material = 'reworked_pediment' WHERE name = 'Jitra';

-- ============================================
-- TABLE 5: Riverine - Recent Alluvium
-- ============================================

UPDATE soil_series SET parent_material = 'riverine_recent' WHERE name = 'Batu Hitam';
UPDATE soil_series SET parent_material = 'riverine_recent' WHERE name = 'Lubok Itek';
UPDATE soil_series SET parent_material = 'riverine_recent' WHERE name = 'Telemong';
UPDATE soil_series SET parent_material = 'riverine_recent' WHERE name = 'Tok Yong';
UPDATE soil_series SET parent_material = 'riverine_recent' WHERE name = 'Chengai';
UPDATE soil_series SET parent_material = 'riverine_recent' WHERE name = 'Gong Chenak';
UPDATE soil_series SET parent_material = 'riverine_recent' WHERE name = 'Lunas';
UPDATE soil_series SET parent_material = 'riverine_recent' WHERE name = 'Teluk Chengai';

-- ============================================
-- TABLE 6: Riverine - Sub-Recent Alluvium
-- ============================================

UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Holyrood';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Rasau';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Sogomana';

-- Sabah/Sarawak riverine (classify as sub-recent by default, older deposits)
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Akob';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Katai';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Nobusu';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Kangkong';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Kranji';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name LIKE 'Bijat%';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Daro';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Miri';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Tatau';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Tukau';
UPDATE soil_series SET parent_material = 'riverine_subrecent' WHERE name = 'Linau';

-- ============================================
-- TABLE 7: Marine - BRIS (Beach Ridges Interspersed with Swales)
-- ============================================

UPDATE soil_series SET parent_material = 'marine_bris' WHERE name = 'Baging';
UPDATE soil_series SET parent_material = 'marine_bris' WHERE name = 'Jambu';
UPDATE soil_series SET parent_material = 'marine_bris' WHERE name = 'Rhu Tapai';
UPDATE soil_series SET parent_material = 'marine_bris' WHERE name = 'Rompin';
UPDATE soil_series SET parent_material = 'marine_bris' WHERE name = 'Rudua';
UPDATE soil_series SET parent_material = 'marine_bris' WHERE name = 'Rusila';

-- ============================================
-- TABLE 8: Marine - Acid Sulfate
-- ============================================

UPDATE soil_series SET parent_material = 'marine_acid_sulfate' WHERE name = 'Jawa';
UPDATE soil_series SET parent_material = 'marine_acid_sulfate' WHERE name = 'Sedu';
UPDATE soil_series SET parent_material = 'marine_acid_sulfate' WHERE name = 'Linau';

-- ============================================
-- TABLE 9: Marine - Non-Acid Sulfate
-- ============================================

UPDATE soil_series SET parent_material = 'marine_non_acid_sulfate' WHERE name = 'Briah';
UPDATE soil_series SET parent_material = 'marine_non_acid_sulfate' WHERE name = 'Sabrang';
UPDATE soil_series SET parent_material = 'marine_non_acid_sulfate' WHERE name = 'Selangor';
UPDATE soil_series SET parent_material = 'marine_non_acid_sulfate' WHERE name = 'Kuala Kedah';

-- Sarawak marine clay (need to verify acid sulfate status)
UPDATE soil_series SET parent_material = 'marine_non_acid_sulfate' WHERE name = 'Mukah';
UPDATE soil_series SET parent_material = 'marine_non_acid_sulfate' WHERE name = 'Merapok';

-- ============================================
-- TABLE 10: Organic - Shallow (50-100cm peat over mineral)
-- ============================================

UPDATE soil_series SET parent_material = 'organic_shallow' WHERE name = 'Bakri';
UPDATE soil_series SET parent_material = 'organic_shallow' WHERE name = 'Anderson';

-- ============================================
-- TABLE 11: Organic - Deep (>100cm peat)
-- ============================================

UPDATE soil_series SET parent_material = 'organic_deep' WHERE name = 'Gondang';
UPDATE soil_series SET parent_material = 'organic_deep' WHERE name = 'Bareo';
UPDATE soil_series SET parent_material = 'organic_deep' WHERE name = 'Gadong';
UPDATE soil_series SET parent_material = 'organic_deep' WHERE name = 'Igan';
UPDATE soil_series SET parent_material = 'organic_deep' WHERE name = 'Klias Peat';
UPDATE soil_series SET parent_material = 'organic_deep' WHERE name = 'Melinau';
UPDATE soil_series SET parent_material = 'organic_deep' WHERE name = 'Mulu';
UPDATE soil_series SET parent_material = 'organic_deep' WHERE name = 'Umor';

-- ============================================
-- Verify results
-- ============================================

SELECT parent_material, COUNT(*) as count
FROM soil_series
GROUP BY parent_material
ORDER BY parent_material;
