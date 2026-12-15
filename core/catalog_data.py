"""
Structured pharmaceutical & nutraceutical formulation catalog imported from client PDF.
Contains all 8 therapeutic segments (334 total formulations).
"""

SEGMENTS = [
    ("liver-care", "Liver Care Products"),
    ("kidney-care", "Kidney Care Products"),
    ("hair-nails-skin", "Hair, Nails & Skin Products"),
    ("uti-support", "UTI Support"),
    ("pregnancy-womens-wellness", "Pregnancy & Women's Wellness"),
    ("reproductive-wellness", "Reproductive Wellness Support"),
    ("sleep-support", "Sleep Support"),
    ("vitamins-dietary-supplements", "Vitamins & Dietary Supplements"),
]

# Tuple format: (segment_slug, ref_code, header, ingredients_list, optional_title)
CATALOG_ENTRIES = [
    # ------------------------------------------------------------------
    # 1. LIVER CARE PRODUCTS (69 formulations, Pages 1-19)
    # ------------------------------------------------------------------
    ("liver-care", "LC-01", "Each Soft Gelatin Capsule Contains", [
        "L-Carnitine 500 mg", "Co-Enzyme Q10 100 mg", "Vitamin K2-7 50 mcg",
        "Astaxanthin 8 mg", "Magnesium Sulphate 50 mg",
        "Zinc Sulphate Monohydrate Eq. to Elemental Zinc 7.5 mg",
    ], None),
    ("liver-care", "LC-02", "Each Tablet Contains", [
        "Co Q-10 (CoEnzyme Q 10) 100 mg", "Lycopene 2500 mcg",
        "L-Arginine 1000 mcg", "L-Carnitine 500 mg",
    ], None),
    ("liver-care", "LC-03", "Each Tablet Contains", [
        "S-Adenosyl-L-Methionine 400 mg",
    ], None),
    ("liver-care", "LC-04", "Each Film Coated Tablet Contains", [
        "L-Carnitine Tartrate Eq. to L-Carnitine 500 mg", "Co-Enzyme Q-10 120 mg",
        "Choline Hydrogen Tartrate Eq. to Choline 1500 mcg",
        "Sodium Selenite Eq. to Selenium 40 mcg",
    ], None),
    ("liver-care", "LC-05", "Each 10g Sachet Contains", [
        "L-Leucine 2.34 g", "L-Isoleucine 1.20 g", "L-Valine 1.56 g", "Zinc Citrate 24 mg",
    ], None),
    ("liver-care", "LC-06", "Each 5g Sachet Contains", [
        "L-Leucine 2.5 g", "L-Isoleucine 1.25 g", "L-Valine 1.25 g",
    ], None),
    ("liver-care", "LC-07", "Each Soft Gelatin Capsule Contains", [
        "Co Enzyme Q-10 100 mg", "L-Arginine 100 mg", "L-Carnitine 100 mg",
        "Lycopene 5000 mcg", "EPA 90 mg", "DHA 60 mg", "Selenium 12.5 mcg",
        "Vitamin E 10 mg", "Zinc 10 mg", "Vitamin B1 10 mg", "Vitamin B2 10 mg",
        "Vitamin B12 1.25 mcg", "Vitamin B6 2 mg",
    ], None),
    ("liver-care", "LC-08", "Each 5g Sachet Contains", [
        "L-Ornithine L-Aspartate 3 g",
    ], None),
    ("liver-care", "LC-09", "Each Hard Gelatin Capsule Contains", [
        "Milk Thistle (Silymarin 80%) 400 mg", "N-Acetyl L-Cysteine 400 mg",
        "Tauroursodeoxycholic Acid 200 mg", "L-Ornithine L-Aspartate 125 mg",
        "Triphala 100 mg", "Ginseng 25 mg", "Green Tea Extract (10:1) 50 mg",
        "Licorice 50 mg", "Turmeric 75 mg", "Ginkgo Biloba 65 mg", "Ginger 50 mg",
        "Garlic 25 mg", "Astragalus gremmifer (60:1) 50 mg", "Piperine 5 mg",
        "Japanese Glutathione 25 mg",
    ], None),
    ("liver-care", "LC-10", "Each Sachet Contains", [
        "N-Acetyl L-Cysteine 1200 mg", "Alpha Lipoic Acid 25 mg",
        "Taraxacum officinale Leaf Extract Eq. to Taraxacum officinale Leaf (4:1) 500 mg",
        "Piper nigrum Fruit Extract 10 mg", "Zingiber officinale Rhizome Extract 10 mg",
    ], None),
    ("liver-care", "LC-11", "Each Tablet Contains", [
        "Milk Thistle (Silymarin) Extract 300 mg", "Dandelion Extract 100 mg",
        "Alpha Lipoic Acid 100 mg", "N-Acetyl-L-Cysteine 100 mg",
        "Chicory Seed Extract 100 mg", "Bhumi Amla Extract 50 mg",
        "Choline (Choline Bitartrate) 50 mg", "Turmeric Root (Curcumin) 25 mg",
        "Ginger (Zingiber officinale) 25 mg", "Zinc Oxide 12 mg",
        "Vitamin E (D-Alpha Tocopheryl Acetate) 10 mg", "Black Pepper (Piperine 95%) 5 mg",
        "Selenium (Sodium Selenite) 40 mcg",
    ], None),
    ("liver-care", "LC-12", "Each Hard Gelatin Capsule Contains", [
        "Milk Thistle 80% Silymarin 300 mg", "Dandelion Root Extract 100 mg",
        "Blend 325 mg (Kutki + Kalmegh + Punarnava)", "Bhumi Amla 225 mg",
        "N-Acetyl L-Cysteine 99% 375 mg",
    ], None),
    ("liver-care", "LC-13", "Each Hard Gelatin Capsule Contains (Serving size 2)", [
        "N-Acetyl Cysteine 600 mg", "Milk Thistle Extract 300 mg", "Cordyceps Extract 100 mg",
        "Beet Root Extract 40 mg", "Dandelion Extract 40 mg", "Arjuna Bark 40 mg",
        "Chanca Piedra Extract 40 mg", "Jujube Extract 20 mg",
        "Black Pepper Extract 10 mg", "Curcumin Extract 10 mg",
    ], None),
    ("liver-care", "LC-14", "Each Hard Gelatin Capsule Contains (Serving size 2)", [
        "TUDCA (Tauroursodeoxycholic Acid) 500 mg",
        "Milk Thistle 10:1 Extract 300 mg (Eq. to 1000 mg Dandelion powder)",
        "Dandelion 10:1 Extract 100 mg",
        "L-Arginine 15:1 Extract 150 mg (Eq. to 2250 mg L-Arginine powder)",
        "Ashwagandha 10:1 Extract 50 mg (Eq. to 500 mg Ashwagandha powder)",
        "Panax Ginseng Root 10:1 Extract 50 mg (Eq. to 500 mg Panax Ginseng Root powder)",
        "Astragalus Root 10:1 Extract 50 mg (Eq. to 500 mg Astragalus Root powder)",
    ], None),
    ("liver-care", "LC-15", "Each Tablet Contains", [
        "TUDCA 1000 mg", "Milk Thistle 300 mg", "Dandelion Root 100 mg",
        "N-Acetyl Cysteine 300 mg", "Alpha Lipoic Acid 30 mg", "Black Pepper 30 mg",
        "Berberine 140 mg", "L-Arginine 100 mg",
    ], None),
    ("liver-care", "LC-16", "Each Capsule Contains (Veg Capsule)", [
        "TUDCA 600 mg", "Milk Thistle Extract 100 mg",
    ], None),
    ("liver-care", "LC-17", "Each Capsule Contains (Veg Capsule)", [
        "TUDCA 600 mg",
    ], None),
    ("liver-care", "LC-18", "Each Capsule Contains (Veg Capsule)", [
        "Silymarin 200 mg", "N-Acetyl Cysteine 50 mg", "Kutki 50 mg",
        "Punarnava 50 mg", "Amla 75 mg", "Licorice 75 mg",
    ], None),
    ("liver-care", "LC-19", "Each Hard Gelatin Capsule Contains", [
        "Milk Thistle Seed Extract 250 mg",
    ], None),
    ("liver-care", "LC-20", "Each Hard Gelatin Capsule Contains", [
        "Milk Thistle (70% Silymarin) 400 mg", "Dandelion 80 mg", "Ginger Rhizomes Extract 10 mg",
    ], None),
    ("liver-care", "LC-21", "Each Hard Gelatin Capsule Contains", [
        "Max Shield 300 mg (Terminalia Chebula & Sphaeranthus Indicus)",
        "Schisandra Extract (Fruit) 250 mg (Standardized to 90% total Schisandrins)",
        "Lipoza Silymarin (Liposomal Milk Thistle Extract) 50 mg",
        "Dandelion Extract 50 mg",
        "Eriocitrin 25 mg (Standardized to 10% Eriocitrin & 75% Citrus Bioflavonoids)",
        "Vitamin E 10 mg",
    ], None),
    ("liver-care", "LC-22", "Each Tablet Contains", [
        "Milk Thistle (Silybum marianum) Extract 250 mg", "N-Acetyl-L-Cysteine 150 mg",
        "Dandelion Extract 100 mg", "Curcumin 95% 75 mg",
        "Amla (Phyllanthus emblica) Fruit Extract 10% Tannins 50 mg",
        "Bhuiamlaki (Phyllanthus amarus) Extract 0.5% Bitters 50 mg",
        "Chicory (Cichorium intybus) 50 mg",
        "Kutki (Picrorhiza kurroa) Extract 0.5% Bitters 50 mg",
        "Vitamin C 20 mg", "Black Pepper Extract 1 mg",
    ], None),
    ("liver-care", "LC-23", "Each Tablet Contains", [
        "Milk Thistle Extract (Silybum marianum) 200 mg",
        "Kalmegh Extract (Andrographis paniculata) 100 mg",
        "Kutaki Extract (Picrorhiza kurroa) 70 mg",
        "Kasani Extract (Cichorium intybus) 25 mg",
        "Curcuma longa Extract 25 mg", "Bhuamlaki Extract (Phyllanthus amarus) 25 mg",
    ], None),
    ("liver-care", "LC-24", "Each Hard Gelatin Capsule Contains (Serving size 2)", [
        "Saw Palmetto Extract 320 mg", "Beta Sitosterol 330 mg",
        "Stinging Nettle Root Extract 180 mg", "Curcumin (95% Curcuminoids) 100 mg",
        "Gokshura Extract (Tribulus Terrestris) 100 mg", "Varuna Extract 100 mg",
        "Pygeum Africanum Bark Extract 100 mg", "Pumpkin Seed Extract 75 mg",
        "Neem Leaf Extract 50 mg", "Punarnava Extract 50 mg", "Chandraprabha Vati 25 mg",
        "Lycopene (Tomato Extract) 10 mg", "Shilajit Extract 150 mg",
    ], None),
    ("liver-care", "LC-25", "Each Tablet Contains", [
        "Silymarin 80% (Milk Thistle) Extract 140 mg", "L-Ornithine 75 mg",
        "L-Aspartic Acid 75 mg", "Andrographis paniculata Extract (10% Andrographolides) 65 mg",
        "L-Glutathione 50 mg", "Terminalia Chebula Extract (30% Tannins) 150 mg",
        "Sphaeranthus indicus Extract (5% Tannins & 20% Flavonoids) 50 mg",
        "L-Methionine 50 mg",
    ], None),
    ("liver-care", "LC-26", "Each Tablet Contains", [
        "Milk Thistle Extract 200 mg", "Dandelion Leaf Extract (10:1) 100 mg",
        "Barberry Root 100 mg", "Turmeric Rhizome Powder 100 mg",
        "Choline Tartrate Citrate 100 mg", "Inositol 100 mg",
        "L-Taurine 100 mg", "L-Methionine 100 mg",
    ], None),
    ("liver-care", "LC-27", "Each Tablet Contains (Serving Size: 2 Tablets)", [
        "Milk Thistle Extract (30:1) 800 mg", "Citrus Bioflavonoids 150 mg",
        "Curcuma Longa Rhizome Powder 100 mg", "Trigonella Foenum-graecum Seeds 10 mg",
        "Zingiber officinale Rhizome Extract 10 mg", "Allium sativum Bulbs Extract Powder 10 mg",
        "Glycyrrhiza glabra Extract 10 mg", "Beta vulgaris Root 10 mg",
        "Choline Hydrogen Tartrate 5000 mcg", "Inositol 5000 mcg", "Vitamin C 12 mg",
        "Vitamin B3 9 mg", "Vitamin E 5 mg", "Vitamin B5 2.5 mg", "Vitamin B2 1.25 mg",
        "Vitamin B6 1.2 mg", "Vitamin B1 0.9 mg", "Vitamin B9 176.47 mcg",
        "Vitamin B12 2.2 mcg", "Zinc 8.5 mg", "Selenium 40 mcg",
    ], None),
    ("liver-care", "LC-28", "Each Tablet Contains", [
        "Silymarin Extract (80%) 300 mg", "Co Enzyme Q-10 100 mg",
        "Vitamin C 32.5 mg", "Vitamin E 5 mg",
    ], None),
    ("liver-care", "LC-29", "Each Capsule Contains (Serving Size: 2 Capsules)", [
        "N-Acetyl Cysteine 900 mg", "Organic Milk Thistle 400 mg",
        "Beetroot (Beta Vulgaris) 50 mg", "Dandelion (Taraxacum Officinale) 50 mg",
    ], None),
    ("liver-care", "LC-30", "Each Tablet Contains", [
        "Milk Thistle Seed Extract 500 mg", "Schisandra Extract 500 mg",
        "Phyllanthus Niruri 250 mg", "Glutathione 200 mg", "Turmeric Root Extract 100 mg",
    ], None),
    ("liver-care", "LC-31", "Each Capsule Contains (Serving Size: 2 Capsules)", [
        "N-Acetyl Cysteine 900 mg", "Milk Thistle 80% 400 mg",
        "Beta Vulgaris Root Extract 50 mg", "Taraxacum officinale 50 mg",
        "Zingiber officinale Rhizome Extract 10 mg", "Curcuma Longa Rhizome Extract 10 mg",
        "Piper Longum Extract 2.5 mg",
    ], None),
    ("liver-care", "LC-32", "Each Tablet Contains", [
        "Silymarin Extract 140 mg", "L-Carnitine 50 mg", "L-Ornithine 50 mg",
        "Choline Bitartrate 50 mg", "Myo Inositol 50 mg", "N-Acetyl L-Cysteine 50 mg",
        "Vitamin C 40 mg", "L-Glutathione 15 mg", "Vitamin E 10 mg",
        "Elemental Zinc 10 mg", "Calcium Pantothenate 5 mg", "Elemental Iron 3 mg",
        "CoEnzyme Q-10 2.5 mg", "Vitamin B6 2 mg", "Vitamin B2 1.3 mg",
        "Vitamin B1 1.1 mg", "Folic Acid 100 mcg", "Elemental Selenium 40 mcg",
        "Vitamin D 10 mcg", "Vitamin B12 1 mcg",
    ], None),
    ("liver-care", "LC-33", "Each Capsule Contains (Serving Size: 2 Capsules)", [
        "Milk Thistle (80% Silymarin) 500 mg", "Aged Garlic Extract (10:1) 300 mg",
        "Choline 150 mg", "L-Glutathione (98%) 50 mg",
        "Dandelion Root Extract (10:1) 50 mg", "Piperine 20 mg",
    ], None),
    ("liver-care", "LC-34", "Each Capsule Contains (Serving Size: 2 Capsules)", [
        "Vitamin E 3.5 mg", "Zinc (as Zinc Citrate) 15 mg", "Selenium 200 mcg",
        "Tocotrienols 20% Palm Fruit Extract 160 mg", "N-Acetyl Cysteine 500 mg",
        "Alpha Lipoic Acid 100 mg",
    ], None),
    ("liver-care", "LC-35", "Each Capsule Contains (Serving Size: 2 Capsules)", [
        "Symbiotic Proprietary Blend 360 mg (~200 Million CFU)",
        "Fructooligosaccharide", "Lactobacillus Casei", "Lactobacillus Rhamnosus",
        "Streptococcus Thermophilus", "Lactobacillus Acidophilus",
        "Bifidobacterium Breve", "Bifidobacterium Longum", "Lactobacillus Bulgaricus",
    ], None),
    ("liver-care", "LC-36", "Each Tablet Contains", [
        "N-Acetyl L-Cysteine 600 mg", "Milk Thistle 600 mg", "Piperine 95% 10 mg",
    ], None),
    ("liver-care", "LC-37", "Each Tablet Contains (Serving Size: 2 Tablets)", [
        "Milk Thistle Extract 600 mg", "Kasani Extract 400 mg", "Dandelion 200 mg",
        "Punarnava 200 mg", "Kutaki 50 mg", "Bhui Amlaki 50 mg", "Amlaki 50 mg",
        "Licorice 10 mg", "Piper Nigrum Dry 10 mg", "Vitamin E 10 mg",
    ], None),
    ("liver-care", "LC-38", "Each Softgel Capsule Contains", [
        "Cod Liver Oil 300 mg", "EPA 25.95 mg", "DHA 18.75 mg",
        "Vitamin A 102.25 mcg", "Vitamin D3 8.92 mcg",
    ], None),
    ("liver-care", "LC-39", "Each Effervescent Tablet Contains", [
        "Silymarin (80%) 200 mg", "Ginseng 50 mg", "Green Tea 50 mg",
        "Licorice 50 mg", "Turmeric 50 mg", "Dahusamani 50 mg",
        "Ginkgo Biloba 50 mg", "Ginger 50 mg", "Garlic 50 mg", "Astragalus 50 mg",
    ], None),
    ("liver-care", "LC-40", "Each Effervescent Tablet Contains", [
        "Milk Thistle Extract 250 mg", "Ginkgo Biloba Dried Leaves Extract 120 mg",
        "Korean Ginseng Root Extract 100 mg", "L-Glutathione 100 mg",
        "Dandelion (10:1) Extract 100 mg", "Licorice Extract 60 mg",
        "Ginger Standardized Extract 60 mg", "Vitamin C 20 mg",
        "Fenugreek Seeds Extract 10 mg", "Kutaki Extract 10 mg",
    ], None),
    ("liver-care", "LC-41", "Each Tablet Contains", [
        "Choline Bitartrate 300 mg", "Silymarin 80% 280 mg",
        "L-Glutathione 280 mg", "N-Acetyl-L-Cysteine 260 mg",
    ], None),
    ("liver-care", "LC-42", "Each Tablet Contains", [
        "Milk Thistle (Silybum marianum) 400 mg",
        "Dandelion (Taraxacum officinale) Leaf Extract 50 mg",
        "Kasani (Chicory, Cichorium intybus) Root Extract 50 mg",
        "Bhumi Amla (Phyllanthus amarus) Extract 100 mg",
        "Kalmegh (Andrographis paniculata) Whole Plant Extract 50 mg",
        "Punarnava (Boerhavia diffusa) Aerial Extract 50 mg",
        "Kutki (Picrorhiza kurroa) Extract 80 mg",
        "Himsraa (Capparis sepiaria) Root Extract 40 mg",
        "Licorice (Glycyrrhiza glabra, Glycyrrhizin 30%) Extract 50 mg",
        "Turmeric (Curcuma longa) Rhizome Extract 50 mg",
        "Amla (Emblica officinalis) Dried Fruit 80 mg",
        "Triphala Fruit Extract 80 mg", "Vitamin E (DL-Alpha-Tocopheryl Acetate) 10 mg",
        "Arjuna (Terminalia arjuna) Bark/Leaf Extract 80 mg",
        "Vitamin D3 600 IU", "Piperine (Piper nigrum) Extract 10 mg",
    ], None),
    ("liver-care", "LC-43", "Each Tablet Contains (Serving Size: 2 Tablets)", [
        "Milk Thistle (Silybum marianum, Std. 80% Silymarin) 400 mg",
        "NAC (N-Acetyl-L-Cysteine) 120 mg", "Kutki (Picrorhiza kurroa) 120 mg",
        "Kalmegh (Andrographis paniculata) 120 mg",
        "Bhumyamalaki (Phyllanthus amarus) 101.50 mg",
        "Dandelion (Taraxacum officinale) Root Extract 80 mg",
        "Zinc (Zinc Gluconate) 8.50 mg", "Turmeric (Curcuma longa) 50 mg",
        "Selenium (L-Selenomethionine) 20 mg",
    ], None),
    ("liver-care", "LC-44", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "Vitamin B1 1.4 mg", "Vitamin B2 1.84 mg", "Vitamin B3 4.11 mg",
        "Vitamin B5 2.56 mg", "Vitamin B6 1.9 mg", "Vitamin B7 7.2 mcg",
        "Vitamin B9 2.5 mcg", "Vitamin B12 2.2 mcg", "Selenium Extract 40 mcg",
        "Milk Thistle (80% Silymarin Flavonoids) 800 mg",
        "Turmeric (Curcuma longa) Ext. (95% Curcuminoids) 100 mg",
        "Ginger (Zingiber officinale) Ext. (2.5% Gingerols) 50 mg",
        "Black Pepper (Piper nigrum) Ext. (95% Piperine) 5 mg",
    ], None),
    ("liver-care", "LC-45", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "N-Acetyl L-Cysteine 600 mg", "Milk Thistle 400 mg",
        "Green Tea (Camellia sinensis) 200 mg (Tea Catechins)",
        "Beetroot (Beta vulgaris) 50 mg",
    ], None),
    ("liver-care", "LC-46", "Each Effervescent Tablet Contains", [
        "N-Acetyl-L-Cysteine 600 mg", "Milk Thistle (Silybum marianum) Extract 600 mg",
    ], None),
    ("liver-care", "LC-47", "Each Tablet Contains (Serving Size: 2 Tablets)", [
        "Milk Thistle Extract 500 mg (Silybum marianum 80%)",
        "Dandelion 40 mg", "Piperine 95% 5 mg",
    ], None),
    ("liver-care", "LC-48", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "Milk Thistle 30:1 (Silybum marianum) 800 mg (80% Flavonoids, Eq. to 24000 mg Milk Thistle)",
    ], None),
    ("liver-care", "LC-49", "Each Tablet Contains", [
        "TUDCA 1500 mg", "Milk Thistle 450 mg", "Dandelion Root 150 mg",
        "N-Acetyl Cysteine 450 mg", "Alpha Lipoic Acid 45 mg", "Black Pepper 45 mg",
        "Berberine 210 mg", "L-Arginine 150 mg",
    ], None),
    ("liver-care", "LC-50", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "Milk Thistle (Silybum marianum - Std. >= 80% Silymarin) Extract 600 mg",
    ], None),
    ("liver-care", "LC-51", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "TUDCA 550 mg", "Milk Thistle Seed Powder 350 mg", "Senna Leaf Extract 200 mg",
        "Dandelion Powder 100 mg", "L-Arginine Powder 200 mg",
        "Ashwagandha 100 mg", "Astragalus Root Powder 100 mg",
    ], None),
    ("liver-care", "LC-52", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "Milk Thistle Extract (Silybum marianum) 1000 mg (80% Silymarin)",
    ], None),
    ("liver-care", "LC-53", "Each Tablet Contains (Serving Size: 2 Tablets)", [
        "Nano Formulated Milk Thistle 250 mg", "Nano Formulated Dandelion 100 mg",
        "Turmeric (Water Soluble Peptide) 50 mg",
    ], None),
    ("liver-care", "LC-54", "Each Hard Gelatin Capsule Contains", [
        "L-Glutathione Reduced 100 mg", "N-Acetyl L-Cysteine 100 mg",
        "Milk Thistle (Silybum marianum) Seed Extract (80% Silymarin) 100 mg",
        "Soy Lecithin (40% Phosphatidyl Choline) 100 mg",
        "Trimethylglycine (Betaine) 100 mg",
        "Dandelion (Root) Extract (4% Flavonoids) 100 mg",
    ], None),
    ("liver-care", "LC-55", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "Milk Thistle (Silybum marianum) 1000 mg", "Silymarin 800 mg",
    ], None),
    ("liver-care", "LC-56", "Each Hard Gelatin Capsule Contains", [
        "Milk Thistle 400 mg", "Curcumin 200 mg",
    ], None),
    ("liver-care", "LC-57", "Each Softgel Contains (Serving Size: 2 Softgels)", [
        "Cod Liver Oil 600 mg (Providing EPA 60 mg, DHA 66 mg)",
        "Vitamin A 843 IU", "Vitamin D 90 IU",
    ], None),
    ("liver-care", "LC-58", "Each Softgel Contains (Serving Size: 2 Softgels)", [
        "Cod Liver Oil 600 mg", "Omega 3 96 mg", "EPA 54 mg", "DHA 42 mg",
        "Vitamin E 10 mg", "Vitamin A 840 mcg", "Vitamin D3 60 IU",
    ], None),
    ("liver-care", "LC-59", "Each Tablet Contains", [
        "Silymarin 80% (Milk Thistle) 140 mg", "L-Ornithine 75 mg",
        "L-Aspartic Acid 75 mg", "Andrographis paniculata Extract 65 mg (10% Andrographolides)",
        "L-Glutathione 50 mg", "Terminalia chebula Extract (30% Tannins) 50 mg",
        "Sphaeranthus indicus Extract 50 mg (5% Tannins & 2% Flavonoids)",
        "L-Methionine 50 mg", "Vitamin E 5 mg", "Vitamin B6 0.95 mg",
        "Folic Acid 110 mcg", "Selenium 20 mcg",
    ], None),
    ("liver-care", "LC-60", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "Milk Thistle Seed Extract 30:1 500 mg (80% Silymarin, Eq. to 15000 mg Milk Thistle)",
        "Proprietary Blend 400 mg (Dandelion Root, Beetroot, Turmeric, Ginger Extracts)",
    ], None),
    ("liver-care", "LC-61", "Each Effervescent Tablet Contains", [
        "Silymarin 250 mg", "Dandelion 50 mg", "Liquorice 50 mg", "Ginger 50 mg",
        "Garlic 50 mg", "Ginseng 50 mg", "Green Chirette 50 mg",
        "Vitamin B1 100 mg", "Vitamin B12 2 mg",
    ], None),
    ("liver-care", "LC-62", "Each Tablet Contains (Serving Size: 2 Tablets)", [
        "Dandelion Extract 500 mg", "Milk Thistle Extract 450 mg",
        "Glutathione 50 mg", "Piperine 10 mg",
    ], None),
    ("liver-care", "LC-63", "Each Tablet Contains", [
        "Milk Thistle 80.1% Extract 400 mg", "Varring Extract 150 mg",
        "Panthar Chatta Extract 150 mg", "Curcumines Extract 100 mg",
        "Licorice Extract 100 mg", "Dandelion Root Extract 100 mg",
        "Punarnava Extract 75 mg", "L-Methionine 15 mg",
        "Choline 50 mg", "Inositol 50 mg", "Piper Extract 10 mg",
    ], None),
    ("liver-care", "LC-64", "Each Tablet Contains (Serving Size: 2 Tablets)", [
        "Milk Thistle Extract (80% Silymarin) 450 mg", "L-Glutathione (99.1% Pure Vegan) 100 mg",
        "N-Acetyl L-Cysteine 100 mg", "Bhumi Amla Extract (4:1) 100 mg",
        "Stinging Nettle Root Extract (10:1) 275 mg", "Schisandra Berry Extract 150 mg",
        "Ginger Root Extract (5%) 125 mg", "Turmeric Rhizome (95%) 125 mg",
        "Black Pepper Extract (95%) 10 mg", "Vitamin A (as Beta-Carotene) 200 IU",
        "Vitamin C (as L-Ascorbic Acid) 40 mg", "Vitamin D3 (Cholecalciferol) 300 IU",
        "Vitamin E (D-Alpha Tocopherol Acetate) 10 mg", "Zinc (Zinc Gluconate) 12 mg",
        "Selenium (Sodium Selenite) 40 mcg",
    ], None),
    ("liver-care", "LC-65", "Each Tablet Contains (Serving Size: 2 Tablets)", [
        "Nano Formulated Milk Thistle 400 mg",
    ], None),
    ("liver-care", "LC-66", "Each Tablet Contains", [
        "Milk Thistle Extract (30:1) 1200 mg (Eq. to 36000 mg of Milk Thistle)",
    ], None),
    ("liver-care", "LC-67", "Each Tablet Contains", [
        "Milk Thistle Extract (30:1) 1200 mg (Eq. to 36000 mg of Milk Thistle)",
    ], None),
    ("liver-care", "LC-68", "Each Veg Capsule Contains", [
        "Silybum marianum Extract 600 mg (Milk Thistle 25:1)",
    ], None),
    ("liver-care", "LC-69", "Each Hard Gelatin Capsule Contains", [
        "Milk Thistle (Silybum marianum) Ext. 400 mg (70% Silymarin)",
        "Dandelion (Taraxacum officinale) Leaves Extract 80 mg",
        "Ginger (Zingiber officinale) Rhizomes Extract 10 mg (5% Gingerols)",
    ], None),

    # ------------------------------------------------------------------
    # 2. KIDNEY CARE PRODUCTS (40 formulations, Pages 20-28)
    # ------------------------------------------------------------------
    ("kidney-care", "KC-01", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "Cranberry Fruit Powder (Vaccinium macrocarpon) 500 mg",
        "Astragalus Root Extract (Astragalus membranaceus) 100 mg",
        "Buchu Leaf Extract (Agathosma betulina) 100 mg",
        "Horsetail (Aerial Parts) Powder 100 mg",
        "Juniper Berry Fruit Powder 100 mg", "Uva Ursi Leaf Powder 100 mg",
        "Nettle Leaf Extract 50 mg",
        "Proprietary Blend 50 mg (Blueberry, Cinnamon Bark, Turmeric Root, Dandelion Root, Ginger Root, Grape Seed)",
    ], None),
    ("kidney-care", "KC-02", "Each Tablet Contains", [
        "Cranberry Extract 250 mg", "Dandelion Root Extract 100 mg",
        "Punarnava Extract 150 mg", "Gokshura Extract 100 mg",
        "Vitamin C 40 mg", "Magnesium Oxide 50 mg",
    ], None),
    ("kidney-care", "KC-03", "Each Hard Gelatin Capsule Contains", [
        "Chanca Piedra Extract 300 mg", "Horsetail Extract 100 mg",
        "Juniper Berry Extract 75 mg", "Nettle Leaf Extract 100 mg",
        "Parsley Extract 75 mg",
    ], None),
    ("kidney-care", "KC-04", "Each 5 g Sachet Contains", [
        "Potassium Citrate 1000 mg", "Magnesium Citrate 500 mg",
        "Cranberry Powder 800 mg", "Lemon Extract 500 mg",
        "Dandelion Root Powder 700 mg", "Vitamin C 100 mg",
    ], None),
    ("kidney-care", "KC-05", "Each Soft Gelatin Capsule Contains", [
        "Cranberry Seed Oil 300 mg", "Pumpkin Seed Oil 200 mg",
        "Parsley Seed Oil 100 mg", "Vitamin E 10 mg",
    ], None),
    ("kidney-care", "KC-06", "Each Tablet Contains", [
        "Chanca Piedra Extract 250 mg", "Varuna Bark Extract 200 mg",
        "Kulthi Extract 150 mg", "Magnesium Citrate 100 mg", "Potassium Citrate 150 mg",
    ], None),
    ("kidney-care", "KC-07", "Each Hard Gelatin Capsule Contains", [
        "Cranberry Extract 300 mg", "Uva Ursi Extract 150 mg",
        "Corn Silk Extract 100 mg", "Goldenrod Extract 100 mg", "Vitamin B6 5 mg",
    ], None),
    ("kidney-care", "KC-08", "Each Tablet Contains", [
        "Astragalus Extract 200 mg", "Grape Seed Extract 100 mg",
        "Green Tea Extract 100 mg", "Turmeric Extract 75 mg", "Ginger Extract 50 mg",
    ], None),
    ("kidney-care", "KC-09", "Each Tablet Contains", [
        "Punarnava Extract (Boerhavia diffusa) 250 mg",
        "Gokshura Extract (Tribulus terrestris) 200 mg",
        "Varuna Extract (Crataeva nurvala) 150 mg", "Palash Extract 100 mg",
    ], None),
    ("kidney-care", "KC-10", "Each Hard Gelatin Capsule Contains", [
        "Chanca Piedra Extract 300 mg", "Dandelion Root Extract 150 mg",
        "Juniper Berry Extract 100 mg", "Parsley Extract 75 mg",
    ], None),
    ("kidney-care", "KC-11", "Each Tablet Contains", [
        "Cranberry Extract 300 mg", "Uva Ursi Extract 150 mg",
        "Corn Silk Extract 100 mg", "Vitamin C 40 mg",
    ], None),
    ("kidney-care", "KC-12", "Each Hard Gelatin Capsule Contains", [
        "Chanca Piedra Extract 350 mg", "Varuna Extract 200 mg",
        "Kulthi Extract 150 mg", "Magnesium Citrate 100 mg",
    ], None),
    ("kidney-care", "KC-13", "Each 5 g Sachet Contains", [
        "Potassium Citrate 1200 mg", "Magnesium Citrate 400 mg",
        "Cranberry Powder 800 mg", "Lemon Extract 600 mg", "Vitamin C 100 mg",
    ], None),
    ("kidney-care", "KC-14", "Each 4 g Sachet Contains", [
        "Potassium Bicarbonate 1000 mg", "Magnesium Carbonate 300 mg",
        "Citric Acid 900 mg", "Sodium Bicarbonate 800 mg", "Lemon Flavour q.s.",
    ], None),
    ("kidney-care", "KC-15", "Each Tablet Contains", [
        "Astragalus Extract 200 mg", "Grape Seed Extract 100 mg",
        "Green Tea Extract 100 mg", "Turmeric Extract 75 mg",
    ], None),
    ("kidney-care", "KC-16", "Each Hard Gelatin Capsule Contains", [
        "Cranberry Extract 300 mg", "Dandelion Root Extract 150 mg",
        "Nettle Leaf Extract 100 mg", "Juniper Berry Extract 75 mg",
    ], None),
    ("kidney-care", "KC-17", "Each Tablet Contains", [
        "Punarnava Extract 250 mg", "Varuna Extract 200 mg",
        "Gokshura Extract 150 mg", "Shilajit Extract 50 mg",
    ], None),
    ("kidney-care", "KC-18", "Each 5 g Sachet Contains", [
        "Cranberry Extract 1000 mg", "D-Mannose 1000 mg",
        "Potassium Citrate 800 mg", "Vitamin C 100 mg",
    ], None),
    ("kidney-care", "KC-19", "Each Tablet Contains", [
        "Astragalus Extract 250 mg", "Ginkgo Biloba Extract 120 mg",
        "Coenzyme Q10 30 mg", "Vitamin E 10 mg",
    ], None),
    ("kidney-care", "KC-20", "Each Soft Gelatin Capsule Contains", [
        "Cranberry Seed Oil 200 mg", "Pumpkin Seed Oil 300 mg",
        "Parsley Seed Oil 100 mg", "Vitamin E 10 mg",
    ], None),
    ("kidney-care", "KC-21", "Each Hard Gelatin Capsule Contains", [
        "Potassium Citrate 300 mg", "Magnesium Citrate 150 mg",
        "Vitamin B6 5 mg", "Zinc 10 mg",
    ], None),
    ("kidney-care", "KC-22", "Each Tablet Contains", [
        "Varuna Extract 300 mg", "Punarnava Extract 200 mg",
        "Kulthi Extract 150 mg", "Gokshura Extract 150 mg",
    ], None),
    ("kidney-care", "KC-23", "Each Hard Gelatin Capsule Contains", [
        "Cranberry Extract 250 mg", "Astragalus Extract 200 mg",
        "Green Tea Extract 100 mg", "Resveratrol 50 mg",
    ], None),
    ("kidney-care", "KC-24", "Each Veg Capsule Contains", [
        "Cranberry Extract (30% PAC) 200 mg", "Astragalus Root Extract 100 mg",
        "Chanca Piedra Extract 100 mg", "Horsetail Extract 50 mg",
        "Uva Ursi Extract 50 mg", "Stinging Nettle Extract 25 mg",
    ], None),
    ("kidney-care", "KC-25", "Each Hard Gelatin Capsule Contains", [
        "Dandelion Root Extract 200 mg", "Parsley Extract 100 mg",
        "Juniper Berry Extract 100 mg", "Hydrangea Root Extract 50 mg",
        "Ginger Extract 50 mg",
    ], None),
    ("kidney-care", "KC-26", "Each Tablet Contains", [
        "Cranberry Extract 300 mg", "D-Mannose 300 mg",
        "Vitamin C 100 mg", "Zinc 10 mg",
    ], None),
    ("kidney-care", "KC-27", "Each Hard Gelatin Capsule Contains", [
        "Chanca Piedra Extract 400 mg", "Potassium Citrate 200 mg",
        "Magnesium Citrate 100 mg", "Vitamin B6 5 mg",
    ], None),
    ("kidney-care", "KC-28", "Each Tablet Contains", [
        "Grape Seed Extract 150 mg", "Green Tea Extract 100 mg",
        "Turmeric Extract 100 mg", "Resveratrol 50 mg",
    ], None),
    ("kidney-care", "KC-29", "Each 4 g Sachet Contains", [
        "Potassium Citrate 1200 mg", "Sodium Bicarbonate 800 mg",
        "Magnesium Carbonate 300 mg", "Vitamin C 100 mg",
    ], None),
    ("kidney-care", "KC-30", "Each Hard Gelatin Capsule Contains", [
        "Blueberry Extract 100 mg", "Bilberry Extract 100 mg",
        "Raspberry Extract 100 mg", "Grape Seed Extract 100 mg",
    ], None),
    ("kidney-care", "KC-31", "Each Hard Gelatin Capsule Contains", [
        "Astragalus Extract 200 mg", "Goldenrod Extract 100 mg",
        "Birch Leaf Extract 100 mg", "Buchu Leaf Extract 100 mg",
    ], None),
    ("kidney-care", "KC-32", "Each Hard Gelatin Capsule Contains", [
        "Potassium Citrate 300 mg", "Magnesium Citrate 150 mg",
        "Calcium Citrate 100 mg", "Vitamin B6 5 mg",
    ], None),
    ("kidney-care", "KC-33", "Each Tablet Contains", [
        "Parsley Extract 200 mg", "Juniper Berry Extract 150 mg",
        "Dandelion Root Extract 150 mg", "Nettle Leaf Extract 100 mg",
    ], None),
    ("kidney-care", "KC-34", "Each Hard Gelatin Capsule Contains", [
        "Chanca Piedra Extract 200 mg", "Uva Ursi Extract 150 mg",
        "Horsetail Extract 100 mg", "Java Tea Extract 50 mg",
    ], None),
    ("kidney-care", "KC-35", "Each 5 g Sachet Contains", [
        "Cranberry Extract 500 mg", "D-Mannose 1000 mg",
        "Potassium Citrate 500 mg", "Vitamin C 100 mg",
    ], None),
    ("kidney-care", "KC-36", "Each Soft Gelatin Capsule Contains", [
        "Cranberry Seed Oil 200 mg", "Pumpkin Seed Oil 400 mg",
        "Parsley Seed Oil 100 mg", "Vitamin E 10 mg",
    ], None),
    ("kidney-care", "KC-37", "Each Tablet Contains", [
        "Coenzyme Q10 50 mg", "Astragalus Extract 200 mg",
        "Ginkgo Biloba Extract 120 mg", "Vitamin E 10 mg",
    ], None),
    ("kidney-care", "KC-38", "Each 5 g Sachet Contains", [
        "Lemon Extract 800 mg", "Potassium Citrate 1000 mg",
        "Magnesium Citrate 400 mg", "Cranberry Powder 500 mg",
    ], None),
    ("kidney-care", "KC-39", "Each Tablet Contains", [
        "Cranberry Extract 200 mg", "Blueberry Extract 100 mg",
        "Pomegranate Extract 100 mg", "Grape Seed Extract 100 mg",
    ], None),
    ("kidney-care", "KC-40", "Each Hard Gelatin Capsule Contains", [
        "Cranberry Extract 250 mg", "Astragalus Extract 200 mg",
        "Green Tea Extract 100 mg",
    ], None),

    # ------------------------------------------------------------------
    # 3. HAIR, NAILS, SKIN PRODUCTS (59 formulations, Pages 29-42)
    # ------------------------------------------------------------------
    ("hair-nails-skin", "HNS-01", "Each Tablet Contains", [
        "Grape Seed Extract 50 mg", "L-Cysteine 10 mg", "Betacarotene 6 mg",
        "Vitamin C 65 mg", "Nicotinamide 14 mg", "Vitamin E 10 mg",
        "Pantothenic Acid 5 mg", "Vitamin B2 2.4 mg", "Vitamin B6 1.9 mg",
        "Vitamin B1 1.7 mg", "Folic Acid 132 mcg", "Biotin 40 mcg",
        "Vitamin D 15 mcg", "Vitamin B12 2.2 mcg", "Elemental Magnesium 75 mg",
        "Elemental Iron 15 mg", "Elemental Zinc 13.2 mg", "Elemental Copper 1.5 mg",
        "Elemental Manganese 1 mg", "Elemental Iodine 75 mcg",
        "Elemental Chromium 50 mcg", "Elemental Selenium 40 mcg",
    ], None),
    ("hair-nails-skin", "HNS-02", "Each Softgel Contains (Serving Size: 3 Quick Release Softgels)", [
        "Vitamin A (Retinyl Palmitate) 1200 mcg", "Vitamin C (Ascorbic Acid) 90 mg",
        "Vitamin D (D3 Cholecalciferol) 32.5 mg", "Vitamin E (dl-alpha Tocopheryl Acetate) 13.5 mg",
        "Thiamin (Vitamin B1 Mononitrate) 5 mg", "Riboflavin (Vitamin B2) 5 mg",
        "Niacin (Niacinamide) 25 mg", "Vitamin B6 (Pyridoxine HCl) 5 mg",
        "Folic Acid 400 mcg", "Vitamin B12 (Cyanocobalamin) 8 mcg",
        "Biotin (D-Biotin) 5000 mcg", "Pantothenic Acid 15 mg",
        "Zinc (Zinc Gluconate) 7.5 mg", "Selenium (Selenium Yeast) 12.5 mcg",
        "Organic Argan Oil (Argania spinosa Seed) 25 mg", "PABA 9 mg",
        "Horsetail Extract (Equisetum arvense) 3 mg", "Collagen Peptides (Bovine) 60 mg",
    ], None),
    ("hair-nails-skin", "HNS-03", "Each Tablet Contains", [
        "Vitamin C (L-Ascorbic Acid) 80 mg", "Alpha Lipoic Acid 200 mg",
        "L-Glutathione 200 mg", "L-Arginine HCl 100 mg",
    ], None),
    ("hair-nails-skin", "HNS-04", "Each Tablet Contains", [
        "Phyllanthus emblica L. 50 mg", "Bacopa monnieri 50 mg",
        "Bambusa arundinacea 25 mg", "Lycopene 1000 mcg", "Natural Biotin 10000 mcg",
    ], None),
    ("hair-nails-skin", "HNS-05", "Each Tablet Contains", [
        "Collagen (Veg Source) 800 mg", "Vitamin B2 (Riboflavin) 2 mg",
        "Vitamin B3 (Nicotinamide) 14 mg", "Vitamin B5 (Calcium D-Pantothenate) 5 mg",
        "Vitamin B6 (Pyridoxine HCl) 1.9 mg", "Folic Acid 176.47 mcg",
        "Vitamin D2 (Ergocalciferol) 200 IU", "Vitamin B7 (D-Biotin) 40 mcg",
        "Copper (Cupric Gluconate) 1 mg", "Chromium Chloride 20 mcg",
        "Magnesium Oxide 56.25 mg", "Selenium (Sodium Selenite) 40 mcg",
        "Glycine 12 mg", "L-Proline 10 mg", "L-Glutathione 2 mg",
        "Pippali (Piper longum) Std. 10% 15 mg",
    ], None),
    ("hair-nails-skin", "HNS-06", "Each Hard Gelatin Capsule Contains (Serving Size: 2 Capsules)", [
        "Biotin 30 mcg", "Pisum sativum L. 50 mg", "Beta Sitosterol 100 mg",
        "Sesbania grandiflora 100 mg", "N-Acetyl L-Cysteine 50 mg",
        "DL-Methionine 50 mg", "Calcium Pantothenate 5 mg", "Magnesium 45 mg",
        "Vitamin C 40 mg", "Zinc 12 mg", "Grape Seed Extract 25 mg",
        "Vitamin E 10 mg", "Iron 17 mg", "Pumpkin Seed Extract 20 mg",
        "Vitamin B6 2 mg", "Vitamin B1 1.4 mg", "Vitamin B2 1.6 mg",
        "Vitamin B3 5 mg", "Vitamin B12 1 mcg",
    ], None),
    ("hair-nails-skin", "HNS-07", "Each Tablet Contains", [
        "Biotin 5000 mcg", "Vitamin C 100 mg", "Vitamin E 15 mg",
        "Vitamin A 800 mcg", "Zinc (as Zinc Gluconate) 12 mg",
        "Copper 1 mg", "Selenium 40 mcg", "Hydrolyzed Collagen 100 mg",
    ], None),
    ("hair-nails-skin", "HNS-08", "Each Tablet Contains", [
        "Biotin 10000 mcg", "L-Cysteine 100 mg", "MSM 250 mg",
        "Zinc 15 mg", "Iron 10 mg", "Vitamin B12 2 mcg",
    ], None),
    ("hair-nails-skin", "HNS-09", "Each Hard Gelatin Capsule Contains", [
        "Hydrolyzed Marine Collagen 300 mg", "Biotin 5000 mcg",
        "Vitamin C 90 mg", "Zinc 10 mg", "Copper 1 mg", "Grape Seed Extract 50 mg",
    ], None),
    ("hair-nails-skin", "HNS-10", "Each Hard Gelatin Capsule Contains", [
        "L-Glutathione 250 mg", "Vitamin C 100 mg", "Alpha Lipoic Acid 50 mg",
        "Grape Seed Extract 50 mg", "Vitamin E 20 mg",
    ], None),
    ("hair-nails-skin", "HNS-11", "Each Soft Gelatin Capsule Contains", [
        "Marine Collagen 500 mg", "Hyaluronic Acid 25 mg", "Vitamin C 60 mg",
        "Biotin 2500 mcg", "Vitamin E 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-12", "Each Soft Gelatin Capsule Contains", [
        "Evening Primrose Oil 500 mg", "Flaxseed Oil 200 mg",
        "Vitamin E 10 mg", "Biotin 1000 mcg",
    ], None),
    ("hair-nails-skin", "HNS-13", "Each Hard Gelatin Capsule Contains", [
        "L-Glutathione 500 mg", "Vitamin C 100 mg",
        "Alpha Lipoic Acid 50 mg", "Selenium 100 mcg",
    ], None),
    ("hair-nails-skin", "HNS-14", "Each 10 g Sachet Contains", [
        "Hydrolyzed Marine Collagen 5000 mg", "Vitamin C 100 mg",
        "Hyaluronic Acid 50 mg", "Biotin 5000 mcg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-15", "Each 5 g Sachet Contains", [
        "Collagen Peptides 2000 mg", "Hyaluronic Acid 100 mg",
        "Vitamin C 100 mg", "Ceramide Complex 50 mg",
    ], None),
    ("hair-nails-skin", "HNS-16", "Each 5 g Sachet Contains", [
        "Keratin Peptides 500 mg", "Biotin 5000 mcg", "L-Cysteine 100 mg",
        "Zinc 10 mg", "Folic Acid 200 mcg",
    ], None),
    ("hair-nails-skin", "HNS-17", "Each Effervescent Tablet Contains", [
        "Vitamin C 500 mg", "Collagen Peptides 1000 mg",
        "Zinc 10 mg", "Biotin 2500 mcg",
    ], None),
    ("hair-nails-skin", "HNS-18", "Each Effervescent Tablet Contains", [
        "L-Glutathione 250 mg", "Vitamin C 500 mg",
        "Vitamin E 15 mg", "Hyaluronic Acid 25 mg",
    ], None),
    ("hair-nails-skin", "HNS-19", "Each Effervescent Tablet Contains", [
        "Collagen Peptides 2000 mg", "Vitamin C 500 mg",
        "Coenzyme Q10 50 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-20", "Each Hard Gelatin Capsule Contains", [
        "Hydrolyzed Collagen 300 mg", "Biotin 5000 mcg",
        "Hyaluronic Acid 50 mg", "Grape Seed Extract 100 mg", "Vitamin C 100 mg",
    ], None),
    ("hair-nails-skin", "HNS-21", "Each Tablet Contains", [
        "Biotin 5000 mcg", "Vitamin C 100 mg", "Vitamin E 15 mg",
        "Zinc 15 mg", "Copper 1 mg", "MSM 200 mg", "Collagen 150 mg",
    ], None),
    ("hair-nails-skin", "HNS-22", "Each Hard Gelatin Capsule Contains", [
        "Keratin 250 mg", "Biotin 5000 mcg", "L-Methionine 50 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-23", "Each Tablet Contains", [
        "Biotin 10000 mcg", "Iron 17 mg", "Zinc 12 mg",
        "Folic Acid 400 mcg", "Vitamin D3 400 IU",
    ], None),
    ("hair-nails-skin", "HNS-24", "Each Hard Gelatin Capsule Contains", [
        "Astaxanthin 4 mg", "Vitamin C 100 mg", "Vitamin E 15 mg", "Coenzyme Q10 50 mg",
    ], None),
    ("hair-nails-skin", "HNS-25", "Each Tablet Contains", [
        "Collagen Peptides 500 mg", "Ceramide 50 mg",
        "Vitamin C 100 mg", "Hyaluronic Acid 25 mg",
    ], None),
    ("hair-nails-skin", "HNS-26", "Each Soft Gelatin Capsule Contains", [
        "Fish Oil (Omega-3) 500 mg", "Vitamin E 10 mg",
        "Biotin 1000 mcg", "Astaxanthin 4 mg",
    ], None),
    ("hair-nails-skin", "HNS-27", "Each Tablet Contains", [
        "Biotin 10000 mcg", "Hydrolyzed Collagen 200 mg", "Vitamin C 100 mg",
        "Zinc (as Zinc Gluconate) 12 mg", "Vitamin E 15 mg",
    ], None),
    ("hair-nails-skin", "HNS-28", "Each Tablet Contains", [
        "Marine Collagen Peptides 250 mg", "Marine Elastin 50 mg",
        "Vitamin C 100 mg", "Hyaluronic Acid 30 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-29", "Each Tablet Contains", [
        "L-Cysteine 100 mg", "L-Methionine 100 mg", "L-Lysine 50 mg",
        "Biotin 3000 mcg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-30", "Each Tablet Contains", [
        "Resveratrol 100 mg", "Coenzyme Q10 50 mg",
        "Vitamin C 100 mg", "Grape Seed Extract 100 mg",
    ], None),
    ("hair-nails-skin", "HNS-31", "Each Effervescent Tablet Contains", [
        "Vitamin C 1000 mg", "L-Glutathione 250 mg", "Niacinamide 20 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-32", "Each Hard Gelatin Capsule Contains", [
        "Saw Palmetto Extract 160 mg", "Pumpkin Seed Extract 200 mg",
        "Biotin 5000 mcg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-33", "Each 5 g Sachet Contains", [
        "Keratin Peptides 1000 mg", "Collagen Peptides 1500 mg",
        "Biotin 5000 mcg", "Vitamin C 100 mg",
    ], None),
    ("hair-nails-skin", "HNS-34", "Each Tablet Contains", [
        "Iron 17 mg", "Zinc 15 mg", "Selenium 40 mcg",
        "Biotin 3000 mcg", "Folic Acid 400 mcg",
    ], None),
    ("hair-nails-skin", "HNS-35", "Each Hard Gelatin Capsule Contains", [
        "Activated Charcoal 100 mg", "Milk Thistle Extract 150 mg",
        "Vitamin C 100 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-36", "Each Hard Gelatin Capsule Contains", [
        "Bamboo Extract 200 mg", "Biotin 5000 mcg", "L-Cysteine 100 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-37", "Each Tablet Contains", [
        "Aloe Vera Extract 100 mg", "Turmeric Extract 100 mg",
        "Neem Extract 50 mg", "Vitamin C 100 mg",
    ], None),
    ("hair-nails-skin", "HNS-38", "Each Soft Gelatin Capsule Contains", [
        "Fish Oil (Omega-3) 500 mg", "Astaxanthin 6 mg",
        "Vitamin E 10 mg", "Coenzyme Q-10 30 mg",
    ], None),
    ("hair-nails-skin", "HNS-39", "Each 5 g Sachet Contains", [
        "Collagen Peptides 4000 mg", "Vitamin C 500 mg",
        "Vitamin E 15 mg", "Biotin 5000 mcg",
    ], None),
    ("hair-nails-skin", "HNS-40", "Each Hard Gelatin Capsule Contains", [
        "Hydrolyzed Collagen 300 mg", "Keratin 200 mg",
        "L-Methionine 50 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-41", "Each Tablet Contains", [
        "L-Glutathione 250 mg", "Vitamin C (L-Ascorbic Acid) 100 mg",
        "Niacinamide 20 mg", "Alpha Lipoic Acid 50 mg",
    ], None),
    ("hair-nails-skin", "HNS-42", "Each Hard Gelatin Capsule Contains", [
        "Probiotic Blend 5 Billion CFU", "Biotin 3000 mcg",
        "Vitamin C 80 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-44", "Each Tablet Contains", [
        "Marine Collagen Peptides 300 mg", "Vitamin D3 1000 IU",
        "Vitamin C 100 mg", "Zinc 10 mg", "Biotin 3000 mcg",
    ], None),
    ("hair-nails-skin", "HNS-45", "Each Tablet Contains", [
        "Hydrolyzed Collagen 300 mg", "Vitamin C 100 mg",
        "Vitamin D3 1000 IU", "Zinc 10 mg", "Biotin 3000 mcg",
    ], None),
    ("hair-nails-skin", "HNS-46", "Each Hard Gelatin Capsule Contains", [
        "Hyaluronic Acid 120 mg", "Vitamin C 80 mg", "Ceramide 40 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-47", "Each Hard Gelatin Capsule Contains", [
        "Pomegranate Extract 150 mg", "Green Tea Extract 100 mg",
        "Grape Seed Extract 100 mg", "Vitamin C 100 mg",
    ], None),
    ("hair-nails-skin", "HNS-48", "Each Soft Gelatin Capsule Contains", [
        "Evening Primrose Oil 500 mg", "Vitamin E 15 mg",
        "Hyaluronic Acid 30 mg", "Biotin 2000 mcg",
    ], None),
    ("hair-nails-skin", "HNS-49", "Each Soft Gelatin Capsule Contains", [
        "Marine Collagen 400 mg", "Astaxanthin 6 mg",
        "Vitamin E 15 mg", "Coenzyme Q10 30 mg",
    ], None),
    ("hair-nails-skin", "HNS-50", "Each 10 g Sachet Contains", [
        "Hydrolyzed Collagen Peptides 6000 mg", "Vitamin C 200 mg",
        "Zinc 10 mg", "Biotin 5000 mcg",
    ], None),
    ("hair-nails-skin", "HNS-51", "Each 5 g Sachet Contains", [
        "Collagen Peptides 1500 mg", "Vitamin C 200 mg",
        "Zinc 10 mg", "Magnesium 100 mg",
    ], None),
    ("hair-nails-skin", "HNS-52", "Each 5 g Sachet Contains", [
        "L-Cysteine 250 mg", "L-Methionine 200 mg",
        "Keratin 500 mg", "Biotin 5000 mcg",
    ], None),
    ("hair-nails-skin", "HNS-53", "Each Hard Gelatin Capsule Contains", [
        "Iron 17 mg", "Zinc 10 mg", "Vitamin B12 2 mcg",
        "Biotin 3000 mcg", "Folic Acid 400 mcg",
    ], None),
    ("hair-nails-skin", "HNS-54", "Each Effervescent Tablet Contains", [
        "Vitamin C 750 mg", "Niacin 20 mg", "Vitamin E 15 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-55", "Each Effervescent Tablet Contains", [
        "Vitamin C 1000 mg", "Collagen Peptides 1500 mg",
        "Hyaluronic Acid 50 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-56", "Each Hard Gelatin Capsule Contains", [
        "Milk Thistle Extract 200 mg", "Turmeric Extract 150 mg",
        "Vitamin C 100 mg", "Zinc 10 mg",
    ], None),
    ("hair-nails-skin", "HNS-57", "Each Hard Gelatin Capsule Contains", [
        "Pumpkin Seed Extract 300 mg", "Biotin 5000 mcg",
        "Zinc 12 mg", "Vitamin B6 2 mg",
    ], None),
    ("hair-nails-skin", "HNS-58", "Each Tablet Contains", [
        "Zinc 15 mg", "Vitamin C 100 mg", "Neem Extract 100 mg", "Turmeric Extract 100 mg",
    ], None),
    ("hair-nails-skin", "HNS-59", "Each Tablet Contains", [
        "Collagen Peptides 400 mg", "Pomegranate Extract 150 mg",
        "Vitamin C 100 mg", "Hyaluronic Acid 25 mg",
    ], None),
    ("hair-nails-skin", "HNS-60", "Each Soft Gelatin Capsule Contains", [
        "Fish Oil 500 mg", "Vitamin E 15 mg", "Biotin 1000 mcg", "Selenium 40 mcg",
    ], None),

    # ------------------------------------------------------------------
    # 4. UTI SUPPORT (25 formulations, Pages 43-47)
    # ------------------------------------------------------------------
    ("uti-support", "UTI-01", "Each Hard Gelatin Capsule Contains", [
        "Cranberry Extract (Std. 25% PAC) 300 mg", "D-Mannose 300 mg",
        "Vitamin C 100 mg", "Zinc 10 mg",
    ], None),
    ("uti-support", "UTI-02", "Each 5 g Sachet Contains", [
        "D-Mannose 2000 mg", "Cranberry Powder 500 mg",
        "Potassium Citrate 500 mg", "Vitamin C 100 mg",
    ], None),
    ("uti-support", "UTI-03", "Each Hard Gelatin Capsule Contains", [
        "D-Mannose 500 mg", "Cranberry Extract 250 mg",
        "Uva Ursi Extract 150 mg", "Parsley Extract 100 mg",
    ], None),
    ("uti-support", "UTI-04", "Each Hard Gelatin Capsule Contains", [
        "Probiotic Blend (Lactobacillus spp.) 5 Billion CFU", "D-Mannose 300 mg",
        "Cranberry Extract 200 mg", "Vitamin C 80 mg",
    ], None),
    ("uti-support", "UTI-05", "Each Effervescent Tablet Contains", [
        "D-Mannose 1000 mg", "Vitamin C 500 mg",
        "Sodium Bicarbonate 300 mg", "Potassium Bicarbonate 200 mg",
    ], None),
    ("uti-support", "UTI-06", "Each Soft Gelatin Capsule Contains", [
        "Cranberry Oil 500 mg", "Vitamin E 10 mg",
    ], None),
    ("uti-support", "UTI-07", "Each Tablet Contains", [
        "Cranberry Extract 300 mg", "D-Mannose 300 mg",
        "Vitamin C 100 mg", "Selenium 40 mcg",
    ], None),
    ("uti-support", "UTI-08", "Each 5 g Sachet Contains", [
        "D-Mannose 3000 mg", "Cranberry Extract 500 mg",
        "Vitamin C 200 mg", "Zinc 10 mg",
    ], None),
    ("uti-support", "UTI-09", "Each Hard Gelatin Capsule Contains", [
        "D-Mannose 500 mg", "Cranberry Extract 250 mg",
        "Probiotic Blend 5 Billion CFU", "Vitamin B Complex q.s.",
    ], None),
    ("uti-support", "UTI-10", "Each 5 g Sachet Contains", [
        "Potassium Citrate 1500 mg", "Sodium Citrate 1000 mg", "Vitamin C 100 mg",
    ], None),
    ("uti-support", "UTI-11", "Each Hard Gelatin Capsule Contains", [
        "Cranberry Extract 200 mg", "Grape Seed Extract 100 mg",
        "Vitamin C 100 mg", "Vitamin E 15 mg",
    ], None),
    ("uti-support", "UTI-12", "Each Effervescent Tablet Contains", [
        "D-Mannose 1500 mg", "Vitamin C 500 mg", "Zinc 10 mg",
    ], None),
    ("uti-support", "UTI-14", "Each Tablet Contains", [
        "Parsley Extract 200 mg", "Dandelion Extract 150 mg",
        "Juniper Berry Extract 100 mg", "Cranberry Extract 200 mg",
    ], None),
    ("uti-support", "UTI-15", "Each Hard Gelatin Capsule Contains", [
        "D-Mannose 500 mg", "Cranberry Extract 250 mg",
        "Uva Ursi Extract 150 mg", "Probiotic Blend 5 Billion CFU", "Vitamin C 100 mg",
    ], None),
    ("uti-support", "UTI-16", "Each Hard Gelatin Capsule Contains", [
        "Cranberry Extract (36% PAC) 250 mg", "D-Mannose 400 mg",
        "Hibiscus Extract 100 mg", "Vitamin C 100 mg",
    ], None),
    ("uti-support", "UTI-17", "Each 5 g Sachet Contains", [
        "D-Mannose 2500 mg", "Sodium Citrate 1000 mg",
        "Potassium Citrate 500 mg", "Magnesium Citrate 200 mg",
    ], None),
    ("uti-support", "UTI-18", "Each Hard Gelatin Capsule Contains", [
        "Lactobacillus rhamnosus 2 Billion CFU", "Lactobacillus reuteri 2 Billion CFU",
        "D-Mannose 300 mg", "Cranberry Extract 200 mg",
    ], None),
    ("uti-support", "UTI-19", "Each Effervescent Tablet Contains", [
        "Potassium Bicarbonate 1000 mg", "Sodium Bicarbonate 800 mg", "Vitamin C 250 mg",
    ], None),
    ("uti-support", "UTI-20", "Each Hard Gelatin Capsule Contains", [
        "Cranberry Extract 200 mg", "Blueberry Extract 100 mg",
        "Bilberry Extract 100 mg", "Vitamin C 100 mg",
    ], None),
    ("uti-support", "UTI-21", "Each 5 g Sachet Contains", [
        "D-Mannose 3000 mg", "Hibiscus Extract 300 mg",
        "Lemon Extract 500 mg", "Vitamin C 150 mg",
    ], None),
    ("uti-support", "UTI-22", "Each Tablet Contains", [
        "D-Mannose 500 mg", "Cranberry Extract 300 mg",
        "Zinc 10 mg", "Vitamin B6 2 mg",
    ], None),
    ("uti-support", "UTI-23", "Each 5 g Sachet Contains", [
        "Sodium Chloride 500 mg", "Potassium Chloride 300 mg",
        "D-Mannose 1500 mg", "Glucose 2000 mg",
    ], None),
    ("uti-support", "UTI-24", "Each Soft Gelatin Capsule Contains", [
        "Cranberry Seed Oil 400 mg", "Pumpkin Seed Oil 200 mg", "Vitamin E 10 mg",
    ], None),
    ("uti-support", "UTI-25", "Each Hard Gelatin Capsule Contains", [
        "D-Mannose 500 mg", "Cranberry Extract 200 mg",
        "N-Acetyl Cysteine (NAC) 100 mg", "Vitamin C 100 mg",
    ], None),
    ("uti-support", "UTI-26", "Each Effervescent Tablet Contains", [
        "D-Mannose 1200 mg", "Sodium Citrate 800 mg", "Vitamin C 300 mg",
    ], None),
    # ------------------------------------------------------------------
    # 5. PREGNANCY & WOMEN'S WELLNESS (37 formulations, Pages 48-55)
    # ------------------------------------------------------------------
    ("pregnancy-womens-wellness", "PWW-01", "Each Tablet Contains", [
        "Folic Acid 600 mcg", "Iron (Ferrous Fumarate) 27 mg", "Calcium 250 mg",
        "Vitamin D3 1000 IU", "Iodine 150 mcg", "Vitamin B12 2.6 mcg", "Zinc 12 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-02", "Each Soft Gelatin Capsule Contains", [
        "DHA 300 mg", "EPA 100 mg", "Vitamin E 10 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-03", "Each Hard Gelatin Capsule Contains", [
        "Iron 30 mg", "Vitamin C 100 mg", "Folic Acid 400 mcg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-04", "Each Tablet Contains", [
        "Calcium Carbonate 500 mg", "Magnesium 100 mg", "Vitamin D3 1000 IU", "Zinc 5 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-05", "Each Hard Gelatin Capsule Contains", [
        "Myo-Inositol 500 mg", "D-Chiro Inositol 25 mg",
        "Folic Acid 400 mcg", "Vitamin D3 1000 IU",
    ], None),
    ("pregnancy-womens-wellness", "PWW-06", "Each Tablet Contains", [
        "Folic Acid 600 mcg", "Iron (Ferrous Bisglycinate) 27 mg", "Calcium 200 mg",
        "Vitamin D3 1000 IU", "Iodine 150 mcg", "Vitamin B12 2.6 mcg",
        "Zinc 12 mg", "Selenium 40 mcg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-07", "Each Soft Gelatin Capsule Contains", [
        "DHA 300 mg", "EPA 100 mg", "Choline Bitartrate 100 mg", "Vitamin E 10 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-08", "Each Hard Gelatin Capsule Contains", [
        "Iron (Ferrous Bisglycinate) 25 mg", "Vitamin C 80 mg",
        "Folic Acid 400 mcg", "Vitamin B12 2 mcg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-09", "Each Soft Gelatin Capsule Contains", [
        "Fish Oil 1200 mg", "DHA 400 mg", "EPA 200 mg", "Vitamin E 10 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-10", "Each 5 g Sachet Contains", [
        "Sodium 300 mg", "Potassium 200 mg", "Magnesium 100 mg",
        "Vitamin C 100 mg", "Glucose 2000 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-11", "Each Hard Gelatin Capsule Contains", [
        "Vitamin C 100 mg", "Vitamin E 15 mg", "Beta-Carotene 5 mg", "Zinc 10 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-12", "Each Tablet Contains", [
        "Iron 20 mg", "Calcium 500 mg", "Vitamin D3 1000 IU",
        "Vitamin B Complex q.s.", "Zinc 10 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-13", "Each Hard Gelatin Capsule Contains", [
        "Shatavari Extract 300 mg", "Fenugreek Extract 300 mg",
        "Fennel Extract 100 mg", "Calcium 100 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-14", "Each Soft Gelatin Capsule Contains", [
        "Fish Oil 1200 mg", "DHA 400 mg", "EPA 200 mg", "Vitamin E 10 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-15", "Each Tablet Contains", [
        "Vitamin A 800 mcg", "Vitamin C 100 mg", "Vitamin D3 1000 IU",
        "Vitamin B Complex q.s.", "Iron 18 mg", "Zinc 10 mg", "Biotin 30 mcg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-18", "Each Tablet Contains", [
        "Calcium 500 mg", "Magnesium 100 mg", "Vitamin D3 1000 IU", "Vitamin K2-7 55 mcg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-19", "Each Hard Gelatin Capsule Contains", [
        "Coenzyme Q10 50 mg", "Vitamin E 15 mg", "Vitamin C 100 mg", "Selenium 40 mcg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-20", "Each Tablet Contains", [
        "Ginseng Extract 100 mg", "Iron 10 mg", "Vitamin B Complex q.s.", "Magnesium 100 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-21", "Each Effervescent Tablet Contains", [
        "Sodium 300 mg", "Potassium 200 mg", "Magnesium 100 mg", "Vitamin C 100 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-22", "Each Hard Gelatin Capsule Contains", [
        "L-Methylfolate 400 mcg", "Methylcobalamin 2.5 mcg",
        "Pyridoxal-5-Phosphate (Vitamin B6) 2 mg", "Vitamin D3 1000 IU",
    ], None),
    ("pregnancy-womens-wellness", "PWW-23", "Each 5 g Sachet Contains", [
        "Choline Bitartrate 500 mg", "DHA Powder 200 mg",
        "Vitamin B12 2 mcg", "Folic Acid 400 mcg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-24", "Each 20 g Sachet Contains", [
        "Whey Protein Isolate 15 g", "Calcium 250 mg", "Iron 10 mg", "Vitamin D3 400 IU",
    ], None),
    ("pregnancy-womens-wellness", "PWW-25", "Each Hard Gelatin Capsule Contains", [
        "Ginger Extract 100 mg", "Vitamin B6 2 mg", "Peppermint Oil 50 mg", "Fennel Extract 50 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-26", "Each Tablet Contains", [
        "Vitamin C 120 mg", "Zinc 10 mg", "Vitamin D3 1000 IU", "Selenium 40 mcg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-27", "Each 5 g Sachet Contains", [
        "Psyllium Husk 3000 mg", "Inulin 1000 mg", "FOS 500 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-28", "Each Effervescent Tablet Contains", [
        "Sodium 250 mg", "Potassium 200 mg", "Magnesium 100 mg", "Vitamin B Complex q.s.",
    ], None),
    ("pregnancy-womens-wellness", "PWW-29", "Each 10 g Sachet Contains", [
        "Collagen Peptides 5000 mg", "Vitamin C 100 mg", "Biotin 5000 mcg", "Zinc 10 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-30", "Each Hard Gelatin Capsule Contains", [
        "Calcium Citrate 300 mg", "Vitamin D3 1000 IU",
        "Vitamin K2-7 55 mcg", "Magnesium 100 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-31", "Each Tablet Contains", [
        "Iron 20 mg", "Vitamin B Complex q.s.", "Coenzyme Q10 50 mg", "Magnesium 100 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-32", "Each Hard Gelatin Capsule Contains", [
        "Probiotic Blend 5 Billion CFU", "Prebiotic (FOS) 100 mg", "Zinc 10 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-33", "Each Hard Gelatin Capsule Contains", [
        "Glutathione 250 mg", "Vitamin C 100 mg", "Vitamin E 15 mg", "Biotin 30 mcg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-34", "Each Tablet Contains", [
        "Biotin 5000 mcg", "Zinc 10 mg", "Iron 10 mg", "Vitamin D3 1000 IU",
    ], None),
    ("pregnancy-womens-wellness", "PWW-35", "Each Hard Gelatin Capsule Contains", [
        "Ashwagandha Extract 300 mg", "Magnesium 100 mg", "Vitamin B6 2 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-36", "Each 5 g Sachet Contains", [
        "Green Tea Extract 200 mg", "Spirulina 1000 mg",
        "Wheatgrass 1000 mg", "Vitamin C 100 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-37", "Each Hard Gelatin Capsule Contains", [
        "Calcium 250 mg", "Vitamin D3 1000 IU", "Collagen Type II 40 mg", "Magnesium 100 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-38", "Each Soft Gelatin Capsule Contains", [
        "Omega-3 (Fish Oil) 1000 mg", "Coenzyme Q10 50 mg", "Vitamin E 10 mg",
    ], None),
    ("pregnancy-womens-wellness", "PWW-39", "Each 5 g Sachet Contains", [
        "Electrolyte Blend q.s.", "Coconut Water Powder 1000 mg", "Vitamin C 100 mg",
    ], None),

    # ------------------------------------------------------------------
    # 6. REPRODUCTIVE WELLNESS SUPPORT (31 formulations, Pages 56-61)
    # ------------------------------------------------------------------
    ("reproductive-wellness", "RWS-01", "Each Hard Gelatin Capsule Contains", [
        "Myo-Inositol 500 mg", "D-Chiro Inositol 25 mg",
        "Folic Acid 400 mcg", "Vitamin D3 1000 IU",
    ], None),
    ("reproductive-wellness", "RWS-02", "Each 5 g Sachet Contains", [
        "Myo-Inositol 2000 mg", "D-Chiro Inositol 50 mg",
        "N-Acetyl Cysteine (NAC) 300 mg", "Chromium Picolinate 200 mcg",
    ], None),
    ("reproductive-wellness", "RWS-03", "Each Hard Gelatin Capsule Contains", [
        "Vitex (Chasteberry) Extract 200 mg", "Ashwagandha Extract 150 mg",
        "Vitamin B6 2 mg", "Magnesium 100 mg",
    ], None),
    ("reproductive-wellness", "RWS-04", "Each Hard Gelatin Capsule Contains", [
        "Maca Root Extract 300 mg", "Tribulus Terrestris 250 mg",
        "Ginseng Extract 100 mg", "Zinc 10 mg",
    ], None),
    ("reproductive-wellness", "RWS-05", "Each Hard Gelatin Capsule Contains", [
        "Lactobacillus rhamnosus 2 Billion CFU", "Lactobacillus reuteri 2 Billion CFU",
        "Cranberry Extract 200 mg", "Vitamin C 100 mg",
    ], None),
    ("reproductive-wellness", "RWS-06", "Each Hard Gelatin Capsule Contains", [
        "L-Carnitine 500 mg", "Coenzyme Q10 50 mg", "Zinc 15 mg", "Selenium 40 mcg",
    ], None),
    ("reproductive-wellness", "RWS-07", "Each Hard Gelatin Capsule Contains", [
        "Ashwagandha Extract 300 mg", "Fenugreek Extract 300 mg",
        "Zinc 10 mg", "Vitamin D3 1000 IU",
    ], None),
    ("reproductive-wellness", "RWS-08", "Each Soft Gelatin Capsule Contains", [
        "Omega-3 1000 mg", "Coenzyme Q10 100 mg", "Vitamin E 15 mg",
    ], None),
    ("reproductive-wellness", "RWS-09", "Each 5 g Sachet Contains", [
        "L-Arginine 2000 mg", "L-Carnitine 1000 mg", "Zinc 10 mg", "Vitamin C 100 mg",
    ], None),
    ("reproductive-wellness", "RWS-10", "Each Tablet Contains", [
        "Tribulus Terrestris 500 mg", "Maca Root Extract 300 mg",
        "Ginseng Extract 100 mg", "Zinc 10 mg",
    ], None),
    ("reproductive-wellness", "RWS-11", "Each Hard Gelatin Capsule Contains", [
        "Coenzyme Q10 100 mg", "Zinc 10 mg", "Selenium 40 mcg", "Vitamin E 15 mg",
    ], None),
    ("reproductive-wellness", "RWS-12", "Each Hard Gelatin Capsule Contains", [
        "Vitamin C 100 mg", "Vitamin E 15 mg", "Beta-Carotene 5 mg", "Selenium 40 mcg",
    ], None),
    ("reproductive-wellness", "RWS-13", "Each Hard Gelatin Capsule Contains", [
        "Milk Thistle Extract 200 mg", "NAC 150 mg", "Turmeric Extract 100 mg",
    ], None),
    ("reproductive-wellness", "RWS-14", "Each Effervescent Tablet Contains", [
        "Magnesium 100 mg", "Vitamin B6 2 mg", "Zinc 10 mg", "Vitamin D3 1000 IU",
    ], None),
    ("reproductive-wellness", "RWS-15", "Each Hard Gelatin Capsule Contains", [
        "Ginseng Extract 150 mg", "Coenzyme Q10 50 mg", "Vitamin B Complex q.s.",
    ], None),
    ("reproductive-wellness", "RWS-16", "Each Hard Gelatin Capsule Contains", [
        "Alpha Lipoic Acid 100 mg", "Myo-Inositol 400 mg",
        "Coenzyme Q10 50 mg", "Vitamin E 15 mg",
    ], None),
    ("reproductive-wellness", "RWS-17", "Each Hard Gelatin Capsule Contains", [
        "Cinnamon Extract 200 mg", "Gymnema Sylvestre Extract 150 mg",
        "Fenugreek Extract 200 mg", "Chromium Picolinate 200 mcg",
    ], None),
    ("reproductive-wellness", "RWS-18", "Each 5 g Sachet Contains", [
        "Myo-Inositol 2000 mg", "Magnesium 150 mg", "Vitamin B6 2 mg", "Vitamin D3 1000 IU",
    ], None),
    ("reproductive-wellness", "RWS-19", "Each Hard Gelatin Capsule Contains", [
        "Astaxanthin 4 mg", "Coenzyme Q10 100 mg", "Vitamin C 100 mg", "Zinc 10 mg",
    ], None),
    ("reproductive-wellness", "RWS-20", "Each Hard Gelatin Capsule Contains", [
        "L-Carnitine Tartrate 500 mg", "Acetyl-L-Carnitine 250 mg",
        "Coenzyme Q10 100 mg", "Zinc 15 mg",
    ], None),
    ("reproductive-wellness", "RWS-21", "Each Soft Gelatin Capsule Contains", [
        "Lycopene 10 mg", "Vitamin E 15 mg", "Selenium 40 mcg", "Omega-3 500 mg",
    ], None),
    ("reproductive-wellness", "RWS-22", "Each 5 g Sachet Contains", [
        "L-Arginine 2000 mg", "Citrulline Malate 1000 mg", "Zinc 10 mg", "Vitamin B6 2 mg",
    ], None),
    ("reproductive-wellness", "RWS-23", "Each Hard Gelatin Capsule Contains", [
        "Safed Musli Extract 300 mg", "Gokshura Extract 300 mg",
        "Ashwagandha Extract 200 mg", "Zinc 10 mg",
    ], None),
    ("reproductive-wellness", "RWS-24", "Each Hard Gelatin Capsule Contains", [
        "Saw Palmetto Extract 320 mg", "Beta-Sitosterol 100 mg",
        "Zinc 10 mg", "Selenium 40 mcg",
    ], None),
    ("reproductive-wellness", "RWS-25", "Each 5 g Sachet Contains", [
        "Coenzyme Q10 100 mg", "L-Carnitine 500 mg", "Vitamin C 200 mg", "Vitamin E 15 mg",
    ], None),
    ("reproductive-wellness", "RWS-26", "Each Hard Gelatin Capsule Contains", [
        "Zinc 15 mg", "Selenium 55 mcg", "Iodine 150 mcg", "Vitamin D3 1000 IU",
    ], None),
    ("reproductive-wellness", "RWS-27", "Each Effervescent Tablet Contains", [
        "Vitamin C 500 mg", "Zinc 10 mg", "Magnesium 100 mg", "Vitamin B Complex q.s.",
    ], None),
    ("reproductive-wellness", "RWS-28", "Each Hard Gelatin Capsule Contains", [
        "Rhodiola Rosea Extract 150 mg", "Ashwagandha Extract 300 mg", "Ginseng Extract 100 mg",
    ], None),
    ("reproductive-wellness", "RWS-29", "Each Hard Gelatin Capsule Contains", [
        "Resveratrol 100 mg", "Coenzyme Q10 100 mg",
        "Alpha Lipoic Acid 100 mg", "Vitamin E 15 mg",
    ], None),
    ("reproductive-wellness", "RWS-30", "Each Hard Gelatin Capsule Contains", [
        "Nicotinamide Riboside (NR) 300 mg", "Coenzyme Q10 (Ubiquinol) 100 mg",
        "PQQ (Pyrroloquinoline Quinone) 10 mg", "Zinc 10 mg", "Selenium 40 mcg",
    ], None),
    ("reproductive-wellness", "RWS-31", "Each Hard Gelatin Capsule Contains", [
        "Lactobacillus crispatus 2 Billion CFU", "Lactobacillus gasseri 2 Billion CFU",
        "Lactobacillus jensenii 1 Billion CFU", "Prebiotic (GOS) 100 mg",
        "D-Mannose 250 mg", "Vitamin D3 1000 IU",
    ], None),

    # ------------------------------------------------------------------
    # 7. SLEEP SUPPORT (28 formulations, Pages 62-66)
    # ------------------------------------------------------------------
    ("sleep-support", "SS-01", "Each Hard Gelatin Capsule Contains", [
        "Melatonin 3 mg", "Collagen Peptides 200 mg", "Magnesium 100 mg", "Vitamin B6 2 mg",
    ], None),
    ("sleep-support", "SS-02", "Each Hard Gelatin Capsule Contains", [
        "Ashwagandha Extract 300 mg", "Valerian Root Extract 200 mg", "Passionflower Extract 100 mg",
    ], None),
    ("sleep-support", "SS-03", "Each 5 g Sachet Contains", [
        "L-Theanine 200 mg", "GABA 150 mg", "Magnesium 100 mg", "Chamomile Extract 100 mg",
    ], None),
    ("sleep-support", "SS-04", "Each Effervescent Tablet Contains", [
        "Melatonin 5 mg", "Magnesium 100 mg", "Vitamin B6 2 mg",
    ], None),
    ("sleep-support", "SS-05", "Each Hard Gelatin Capsule Contains", [
        "L-Theanine 200 mg", "Ashwagandha Extract 300 mg", "Magnesium 100 mg",
    ], None),
    ("sleep-support", "SS-06", "Each Soft Gelatin Capsule Contains", [
        "Melatonin 3 mg", "Valerian Oil 100 mg", "Lavender Oil 50 mg",
    ], None),
    ("sleep-support", "SS-07", "Each Tablet Contains", [
        "Magnesium 150 mg", "Zinc 10 mg", "Vitamin B6 2 mg",
    ], None),
    ("sleep-support", "SS-08", "Each Hard Gelatin Capsule Contains", [
        "Melatonin 2 mg", "5-HTP 100 mg", "Vitamin B6 2 mg",
    ], None),
    ("sleep-support", "SS-09", "Each Tablet Contains", [
        "Chamomile Extract 200 mg", "Lemon Balm Extract 150 mg", "Passionflower Extract 100 mg",
    ], None),
    ("sleep-support", "SS-10", "Each 5 g Sachet Contains", [
        "Collagen Peptides 3000 mg", "Magnesium 100 mg", "Glycine 500 mg",
    ], None),
    ("sleep-support", "SS-11", "Each Hard Gelatin Capsule Contains", [
        "L-Theanine 200 mg", "GABA 100 mg", "Rhodiola Extract 100 mg",
    ], None),
    ("sleep-support", "SS-12", "Each Tablet Contains", [
        "Melatonin 1 mg", "Magnesium 50 mg",
    ], None),
    ("sleep-support", "SS-13", "Each Hard Gelatin Capsule Contains", [
        "Milk Thistle Extract 150 mg", "Magnesium 100 mg", "L-Theanine 100 mg",
    ], None),
    ("sleep-support", "SS-14", "Each Effervescent Tablet Contains", [
        "Magnesium 150 mg", "L-Theanine 200 mg", "Vitamin B6 2 mg",
    ], None),
    ("sleep-support", "SS-15", "Each 5 g Sachet Contains", [
        "Glycine 3000 mg", "Magnesium (Glycinate) 100 mg", "L-Theanine 100 mg",
    ], None),
    ("sleep-support", "SS-16", "Each Hard Gelatin Capsule Contains", [
        "Probiotic Blend 5 Billion CFU", "L-Theanine 150 mg", "Magnesium 100 mg",
    ], None),
    ("sleep-support", "SS-17", "Each Hard Gelatin Capsule Contains", [
        "Phosphatidylserine 100 mg", "Ashwagandha Extract 300 mg", "Magnesium 100 mg",
    ], None),
    ("sleep-support", "SS-18", "Each 20 g Sachet Contains", [
        "Casein Protein 15 g", "Glycine 2000 mg", "Magnesium 100 mg",
    ], None),
    ("sleep-support", "SS-19", "Each Soft Gelatin Capsule Contains", [
        "Melatonin 3 mg", "DHA 200 mg", "Vitamin E 10 mg",
    ], None),
    ("sleep-support", "SS-20", "Each Soft Gelatin Capsule Contains", [
        "Lavender Oil 80 mg", "Chamomile Oil 80 mg", "Lemon Balm Oil 50 mg",
    ], None),
    ("sleep-support", "SS-21", "Each 5 g Sachet Contains", [
        "Magnesium 150 mg", "Potassium 200 mg", "Sodium 100 mg", "L-Theanine 100 mg",
    ], None),
    ("sleep-support", "SS-22", "Each Hard Gelatin Capsule Contains", [
        "Rhodiola Extract 150 mg", "Ashwagandha Extract 300 mg", "Holy Basil Extract 150 mg",
    ], None),
    ("sleep-support", "SS-23", "Each 10 g Sachet Contains", [
        "Collagen Peptides 5000 mg", "Glycine 2000 mg", "Vitamin C 100 mg",
    ], None),
    ("sleep-support", "SS-24", "Each Tablet Contains", [
        "L-Theanine 200 mg", "Magnesium 100 mg", "GABA 150 mg",
    ], None),
    ("sleep-support", "SS-25", "Each Hard Gelatin Capsule Contains", [
        "5-HTP 100 mg", "L-Theanine 200 mg", "Vitamin B6 2 mg",
    ], None),
    ("sleep-support", "SS-26", "Each Effervescent Tablet Contains", [
        "Magnesium 150 mg", "Vitamin C 500 mg", "Zinc 10 mg",
    ], None),
    ("sleep-support", "SS-27", "Each Hard Gelatin Capsule Contains", [
        "Magnesium L-Threonate 100 mg", "L-Theanine 200 mg", "Bacopa Extract 150 mg",
    ], None),
    ("sleep-support", "SS-28", "Each Hard Gelatin Capsule Contains", [
        "GABA 200 mg", "L-Theanine 200 mg", "Magnesium 100 mg", "Passionflower Extract 100 mg",
    ], None),

    # ------------------------------------------------------------------
    # 8. VITAMINS & DIETARY SUPPLEMENTS (45 formulations, Pages 67-75)
    # ------------------------------------------------------------------
    ("vitamins-dietary-supplements", "VDS-01", "Each Tablet Contains", [
        "Vitamin D3 2000 IU", "Vitamin K2-7 90 mcg", "Calcium 200 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-02", "Each Hard Gelatin Capsule Contains", [
        "Vitamin C 1000 mg", "Rosehip Extract 100 mg", "Zinc 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-03", "Each Tablet Contains", [
        "Vitamin B1 1.5 mg", "Vitamin B2 1.7 mg", "Vitamin B6 2 mg",
        "Vitamin B12 2.5 mcg", "Niacinamide 20 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-04", "Each Hard Gelatin Capsule Contains", [
        "Iron (Ferrous Bisglycinate) 25 mg", "Vitamin C 100 mg", "Folic Acid 400 mcg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-05", "Each Tablet Contains", [
        "Magnesium Glycinate 200 mg", "Vitamin B6 2 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-06", "Each Hard Gelatin Capsule Contains", [
        "Bacopa Monnieri Extract 300 mg", "Ginkgo Biloba Extract 120 mg", "Vitamin B6 2 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-07", "Each Soft Gelatin Capsule Contains", [
        "DHA 200 mg", "EPA 100 mg", "Vitamin E 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-08", "Each 5 g Sachet Contains", [
        "Taurine 500 mg", "Caffeine 75 mg", "Vitamin B Complex q.s.",
    ], None),
    ("vitamins-dietary-supplements", "VDS-09", "Each Hard Gelatin Capsule Contains", [
        "L-Carnitine 500 mg", "Green Tea Extract 200 mg", "Chromium 200 mcg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-10", "Each Hard Gelatin Capsule Contains", [
        "Glucosamine 750 mg", "Chondroitin 500 mg", "MSM 250 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-11", "Each Tablet Contains", [
        "Calcium 500 mg", "Vitamin D3 1000 IU", "Magnesium 100 mg", "Zinc 5 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-12", "Each Hard Gelatin Capsule Contains", [
        "Elderberry Extract 150 mg", "Echinacea Extract 100 mg",
        "Vitamin C 100 mg", "Zinc 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-13", "Each Hard Gelatin Capsule Contains", [
        "Vitamin C 100 mg", "Vitamin E 15 mg", "Selenium 40 mcg", "Beta-Carotene 5 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-14", "Each Hard Gelatin Capsule Contains", [
        "Probiotic Blend 10 Billion CFU", "Prebiotic (Inulin) 100 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-15", "Each Hard Gelatin Capsule Contains", [
        "Amylase 50 mg", "Protease 50 mg", "Lipase 50 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-16", "Each 5 g Sachet Contains", [
        "Sodium 300 mg", "Potassium 200 mg", "Magnesium 100 mg", "Glucose 2000 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-17", "Each Hard Gelatin Capsule Contains", [
        "Zinc 10 mg", "Selenium 55 mcg", "Copper 1 mg",
        "Manganese 2 mg", "Chromium 200 mcg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-18", "Each Hard Gelatin Capsule Contains", [
        "Vitamin A 800 mcg", "Beta-Carotene 5 mg", "Vitamin E 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-19", "Each 5 g Sachet Contains", [
        "Liposomal Vitamin C 1000 mg", "Phospholipids 200 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-20", "Each Soft Gelatin Capsule Contains", [
        "Vitamin K2-7 100 mcg", "Vitamin D3 1000 IU", "MCT Oil 500 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-21", "Each Effervescent Tablet Contains", [
        "Vitamin C 500 mg", "Zinc 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-22", "Each 5 g Sachet Contains", [
        "Calcium 300 mg", "Magnesium 150 mg", "Potassium 200 mg", "Zinc 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-23", "Each Tablet Contains", [
        "Methylcobalamin 1500 mcg", "Folic Acid 400 mcg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-24", "Each Hard Gelatin Capsule Contains", [
        "Vitamin E 200 IU", "Selenium 55 mcg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-25", "Each Tablet Contains", [
        "Calcium 500 mg", "Collagen Type I 100 mg", "Vitamin D3 1000 IU",
    ], None),
    ("vitamins-dietary-supplements", "VDS-26", "Each Hard Gelatin Capsule Contains", [
        "Magnesium 150 mg", "Zinc 10 mg", "Vitamin B6 2 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-27", "Each Hard Gelatin Capsule Contains", [
        "Vitamin C 500 mg", "Citrus Bioflavonoids 100 mg", "Rosehip Extract 100 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-28", "Each Hard Gelatin Capsule Contains", [
        "Iron 20 mg", "Zinc 10 mg", "Vitamin B12 2 mcg", "Folic Acid 400 mcg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-29", "Each Tablet Contains", [
        "Vitamin D3 60000 IU",
    ], None),
    ("vitamins-dietary-supplements", "VDS-30", "Each 5 g Sachet Contains", [
        "Sodium 300 mg", "Potassium 200 mg", "Magnesium 100 mg",
        "Vitamin C 100 mg", "Vitamin B Complex q.s.",
    ], None),
    ("vitamins-dietary-supplements", "VDS-31", "Each Tablet Contains", [
        "Vitamin A 600 mcg", "Vitamin C 80 mg", "Vitamin D3 1000 IU", "Vitamin E 10 mg",
        "Vitamin B1 1.2 mg", "Vitamin B2 1.3 mg", "Vitamin B6 2 mg",
        "Vitamin B12 2.5 mcg", "Niacinamide 18 mg", "Folic Acid 400 mcg",
        "Calcium 100 mg", "Magnesium 50 mg", "Zinc 10 mg",
    ], "Multivitamin Tablets"),
    ("vitamins-dietary-supplements", "VDS-32", "Each Tablet Contains", [
        "Vitamin C 500 mg", "Vitamin D3 2000 IU", "Vitamin E 15 mg",
        "Vitamin B Complex q.s.", "Zinc 15 mg", "Selenium 40 mcg", "Chromium 200 mcg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-33", "Each Tablet Contains", [
        "Vitamin C 250 mg", "Vitamin E 15 mg", "Beta-Carotene 5 mg",
        "Selenium 55 mcg", "Zinc 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-34", "Each Tablet Contains", [
        "Vitamin A 800 mcg", "Vitamin D3 1000 IU", "Vitamin B Complex q.s.",
        "Calcium 200 mg", "Magnesium 100 mg", "Zinc 10 mg", "Iron 14 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-35", "Each Tablet Contains", [
        "Vitamin D3 1000 IU", "Iron 18 mg", "Folic Acid 400 mcg",
        "Calcium 250 mg", "Biotin 30 mcg", "Vitamin B Complex q.s.",
    ], "Women's Multivitamin Tablets"),
    ("vitamins-dietary-supplements", "VDS-36", "Each Tablet Contains", [
        "Vitamin D3 1000 IU", "Zinc 15 mg", "Selenium 40 mcg",
        "Vitamin B Complex q.s.", "Magnesium 100 mg",
    ], "Men's Multivitamin Tablets"),
    ("vitamins-dietary-supplements", "VDS-37", "Each Tablet Contains", [
        "Vitamin B Complex q.s.", "Vitamin C 100 mg",
        "Probiotic Blend 1 Billion CFU", "Zinc 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-38", "Each Tablet Contains", [
        "Vitamin B Complex q.s.", "Vitamin C 100 mg",
        "Ashwagandha Extract 300 mg", "Ginseng Extract 100 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-39", "Each Tablet Contains", [
        "Vitamin D3 1000 IU", "Calcium 300 mg", "Magnesium 100 mg", "Vitamin C 100 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-40", "Each Tablet Contains", [
        "Vitamin B6 2 mg", "Vitamin B12 2.5 mcg", "Folic Acid 400 mcg",
        "Ginkgo Biloba Extract 120 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-41", "Each Effervescent Tablet Contains", [
        "Vitamin C 500 mg", "Vitamin B Complex q.s.", "Zinc 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-42", "Each Tablet Contains", [
        "Vitamin D3 2000 IU", "Vitamin B12 5 mcg", "Calcium 300 mg",
        "Magnesium 100 mg", "Zinc 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-43", "Each Tablet Contains", [
        "Vitamin A 800 mcg", "Lutein 10 mg", "Zeaxanthin 2 mg", "Vitamin C 100 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-44", "Each Tablet Contains", [
        "Vitamin C 250 mg", "Vitamin E 15 mg", "Biotin 30 mcg", "Zinc 10 mg",
    ], None),
    ("vitamins-dietary-supplements", "VDS-45", "Each Tablet Contains", [
        "Vitamin C 500 mg", "Vitamin D3 2000 IU", "Zinc 15 mg", "Selenium 40 mcg",
    ], None),
]
