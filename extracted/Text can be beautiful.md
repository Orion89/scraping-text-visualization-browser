---
paper_id: "spacy-pos-matchers-scattertext-case-study"
title: "Text can be beautiful: How visualisation can uncover hidden patterns in text data"
authors: ["Josh Taylor"]
year: 2019
doi: ""
# Blog post (TDS Archive / Medium; published 2019-04-15). Case study: UK Modern Slavery Act 2015 corporate returns (companies with >£36m turnover; ~8,700 statements as of April 2019). Tools: SpaCy Matcher (POS-pattern rules) + ScatterText (Jason Kessler) interactive explorer. Code: public Colab notebook; output: downloadable MS-ScatterText.html.
taxonomy:
  analytic_tasks: [Relation/Connection, Comparison, Summarization/Topics, Lexical/Syntactical, Discourse]
  visualization_tasks: [Comparison, Navigation/Exploration, Overview, Details-on-Demand, Region of Interest]
  domain: [Domain-Agnostic, Editorial Media, Legal/Compliance]
  data_source: [Corpora, Document]
  data_properties: [Hierarchical, None]
  dimensionality: "2D"
  representation: [Pixel/Area/Matrix, Text, Node-Link]
  alignment: [Metric-dependent, Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** NLP articles overwhelmingly target PREDICTIVE tasks (classification, topic modelling, QA), but real-world business questions are often EXPLANATORY and COMPARATIVE: why do reviews turn positive/negative, how do different industries respond to the same risk? Predictive models can't answer "what are companies committing to, and how does industry A's language differ from industry B's?" The article demonstrates a two-stage recipe: (1) rule-based extraction of a MEANINGFUL SENTENCE CLASS (commitments) from thousands of noisy legal documents using POS-pattern matching, then (2) an interactive category-comparison visualization (ScatterText) that exposes discriminative vocabulary with raw-text context behind every point.
- **One-Line Takeaway:** Use spaCy Matcher with POS-pattern rules (subject-verb-object sequences with NOT_IN exclusion lists) to extract commitment-type sentences from large document sets, then render a ScatterText two-category explorer to compare industries — clicking any word reveals its actual corpus usages, turning keyword differences into evidenced, actionable findings.
- **Framing note (generalizable):** the deeper argument is about OUTPUT FORMAT: "simple, but powerful NLP and visualisation techniques unlock insights otherwise locked within unstructured data" — visual, interactive, easy-to-understand outputs for understanding HOW AND WHY text differs across a dataset (marketing, product development, customer-support design), not just accuracy metrics.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Documents (modern slavery statements from several thousand UK/international companies since 2015, submitted under the Modern Slavery Act 2015; turnover >£36m required); typical returns contain much non-relevant boilerplate (company background, act descriptions) that must be filtered out.
- **Text Processing & Features:**
  - Commitment extraction via spaCy Matcher with hand-built POS-pattern rules instead of literal phrases — the combinatorial problem ("We are committed to" vs "We promise to" vs "We have committed to" vs "[COMPANY] has implemented"...) is solved GRAMMATICALLY: pattern 1 = [PROPN|PRON (LOWER not in: they, who, you, it, us)] → [VERB (LOWER not in: may, might, could)] → [VERB|DET]; pattern 2 = [subject] → [VERB] → [ADJ] → [ADP]. Design details worth keeping: first-person-subject restriction (excludes third-person references to others), modal-verb exclusion (excludes HEDGED/conditional statements — "may/might/could" are not commitments), and spaCy's online rule-builder tool (displaCy-style) for constructing and reviewing rules before production.
  - Callback returns the WHOLE SENTENCE containing each matched span, with displaCy-style entity annotations (character offsets recomputed from document to sentence coordinates) — extraction unit = sentence, not span.
  - Corpus assembly for comparison: pandas DataFrame filtered to two industries (e.g., Specialty Retail vs Construction & Engineering) with columns [Industry, Company, clean text] → `st.CorpusFromPandas(category_col, text_col, nlp).build()`.
- **Data Reduction / Layout Math:** ScatterText internally computes per-category term frequencies and (typically) log-odds/ratio-style discriminative scores; the explorer positions each word on two axes = relative frequency in each category; output = self-contained interactive HTML (width_in_pixels=1600).
- **Domain context (why this corpus matters):** modern slavery costs UK taxpayers ~£4.3bn/year; ~136,000 victims (1 in 500); 10-fold increase since 2013; the analysis question = what are companies actually committing to internally vs in supply chains, and how do industries differ.

### 3. Visual Encoding Specification
- **Primary Metaphor:** ScatterText explorer: "a two-axes vocabulary map" — every word is a point whose position encodes its relative frequency in category A vs category B; the diagonal of shared language runs top-right/bottom-left... precisely: words at TOP RIGHT are common across both categories; words at BOTTOM LEFT are uncommon in both; the DISCRIMINATIVE signal lives at TOP LEFT and BOTTOM RIGHT (words relatively more frequent in one category).
- **Channel Mappings:**
  - *Spatial X:* term frequency/relative salience within category B (not_category); *Spatial Y:* same within category A (category) — position IS the comparison; distance from the shared-language diagonal = discriminativeness.
  - *Click-through (details-on-demand):* clicking a word reveals WHERE it was used within the corpus — actual example sentences with context; the reason a word appears in one industry and not the other becomes readable evidence.
  - *Interactivity:* full ScatterText explorer (search, zoom, per-word context panels) exported as standalone HTML.
- **Findings as encoding payoff (minutes of analysis):** Construction — leans on existing ISO 9001/14001 management processes; aware subcontractors are a risk but few checks/controls implemented; emphasizes INTERNAL workforce with responsibility on HR and line managers. Retail — externally facing: supplier audits in high-risk countries (India, China, Turkey named); supply-chain mapping BEYOND first-tier suppliers, with uneven progress across companies. The visualization made industry "postures" (internal-process vs external-audit) legible from raw language.
- **Stated application values:** highlight best practice; transfer innovation between industries; identify where not enough is being done.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** rule-based sentence extraction (thousands of returns → commitment sentences) → category-filtered corpus → ScatterText overview (discriminative word map) → click word → raw usage examples in context → interpret industry posture → (loop) try other word pairs/industries; the Colab notebook and exported HTML make the whole chain reproducible and shareable.
- **Supported Operators:** two-category comparison (category vs not_category naming), word click-through to raw contexts, spaCy rule building/reviewing in the online tool (iterate on precision/recall of the commitment extractor), industry filtering at DataFrame level.
- **Analysis quality habits:** the extractor's exclusion lists encode linguistic nuance (hedged modals ≠ commitment; third-person ≠ our commitment) — precision-oriented rule design; findings are stated as concrete industry contrasts, not scores.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Define the TARGET SENTENCE CLASS semantically ("commitments", "complaints", "recommendations") and extract it with POS-PATTERN rules, not literal phrases: [subject POS-set] → [verb POS with modal exclusions] → [object/complement POS]; use NOT_IN lists to enforce scope (first-person subjects only; drop conditional modals) — patterns generalize across paraphrases that keyword search would miss.
  2. Prototype rules in spaCy's online rule-builder (displaCy) to review matches before codifying; return the FULL SENTENCE (with character-offset annotations) as the extraction unit so downstream analysis keeps discourse context.
  3. Assemble a category corpus in pandas ([category, document_id, clean_text]) and build a ScatterText CorpusFromPandas with an spaCy pipeline.
  4. Produce the interactive explorer (produce_scattertext_explorer) with explicit category/not_category naming and a wide canvas; export standalone HTML for stakeholders without Python.
  5. Read the map by quadrants: top-right = shared language, bottom-left = rare in both, top-left/bottom-right = discriminative vocabulary; click every surprising word to inspect real usages before drawing conclusions — the chart is a HYPOTHESIS GENERATOR, the contexts are the evidence.
  6. Convert word-level contrasts into DOMAIN POSTURES (construction: internal/process/HR; retail: external/audit/supply-chain mapping) and actionable outputs: best practice identification, cross-industry innovation transfer, gap detection.
  7. Pair extraction rules with a domain digression when the corpus is sensitive (the article's modern-slavery context section) — readers trust analysis more when the stakes and data provenance are explicit.
- **Scalability & Constraints:** rule quality bounds extraction (hand-built patterns need iteration; recall of unseen commitment phrasings is limited); ScatterText compares TWO categories well, many categories poorly; POS patterns assume English and clean tokenization; legal/boilerplate corpora need per-domain skip rules; the explorer is click-driven (no brushing across views); findings are qualitative — no precision/recall reported for the matcher.
- **When to Use / When NOT to Use:**
  - *Use when:* You must extract a grammatically-defined sentence class from large document sets and compare vocabulary across two groups (industries, periods, brands, sentiment classes) with evidence-backed interactive output for non-technical stakeholders; explanatory ("why/how do texts differ") rather than predictive goals.
  - *Avoid when:* You need multi-category or multi-dimensional comparison (use topic models or per-category scattertext grids); extraction targets are semantic rather than grammatical (embeddings/classifiers beat POS rules); precision-critical extraction at scale (rules don't scale to unseen syntax — train a classifier); the deliverable must be a static report (exporter HTML is interactive-first).