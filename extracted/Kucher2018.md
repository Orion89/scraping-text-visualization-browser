---
paper_id: "dosvis-document-stance-distant-close-reading"
title: "DoSVis: Document Stance Visualization"
authors: ["Kostiantyn Kucher", "Carita Paradis", "Andreas Kerren"]
year: 2018
doi: "10.5220/0006539101680175"
# IVAPP @ VISIGRAPP '18 (Funchal-Madeira), Linnaeus Univ. + Lund Univ.; DOI from papers_bibtex.csv.
# StaViCTA project (stance analysis + visualization); web tool in JS + D3.
taxonomy:
  analytic_tasks: [Sentiment, Comparison, Trend/Pattern, Explanation/Interpretability, Summarization/Topics]
  visualization_tasks: [Overview, Navigation/Exploration, Region of Interest, Comparison, Lookup/Search, Detail-on-demand]
  domain: [Domain-Agnostic]
  data_source: [Document]
  data_properties: [None]
  dimensionality: "2D"
  representation: [Text, Glyph/Icon]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Stance analysis (writer's attitude: agreement/disagreement, certainty/uncertainty, hypotheticals, prediction...) has been visualized almost exclusively for SHORT utterances and corpora (tweets, blog comments, debate transcripts — ALVA, StanceXplore, ConToVi): dashboards show corpus-level trends but never let a user inspect stance WITHIN one long document; meanwhile individual documents (business/annual reports, novels, treatises) need support for BOTH distant reading (where are the interesting stance occurrences?) and close reading (what exactly does this utterance say?).
- **One-Line Takeaway:** "DoSVis": take a multi-label stance classifier's JSON output (utterances × up to 12 stance categories with confidence scores) and render it as one scatterplot-like overview PER CATEGORY (dot position = utterance position in the document, hue = category, opacity = confidence, exclamation-glyphs flag low confidence) plus an annotated text view with non-intrusive glyphs above utterances, linked by brushing, a viewport rectangle mirroring the visible text area, drag-and-drop category-COMBINATION overviews (confidence = min of the combo), and prev/next-occurrence navigation buttons — enabling genre fingerprints (novels vs annual reports), cross-document comparison (Tableau vs Yahoo 2015), and combo queries like "prediction ∧ uncertainty" with click-through to the exact sentences.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Individual long document (tested: 98–599 pages — Tableau/Yahoo 2015 annual reports, "The Hound of the Baskervilles", Machiavelli's "The Prince", 2017 Economic Report of the President) segmented into UTTERANCES (sentence-level).
- **Text Processing & Features:** StaViCTA stance-classifier pipeline: text → utterance division → MULTI-LABEL stance classification over a non-exclusive category set (10-category SVM version or 12-category logistic-regression version; categories incl. agreement, certainty, concession_and_contrariness, contrast, disagreement, hypotheticals, need_requirement, prediction, rudeness, source_of_knowledge, fact, uncertainty, tact); confidence estimates via Platt scaling (SVM) or probability estimates (LR); output = JSON array of utterances labelled with results. KEY GENERALIZATION: the design accepts ANY set of utterance-level labels (stance is just the current instantiation).
- **Data Reduction / Layout Math:** No dimensionality reduction — the overview axes ARE document structure: each utterance's dot position = its HTML element coordinates relative to the text-view container (document position preserved 1:1, so overview ↔ text mapping is bidirectional and exact); multi-label conflict resolved by DESIGN (one plot per category instead of complex combined glyphs); combination plots computed by set intersection with confidence = minimum over the combo's categories.

### 3. Visual Encoding Specification
- **Primary Metaphor:** "Stance fingerprint" strip: parallel scatterplot lanes (one per category) running alongside/above the document, where each lane is a density map of that attitude's occurrences through the text.
- **Channel Mappings:**
  - *Spatial X / Y:* Overview plots — vertical position = utterance position in document (pan & zoomable; default zoom fits the whole document); horizontal spread = layout within the plot; text view — natural document flow; viewport rectangle in each plot = currently visible text region (continuous overview↔detail coupling).
  - *Color (Hue / Saturation / Luminance):* HUE = stance category (ColorBrewer qualitative map), consistent across overview dots, text glyphs, and tooltips; OPACITY = classification confidence (faint = shaky); below the global confidence threshold dots are HIDDEN entirely; combination plots use dark-grey RECTANGULAR markers to signal "derived view".
  - *Size / Area / Width:* Not used as data channel (uniform dots/rectangles) — density carries the frequency signal.
  - *Shape / Glyph / Texture:* Circle markers = single-category detections; rectangle markers = category combinations; EXCLAMATION-MARK warning symbol inside text glyphs = confidence below the warning threshold (uncertainty made visible, not hidden); yellow sidebar mark = currently highlighted utterance.
  - *Links / Containment:* Brushing-and-linking: hovering/clicking an overview dot highlights the corresponding text region in yellow and vice versa; each plot has prev/next-occurrence navigation buttons and a hide button (combination plots: "remove"); tooltips give per-utterance category + confidence list (e.g., "utterance #19: contrast 86.7%, hypotheticals 89.1%, need_requirement 62.0%").
- **Controls:** two confidence sliders (display threshold + warning threshold), warning-symbol toggle, "ignore line breaks" option for PDF-converted documents, dataset selector.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Distant reading first: scan category lanes for density bands (where does this document hedge? predict? assert?) → identify interesting regions or rare categories → click/drag to the text (viewport rectangle keeps orientation) → close-read the exact utterances with glyphs + tooltips; navigation buttons jump occurrence-by-occurrence through a category (linear audit of e.g. every "uncertainty" in a 180-page report); drag two plots together to pose COMBINATION questions ("where do prediction and uncertainty co-occur?") → only 2 instances found in the novel; click through to judge each case yourself.
- **Supported Operators:** per-plot pan/zoom (vertical), hover (details + cross-highlight), click (navigate text), prev/next occurrence, hide/remove plots, drag-and-drop plot stacking (2- and 3-category combos), confidence threshold sliders, warning toggle, line-break handling.
- **Findings demonstrated:** (a) Business reports: uncertainty in ~8% of utterances in BOTH Tableau and Yahoo 2015 reports, concentrated in early forward-looking-statement sections; uncertainty co-occurs with hypotheticals/prediction in the same regions; cross-document deltas (Tableau: hypotheticals 3.79% vs 2.67%, need/requirement 5.01% vs 3.08%; Yahoo: prediction 3.91% vs 1.00%); agreement/disagreement/tact/rudeness nearly absent — genre signature. (b) Literature: "Hound of the Baskervilles" shows far more certainty, disagreement, and tact than corporate reports — category overviews act as a genre FINGERPRINT (Keim & Oelke lineage); combination overviews surface rare co-occurrences (prediction∧uncertainty = 2 instances) that aggregate statistics would bury.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. For ANY multi-label utterance-level classifier over a long document: render one small-multiples lane per label (position = document position) instead of forcing multi-label data into single glyphs — complexity lives in the layout, not the mark.
  2. Preserve the exact text↔visual mapping: place marks by their DOM coordinates and mirror the visible text area with a viewport rectangle in every overview — users never lose orientation between distant and close reading.
  3. Encode classifier confidence TWICE: opacity (graded) + an explicit warning glyph above a second threshold, plus a slider controlling both — trust calibration is the core UX when the underlying classifier is weaker than sentiment (stance classifiers lag in accuracy; let users make the final judgment).
  4. Support combination queries by DRAG-AND-DROP of overview panels (set intersection; confidence = min of members; distinct mark shape/color to signal derived views) — turns "categories" into "category logic" without a query language.
  5. Add occurrence navigation buttons (prev/next) per lane: cheap, and it converts a density map into a linear audit tool.
  6. Keep the detail view's annotations NON-INTRUSIVE (glyphs above utterances, not text highlights) so the original text stays readable; share the color/opacity/threshold semantics between overview and text so one mental model covers both.
  7. Use the tool for genre comparison: category proportions + combo densities function as document fingerprints across reports, novels, treatises.
  8. Implementation notes: web-based (JS + D3); JSON utterance-label arrays as the contract with any classifier; PDF preprocessing is the weak link (noisy conversion; layout preservation flagged as future work); for very long documents (500+ pages) browser layout events bottleneck interaction — section the document or use multi-scale text representations.
- **Scalability & Constraints:** Single-document focus (corpora/streaming/geospatial stance left to future work); overplotting in overviews of huge documents mitigated only by pan/zoom (semantic zoom proposed); performance degrades on 599-page inputs; stance categories are linguistically defined and classifier-dependent (SVM vs LR give different category sets); no user study yet (planned with expert users); PDF extraction quality is an uncontrolled variable.
- **When to Use / When NOT to Use:**
  - *Use when:* Analyzing stance/rhetoric inside individual long documents (annual reports, policy papers, novels, debates transcripts, interviews); comparing rhetorical fingerprints across documents/genres; investigating rare category CO-OCCURRENCES with click-through evidence; any multi-label utterance classifier whose output needs human verification under confidence uncertainty.
  - *Avoid when:* You need corpus-level aggregation (this tool is per-document; use ALVA/StanceXplore-style corpus views); the text is short (social media posts — overkill); classification confidence is uniformly low across the document (warning glyphs swamp the view); exact layout fidelity matters (PDF conversion noise); interactive latency on 500+ page documents is unacceptable without sectioning.