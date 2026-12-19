---
paper_id: "advanced-ngram-cloud-chord-bubble-tutorials"
title: "Advanced Visualisations for Text Data Analysis"
authors: ["Text Mining Stories editors (Petr Korab)"]
year: 2022
doi: ""
# Blog tutorial (TDS Archive / Medium publication "Text Mining Stories"); no DOI. Python implementations on IMDb 50K movie reviews (cleaned subset). References: Data Visualisation Catalogue (chord), Tableau docs (packed bubble).
taxonomy:
  analytic_tasks: [Summarization/Topics, Lexical/Syntactical, Relation/Connection, Comparison]
  visualization_tasks: [Overview, Comparison, Navigation/Exploration]
  domain: [Reviews/Media, Domain-Agnostic]
  data_source: [Document, Corpora]
  data_properties: [Network, Hierarchical, None]
  dimensionality: "2D"
  representation: [Clouds/Galaxies, Node-Link/Radial, Pixel/Area/Matrix, Text]
  alignment: [Radial, Metric-dependent]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Standard text visualization practice stops at the unigram word cloud and basic frequency charts, which flatten multi-word meaning ("big data" collapses into "big" + "data"), cannot show WHY entities relate (strength/pattern of co-occurrence), and look uniform across presentations. Blog tutorial covering three "next-level" chart types for text data with ready Python implementations: n-gram (bigram/trigram) word clouds for higher-order lexical units, chord diagrams for many-to-many entity relationships with strength, and packed bubble charts for engaging frequency summaries.
- **One-Line Takeaway:** Use n-gram word clouds to preserve multi-word meaning in frequency summaries, chord diagrams (Circos layout) to show weighted co-occurrence relationships among text entities, and packed bubble charts for presentation-friendly frequency displays — all achievable with wordcloud, NetworkX+nxviz, and matplotlib respectively.
- **Framing note (generalizable):** the article positions each chart by its ANALYTIC ROLE: n-gram cloud = phrase-level frequency summary; chord = relational structure (who is discussed with what, and how strongly); bubble = visually engaging overview for storytelling. Chart choice is driven by the question (frequency vs relation vs presentation), not fashion.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Document-level corpus (IMDb 50K movie reviews; a pre-processed subset cleaned of numbers, stopwords, and special characters).
- **Text Processing & Features:**
  - N-gram extraction: bigrams via the wordcloud library's `collocations=True` + `collocation_threshold=2` parameters (filters spurious pairs); trigrams (and higher-order n-grams) via frequency dictionaries + `generate_from_frequencies(trigrams_dict)`; sentiment-split samples (positive vs negative reviews) for comparative clouds.
  - Co-occurrence network for chord: nodes = strings (movie qualities like "special effects"/"best supporting actor", movie titles, verbal ratings like "good movie"/"waste time"); edges = integer co-occurrence counts within the same review (e.g., "bad movie" bigram mentioned 40× with "special effects").
- **Data Reduction / Layout Math:** NetworkX builds the graph object and computes node degree; nxviz (v0.6.3) CircosPlot arranges nodes radially around a circle with arcs sized by edge weight; matplotlib's BubbleChart class packs circles by optimized compactness with a `bubble_spacing` parameter (minimal spacing between bubbles).

### 3. Visual Encoding Specification
- **Primary Metaphor:**
  - N-gram cloud: "phrase-sized typography" — each multi-word unit rendered as a single text glyph scaled by frequency (a bigram is one token, not two words).
  - Chord diagram: "a wheel of relationships" — entities sit on a circle rim; relationships flow as arcs inside; reading = rim identity + arc weight.
  - Packed bubble chart: "a cluster of coins" — each item a circle; the pack reads as a single whole while individual sizes remain comparable.
- **Channel Mappings:**
  - *N-gram cloud — size:* n-gram frequency; *spatial arrangement:* wordcloud packing algorithm (no semantic position); *color:* free/optional (not semantically encoded here); *grouping:* separate clouds per sentiment class (positive vs negative) for comparison.
  - *Chord — angle/position on rim:* entity identity (categorical, no metric ordering implied); *arc length/thickness:* co-occurrence strength between the two entities; *radial layout:* all entities equidistant (circos convention).
  - *Bubble — area:* frequency measure; *position:* compactness-optimized packing (position carries NO data — pure space-filling); *color:* decorative (random or matplotlib palette) — explicitly non-semantic in this tutorial.
- **Encoding honesty note:** the bubble chart's random/decorative color is a legitimate but weak choice — fine for presentation, unusable for analysis; flagged here so future SKILL users encode color with meaning (e.g., sentiment) when the data supports it.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** none built into the charts (static blog tutorial); the exploration path is upstream — compute n-grams → inspect which phrases dominate → build the co-occurrence graph → read chords to find surprising pairings (e.g., reviewers rating James Bond poorly due to acting vs Hobbit praised for special effects) → summarize via bubbles for presentation.
- **Supported Operators:** comparative splitting (positive vs negative clouds); threshold filtering (collocation_threshold=2 removes weak bigrams — a dynamic-filtering idea applied at construction time); degree computation per node (candidate sizing/labeling signal for a chord's node order); no brushing/zooming/tooltips in the static implementations.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. N-gram cloud: tokenize corpus → extract bigrams with collocation filtering (threshold ≥ 2) → count → render with wordcloud; for trigrams+, build a frequency dict and use generate_from_frequencies; split corpora by a categorical facet (e.g., sentiment) and render side-by-side clouds for comparison.
  2. Chord diagram: define node set (entities/keywords/phrases) and edge weights (co-occurrence counts within documents) → build NetworkX graph → compute degrees → render CircosPlot (nxviz) or D3 chord layout; read arcs as relationships, thickness as strength.
  3. Packed bubble chart: take top-k items with a frequency measure → feed dimensions (labels) + measures (size) to matplotlib's BubbleChart or D3 pack layout with a spacing parameter; position is decorative — never encode data in bubble position in this chart type.
  4. Chart-selection heuristic (from the article's application list): phrase-frequency summaries of announcements/titles/abstracts → n-gram clouds; many-to-many relationship discovery and structure visualization (incl. fraud-ish patterns like shared email/discount abuse) → chord; data storytelling and stylized-fact introductions → packed bubbles.
- **Scalability & Constraints:** n-gram clouds degrade when the n-gram space explodes (need frequency/collocation thresholds); chord diagrams become unreadable beyond a few dozen nodes (arc spaghetti) — aggregate or filter first; packed bubbles are pure presentation (no relational or positional analysis); all implementations are static (no interaction layer); nxviz 0.6.3 is a pinned older dependency (modern alternatives: pycircos, D3, Plotly chord).
- **When to Use / When NOT to Use:**
  - *Use when:* You need quick, presentation-grade visual summaries of phrase frequencies, weighted co-occurrence among a SMALL entity set, or an engaging frequency overview for a data story.
  - *Avoid when:* You need interactive exploration of large corpora (these are static snapshots); chord node count is large (use a filtered/aggregated network view instead); you need precise value reading (word clouds and bubbles are comparative, not exact — use bar charts for precision); color must carry meaning (tutorial leaves it decorative).