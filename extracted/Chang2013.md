---
paper_id: "descriptive-non-photorealistic-rendering-3d-text"
title: "Exploring Entities in Text with Descriptive Non-photorealistic Rendering"
authors: ["Regis Chang", "Inmar Ropinski (advisor context: thesis by Chang, SFU)"]
year: 2013
doi: ""
# Note: markdown is a thesis version (Chang 2013, Simon Fraser University); no DOI in papers_bibtex.csv.
taxonomy:
  analytic_tasks: [Entities, Relation/Connection, Trend/Pattern, Comparison]
  visualization_tasks: [Overview, Region of Interest, Comparison, Navigation/Exploration, Monitoring]
  domain: [Domain-Agnostic]
  data_source: [Corpora, Document]
  data_properties: [Geospatial, Time-series, Hierarchical]
  dimensionality: "3D"
  representation: [Maps, Glyph/Icon, Pixel/Area/Matrix, Text]
  alignment: [Metric-dependent]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Abstract text visualizations (word trees, tag clouds, DocuBurst) ignore the fact that many documents describe *physical objects* whose mentioned entities have real-world spatial positions and part-of relations; users cannot query by spatial region or leverage familiarity with the physical form.
- **One-Line Takeaway:** Use descriptive non-photorealistic rendering (d-NPR) — mapping entity occurrence/co-occurrence scores onto color and transparency of a familiar, semantically segmented 3D model of the physical subject — when the text corpus describes tangible objects and you want spatial, recognizable exploration with details-on-demand.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Document (NHTSA vehicle complaint: metadata fields + free-text description) → entity keyword (noun) occurrences.
- **Text Processing & Features:** Text normalization (regex case conversion, suffix removal); WordNet meronomy ("part-of") hierarchy bootstrapped from "car"/"vehicle", merged into one tree; synset expansion for synonyms; manual noise removal (over-generic nouns, ambiguous acronyms like "ICE") and augmentation via POS tagging to mine missing nouns/compound nouns; snowball stemmer applied to tokens and vocabulary for string-match tagging storing (doc, keyword, position) triples; dependency-parser causal extraction tried but rejected (informal language breaks parse trees) → co-occurrence within document used instead; scoring S(c, G) = number of documents mentioning entity c plus entity set G (document counted once per entity), evaluated on demand (not stored, permutations too many), normalized to [0,1] by max score in current subset.
- **Data Reduction / Layout Math:** Manual segmentation of a sedan 3D mesh into mesh groups mapped 1:1 to keyword ontology (placeholder geometries for missing parts); 6 discrete color bins; perspective transforms for heatmaps (Month-Max / Component-Max / Global-Max divisors); percentage-difference scoring for A/B comparison mode; hierarchical aggregation to first-level subsystems.

### 3. Visual Encoding Specification
- **Primary Metaphor:** Stylized 3D model of the physical subject (car) with NPR effects; four coordinated widgets: 3D visualization, lens, heatmaps, document panel + time/hierarchy filters.
- **Channel Mappings:**
  - *Spatial X / Y (Z):* Real-world geometry of the subject IS the spatial encoding (familiar form factor; no learned mapping); camera rotation/zoom for perspective exploration.
  - *Color (Hue / Saturation / Luminance):* Primary score channel — linear diverging yellow→orange→red over 6 discrete bins (discrete bins perceived more accurately than continuous); zero-score entities rendered as just-noticeable outline edges (dihedral-angle based) for background reference, non-interactive.
  - *Size / Area / Width:* Rejected (physical objects differ inherently in size; size implies equal-size assumption).
  - *Shape / Glyph / Texture:* Shape/orientation reserved for model geometry (double encoding rejected); geometric distortion functions tried and rejected (destroys familiarity, hard to compare); textures left as future work.
  - *Links / Containment:* Lens→heatmap connector lines (entity centroid → lens circumference → heatmap); heatmap month-column linking across widgets; outline color+opacity in comparison mode encodes which query set (Q1 pink / Q2 green) has the higher complaint rate and difference strength.
  - *Transparency (secondary score channel):* Opacity proportional to score (capped 0.4–0.8, weighted toward frequent entities) to defeat occlusion/containment; requires order-independent transparency handling for alpha blending.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Multi-touch direct manipulation of the 3D scene (semantic zones, gesture design for touch surface); lens widget = passive visual query (move/resize lens, rotate depth handle to cut occluding geometry into outline style — cut objects excluded from scoring); heatmaps beside lens (max 8 visible, scroll arrows with hidden-count indicators) show entity time series with occurrence/co-occurrence scores; document widget lists source texts with selected keywords highlighted blue, co-occurring entities grey.
- **Supported Operators:** Entity selection in 3D or via heatmap (re-renders co-occurrence view with animated transitions); multiple simultaneous lenses (no defined overlap semantics); lens placement heuristics (flush-left/right outside model bounding box, sorted by centroid Y; radial layout rejected as unstable); heatmap perspectives (Month-Max: which component dominates each month; Component-Max: per-entity trends; Global-Max: outliers across everything); comparison mode (two filter queries Q1/Q2, percentage-difference outlines + contribution-sum interior); aggregation mode (roll up to subsystems); time widget (year/month range sliders with histograms); hierarchy drop-downs (manufacturer→make→model→year); hover tooltips + cross-widget month highlighting.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Build a domain entity vocabulary: bootstrap WordNet meronomy from 1–2 root terms, expand with synsets, screen against sample documents, prune ambiguous/acronym noise, augment with POS-mined missing nouns; consult domain experts.
  2. Tag documents via stemmed string matching; score occurrence and co-occurrence as document counts (count each document once per entity); normalize by subset max on demand.
  3. Segment a 3D model of the subject into mesh groups matching the vocabulary; fill gaps with placeholder geometry.
  4. Map scores to discrete color bins (6) + capped transparency range; zero-score → faint outlines only; avoid lighting-independent flat shading trade-off by accepting slight hue shifts for object recognition (diffuse lighting won over exact color match).
  5. Add a cylindrical lens (2D circle casting 3D query volume) with move/resize/depth-cut, feeding flush-side heatmaps (calendar grid: months × years) connected by leader lines.
  6. Provide perspective divisors (month-max/component-max/global-max) over the same heatmap data to answer different questions.
  7. Add comparison mode with percentage-difference (handles unequal query sizes) and aggregation mode for hierarchy roll-up.
  8. Keep a document panel with keyword highlighting as textual fallback.
- **Scalability & Constraints:** Occlusion remains the core problem in dense areas (depth-cut and zoom need fine adjustments); co-occurrence semantics confused several participants (same coloring for occurrence vs co-occurrence); multi-step analysis hard without history/breadcrumbs (only 5/11 got the manufacturer-max task right); heatmap deemed too detailed by 4/11 participants (wanted verdict-level granularity); word-level stats only (no sentiment, verbs, or grammar-based relations); 60-inch multitouch display setup.
- **When to Use / When NOT to Use:**
  - *Use when:* Corpus describes physical/tangible subjects (product complaints, technical support logs, quality control, building maintenance, musical instruments); viewers benefit from familiar form factor; tasks include spatial-region queries ("problems at the front"), part-level comparison, and co-occurrence exploration.
  - *Avoid when:* No physical referent exists for the vocabulary; precise quantitative comparison across many entities is required (heatmap/bars better); users need grammar-level causal relations (co-occurrence is a blunt proxy); 3D occlusion and touch-interaction costs cannot be afforded.
