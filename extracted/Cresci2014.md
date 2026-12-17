---
paper_id: "geo-sentiment-smiley-map-place-reviews"
title: "Tour-pedia: A Web Application for Sentiment Visualization in Tourism Domain"
authors: ["Stefano Cresci", "Andrea D'Errico", "Davide Gazzè", "Angelica Lo Duca", "Andrea Marchetti", "Maurizio Tesconi"]
year: 2014
doi: ""
# NOTE: papers_md/Cresci2014.md is the FULL "Come Hack with OpeNER!" LREC-2014 workshop
# proceedings (6 papers). This card extracts ONLY the paper matching bibkey Cresci2014:
# "Tour-pedia" (lines 1401-1583 of the markdown).
taxonomy:
  analytic_tasks: [Sentiment, Entities, Geospatial/Spatial, Summarization (review aggregation)]
  visualization_tasks: [Navigation/Exploration, Region of Interest, Comparison, Overview, Lookup/Search]
  domain: [Geo/Maps, Social Media, Editorial Media]
  data_source: [Streams, Corpora, Geospatial]
  data_properties: [Geospatial]
  dimensionality: "2D"
  representation: [Maps, Glyph/Icon, Text]
  alignment: [Metric-dependent]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Tourism info is scattered across many single-source websites; users must visit several pages to get an overall rating of a place or area, and single-source reviews are not representative of the whole web opinion.
- **One-Line Takeaway:** Aggregate sentiment scores of many social-media reviews per geo-located place and render each place as a full-page map marker whose emoji mood/color encodes aggregated polarity and whose size encodes review count, with details-on-demand info windows — a "sentiment at a glance" geographic overview.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Review (short social-media post) → place (geo-located entity) → city/region.
- **Text Processing & Features:** OpeNER NLP pipeline per review: language identifier → tokenizer → POS tagger → polarity tagger (per-term polarity) → opinion detector (extracts the opinion); each review receives a 0–100 rate; place sentiment = a function aggregating the rates of all its reviews. Reviews harvested from Facebook, Foursquare, Google Places (multi-source aggregation is the differentiator vs single-source hotel finders).
- **Data Reduction / Layout Math:** 550,000+ places across 4 categories (accommodations, restaurants, points of interest, attractions) in 7 cities + 1 region (Tuscany); aggregation collapses per-review scores to one per-place score (prevalence rules: majority positive → green, majority negative → red, intermediate ranges → intermediate colors, zero reviews → white); review count drives marker size; analysis runs offline because place-level opinion changes slowly.

### 3. Visual Encoding Specification
- **Primary Metaphor:** Full-page interactive map ("Google Maps-style") where every place is an expressive emoji glyph; the map itself is the focal point and UI chrome floats above it.
- **Channel Mappings:**
  - *Spatial X / Y:* Real-world geography (map projection); pan/zoom navigation emulating Google Maps; search bar embedded inside the map.
  - *Color (Hue / Saturation / Luminance):* Emoji mood + color = aggregated sentiment polarity (green positive → red negative, intermediate hues for mixed sentiment, white = no reviews).
  - *Size / Area / Width:* Emoji glyph size ∝ number of reviews for the place (big = many reviews).
  - *Shape / Glyph / Texture:* Smiley/emoji icons as the place marker shape — mood (happy/neutral/angry) redundantly reinforces the color sentiment channel for instant decoding.
  - *Links / Containment:* Info windows over the map (not stealing space) with: name, address, official website link, GooglePlaces link, review count, numeric polarity score (0–100), links to individual reviews, and a photo of the place.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Macro level — whole-city emoji map gives instant area-level sentiment gestalt (where positives/negatives cluster); micro level — click a marker → info window with numeric polarity, review links, photos, and external-source links; search bar for targeted lookup.
- **Supported Operators:** Map pan/zoom (Google-Maps-style navigation); embedded search; category browsing (accommodations/restaurants/POIs/attractions); clicking markers for details-on-demand; following outbound links to each social source's page for that entity.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Harvest per-entity reviews from multiple social sources; run a polarity pipeline (tokenize → POS → per-term polarity → opinion extraction) to score each review 0–100.
  2. Aggregate per entity into a single score + a review count; define discrete sentiment bands (positive/negative/intermediate/none).
  3. Render entities as map markers with a redundant dual encoding: emoji mood/color for polarity band and marker size for review volume (count = confidence proxy).
  4. Use a full-page map as the sole focal view; float the menu and search bar over it; open info windows over the map to avoid layout shifts.
  5. Put a numeric score and per-review links in the info window so qualitative glyph readings can be verified quantitatively.
  6. Run analysis offline/batch when entity opinion drifts slowly; add on-the-fly processing only when freshness matters.
- **Scalability & Constraints:** 550k+ places pre-aggregated offline; emoji markers at high zoom can occlude in dense areas (no clustering described); sentiment bands are coarse (no per-review distribution view); coverage limited to selected European cities; no temporal dimension (reviews aggregated without time axis); marker size conflates popularity with review volume.
- **When to Use / When NOT to Use:**
  - *Use when:* You need a consumer-facing "at-a-glance" geographic sentiment overview over many small geo-located entities (tourism, retail, services); multi-source aggregation is a selling point; the audience needs instant, non-technical decoding (emoji).
  - *Avoid when:* Precise sentiment distributions or per-review evidence matter (use histograms/text views); entities lack geolocation; you need temporal trend analysis; marker density exceeds readable thresholds without aggregation/clustering.