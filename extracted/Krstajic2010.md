---
paper_id: "streaming-news-entity-timelines-and-cooccurrence-networks"
title: "Processing Online News Streams for Large-Scale Semantic Analysis"
authors: ["Miloš Krstajić", "Florian Mansmann", "Andreas Stoffel", "Martin Atkinson", "Daniel A. Keim"]
year: 2010
doi: "10.1109/ICDEW.2010.5452710"
# IEEE 26th Int'l Conf. on Data Engineering Workshops (ICDEW 2010); Univ. of Konstanz + EC JRC Ispra; DOI from papers_bibtex.csv.
taxonomy:
  analytic_tasks: [Trend/Pattern, Comparison, Correlation, Entities, Summarization/Topics]
  visualization_tasks: [Overview, Trend/Pattern Detection, Comparison, Navigation/Exploration, Lookup/Search, Region of Interest]
  domain: [Editorial Media, Domain-Agnostic]
  data_source: [News, Corpora]
  data_properties: [Time-series, Network, Multilingual]
  dimensionality: "2D"
  representation: [Text, Node-Link, Pixel/Area/Matrix]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Tens of thousands of news articles/day from thousands of sources (in this case a live multilingual stream: EMM, 2,500+ sources, 42 languages, 80k–100k articles/day) are impossible to read; aggregators (Google News, Newsmap) only show "now" with limited temporal analysis; analysts need (a) temporal/quantitative tracking of entity popularity ACROSS languages and (b) exploration of entity co-occurrence networks with volatility, over a streaming semantic news corpus.
- **One-Line Takeaway:** Consume a live news-semantic stream (entities, categories, geotags, language per article) via a push-based servlet node, then answer two tasks with two classic-but-tuned views: a NameVoyager-style stacked STREAMGRAPH of daily entity shares (hue = language, saturation = total mentions, direct labeling at peaks, threshold-filtered to entities >20 mentions/day) with click/text-search cross-language comparison of one entity, and a RADIAL-TREE co-occurrence network of the top-1,000 person pairs with focus-driven rearrangement — demonstrating event-grounded insights (Karzai/Afghan-election network, Obama's cross-language convergence, Michelle Obama↔Lula via the Olympics-bid story).

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** News article with semantic metadata (entity, category, geotag, URL, source, pubDate, language); demo analysis window: 5 months (Jun–Oct 2009) → 1,736,246 articles, 4,980,972 entity records, 8,847,596 category records in English/German/French, 87,472 unique entities, 1,110 unique categories, 979 sources.
- **Text Processing & Features:** Upstream NLP (done by EMM, consumed as metadata): multilingual Named Entity Recognition & Classification (persons, organizations) with cross-lingual information aggregation — each entity carries id, type, count, position, name + NAME VARIANT (morphological variants, spelling mistakes, local spelling adaptations → the same person appears as multiple DB records, a known data-quality issue surfaced later in the network case study); category classification via TRIGGER WORDS (e.g., "North Korea[5]; Pyongyang[1]") with rank/score; geolocation recognition + disambiguation (lat/lon + class); language detection. Internal standardized XML (uniform attributes over logical text elements: header/DOC ATTR/body/level→section/paragraph/sentence/phrase/token) for group-wide structural analysis.
- **Data Reduction / Layout Math:** Streamgraph: daily counts per entity → normalized to per-day SHARE (relative measure preferred for overview; absolute mode available and reveals patterns like low weekend traffic); show only entities exceeding a visibility threshold (>20 mentions/day); saturation encodes whole-period total to separate perennial from transient stars. Network: top-1,000 most frequent person co-occurrences over 4 months → undirected graph → radial tree layout; focus+context rearrangement re-places surrounding nodes at equal distance from the focus node while respecting co-occurrence pairs.

### 3. Visual Encoding Specification
- **Primary Metaphor:** Two complementary lenses on the same entity database: WHERE-when (time-stream popularity per language) and WITH-WHOM (co-occurrence network) — both designed for quick visual scanning of a huge, fast-moving corpus.
- **Channel Mappings:**
  - *Spatial X / Y:* Streamgraph — X = time (daily aggregates over Aug–Sep 2009, weekly ticks), Y = entity's share of that day's mentions; streams stacked, each stream = one entity; network — radial tree, angle = branch, distance from focus = hierarchy level.
  - *Color (Hue / Saturation / Luminance):* HUE = article language (violet = English, green = German) — a same-entity pair of colored streams makes cross-language attention comparable; SATURATION = total mentions over the whole period (highly saturated streams = perennial celebrities like Obama/Merkel); consistent language colors reused in the single-entity comparison view (Fig. 4).
  - *Size / Area / Width:* Stream height at time t = that entity's share; stream thickness envelope = burst shape (fast growth → peak → fade, the signature of news events).
  - *Shape / Glyph / Texture:* Rectangular name nodes in the radial network; thin undirected edges = co-occurrence pairs.
  - *Links / Containment:* Direct text LABELS placed at each stream's peak when its daily share exceeds a threshold (label-at-peak: clutter-free naming of the salient entities, e.g., Hillary Clinton early August, Ted Kennedy in the final week of August — his death date); tooltips with totals/percentages per entity; deep links from stream inspection to the source articles.
- **Supporting elements:** text search to select an entity stream; per-language totals annotations ("Angela Merkel, total: 1.4% in German").

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Scan the saturated, labeled streams to spot perennial vs temporary stars and burst events → select a stream (click or textual search) → cross-language comparison view shows the SAME entity's English vs German timelines side by side (Obama: similar rising pattern in both languages, peaks toward end of September) → drill to individual articles via links. Parallel strategy on the network: pick a hub (Karzai) → radial tree reveals his co-mentioned entourage (opponent Abdullah Abdullah, UN/NATO officials, Independent Elections Commission, US envoy Holbrooke) → expand child connections to discover second-order links (Holbrooke↔Obama, Rasmussen↔de Hoop Scheffer) → cross-validate with the timeline (Michelle Obama↔Lula da Silva edge explained by their synchronized late-September mentions in the Olympics-bid news).
- **Supported Operators:** threshold filtering (mentions/day), language selection, stream click / text search for entity selection, tooltip lookup, focus-node rearrangement in the radial tree (subtree exploration), direct links to source articles.
- **Insight/validation pattern:** every discovered network edge is checked against the temporal view for corroboration (the Lula–Michelle Obama edge led to the Olympics-bid story — a concrete cross-view hypothesis-confirmation loop); the paper also surfaces data-quality findings openly (Mousavi's multiple name variants fragment his node set).

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Consume a NEWS SEMANTIC STREAM as an external push node in the upstream pipeline (HTTP POST of annotated XML metadata; acknowledge with 200; queue/schedule per node) — decouples enrichment (NER, categorization, geotag, language detect) from analysis; modular node insertion/replacement.
  2. Normalize a standardized internal schema (uniform attributes over logical text levels) so multiple analysts share one representation of heterogeneous feeds; split bundled incoming documents by unique article id at ingest.
  3. For entity-popularity timelines at scale: stacked streamgraph of daily SHARES (not raw counts) — shares give a stable overview of relative attention; offer an absolute-value mode for artifact discovery (weekend dips); filter by a minimum daily-mentions threshold so the view stays readable.
  4. Encode TWO entity aggregates in two channels: hue for the categorical facet you compare across (language), saturation for the integral facet (period total) — perennial vs transient prominence becomes pre-attentive; place direct labels at each stream's peak gated by a share threshold (label-at-peak beats legend lookup for burst streams).
  5. Make cross-category comparison one click: select entity → dedicated two-series view reusing the same hue semantics (English vs German Obama).
  6. For relationships: top-K co-occurrence pairs over a window → radial tree; implement focus-driven rearrangement that preserves pair structure at equal distance from the focus; ALWAYS pair the network view with the temporal view to corroborate edges (edge → timeline check → story) and to expose data-quality issues (name variants splitting a person into multiple nodes).
  7. Known pitfalls to design against: no weighting of frequent vs rare co-occurrences; radial layout overlap for high-degree hubs (dedicated hub layouts needed); entity disambiguation is a data prerequisite — surface variant clusters explicitly.
- **Scalability & Constraints:** Prototype-stage visualizations (NameVoyager-style + radial tree); single-entity comparison limited to 2 languages at a time; co-occurrence network undirected and unweighted; no user evaluation (case studies only); stream thresholds and share normalization tuned for this corpus; near-real-time analysis and story-level (event evolution, merge/split/vanish) analysis identified as open future work.
- **When to Use / When NOT to Use:**
  - *Use when:* You have (or can obtain) per-article semantic metadata (entities, categories, language, date) over a time window and need to (a) track who/what is being talked about across languages or sources, (b) discover burst events and transient stars, (c) explore co-mention networks to understand entourage/alliance structure; monitoring multilingual media ecosystems (e.g., institutional comparison across language regions).
  - *Avoid when:* No NER-quality annotation exists (entity streams inherit upstream errors, incl. name variants); you need weighted/typed relations or community detection (co-occurrence only); the corpus is single-language and small (a simple time-series chart suffices); streaming latency is a hard requirement (the paper defers real-time analysis); you must attribute articles to causes (correlation ≠ causation in co-mentions).