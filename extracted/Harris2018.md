---
paper_id: "newstone-sentiment-ranked-news-search"
title: "Searching for Diverse Perspectives in News Articles: Using an LSTM Network to Classify Sentiment"
authors: ["Christopher Harris"]
year: 2018
doi: ""
# ESIDA '18 (Tokyo, Japan), University of Northern Colorado; no DOI in papers_bibtex.csv.
# System name in the interface figures: "NewsTone — searching news with attitude".
taxonomy:
  analytic_tasks: [Sentiment, Information Retrieval/Search, Anomaly/Outlier, Entities, Explanation/Interpretability]
  visualization_tasks: [Lookup/Search, Comparison, Overview, Region of Interest, Navigation/Exploration]
  domain: [Editorial Media, Domain-Agnostic]
  data_source: [News, Corpora]
  data_properties: [None]
  dimensionality: "2D"
  representation: [Text, Glyph/Icon, Pixel/Area/Matrix]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** News coverage of the same named entity spans sympathetic-to-hostile perspectives (Brexit, 2016 election), and users stuck in ideologically homogeneous social feeds rarely encounter diverse takes; existing tools rate BIAS (AllSides liberal↔conservative) but none lets users search/filter news by TEXT SENTIMENT about the entity; fake news compounds the problem.
- **One-Line Takeaway:** Build a sentiment-aware news search engine ("NewsTone"): an LSTM (forget-gate, softsign activation) classifies the sentiment about the QUERIED named entity at sentence level into 5 classes (very negative→very positive, resolving anaphora and multi-entity sentences), then expose it in the query UI as emoji-coded tone filters, a tone-distribution bar chart, sentiment badges + verified-source checkmarks on each result, sentiment-based sorting, sentiment-colored related-term chips, and Wikipedia-driven entity disambiguation — validated by crowdsourced ratings (Pearson r=0.823) and used to flag fake-news candidates as sentiment outliers from unverified sources.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** News article (433,175-article collection; 84.1% from verified sources) → sentences → sentiment about a specific named entity.
- **Text Processing & Features:** LSTM RNN with memory cell (input gate, self-recurrent connection weighted ≈1, forget gate, output gate) trained on the Stanford Sentiment Treebank (215,154 phrase labels from 11,855 sentences; sentence-level focus), softsign activation over tanh (faster, less saturation), 20 epochs, learning rate 1e-5, L2 weight 0.009, dropout 1.0; sentiment modeled as a 2D vector per entity-sentence: polarity (x, −1..1) × subjectivity (y, objective↔subjective), magnitude = vector length; class boundaries are SLANTED — objective terms need stronger polarity to reach extreme classes than subjective ones; multi-entity sentences are resolved per queried entity (anaphora-aware); retrieval backend = Indri (works well with the short queries typical of named-entity search).
- **Data Reduction / Layout Math:** Per-article sentiment = aggregation of entity-relevant sentence vectors into 5 ordinal classes; tone distribution per query = article counts per class; ambiguity detection = Wikipedia disambiguation-page API (categories + prevalence percentages, e.g., "this Michael Jackson appears in 91% of all news articles"); fake-news heuristic = sentiment outliers (≥3-point deviation on the 5-point scale) for entities with skewed sentiment distributions, cross-checked by whether their quotations/facts appear elsewhere in the collection.

### 3. Visual Encoding Specification
- **Primary Metaphor:** "Searching news with attitude" — sentiment as an emoji-graded tonal spectrum grafted onto a conventional search-results page; provenance (verified source) as a trust badge.
- **Channel Mappings:**
  - *Spatial X / Y:* Conceptual sentiment space — X = polarity (negative↔positive, emoji-calibrated), Y = subjectivity (objective↔subjective); UI: two-column search page (query controls left, distribution + results right).
  - *Color (Hue / Saturation / Luminance):* 5-step emoji+color tone scale everywhere (red frowning → yellow neutral → dark-green very happy); consistent across filter checkboxes, distribution bars, result badges, and related-term chips (clickable tags colored by their sentiment); verified sources marked with green checkmarks.
  - *Size / Area / Width:* Distribution chart — horizontal segmented bar lengths ∝ article counts per tone class (e.g., 491 negative / 503 neutral / 120 slightly positive / 124 positive / 67 very positive).
  - *Shape / Glyph / Texture:* Emoji faces as the universal sentiment glyph (intuitive, affective calibration of the numeric axis); checkmark icons for verification; disambiguation modal with photo + category checkboxes.
  - *Links / Containment:* Related-term chips are click-to-add query refinements; headlines hyperlinked to source articles; disambiguation shortcut to the most popular entity.
- **Supporting UI:** "verified sources only" checkbox; result sorting by relevance/date/sentiment/verified-source; per-result sentiment emoji badge; usability + perceived-accuracy survey embedded in the annotation flow.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Query a named entity → instant tone distribution shows the coverage skew before reading anything → filter results by tone (find the sympathetic AND hostile takes quickly = diversity seeking) or restrict to verified sources → click a sentiment-colored related term to refine → sort by sentiment to walk the perspective spectrum → per-article emoji badge gives at-a-glance stance.
- **Supported Operators:** Query refinement (boolean-ish "+term"), tone-class checkboxes, verified-only filter, sentiment-colored term chips (click to add), sort by relevance/date/sentiment/verified, entity disambiguation modal (Wikipedia categories + prevalence shortcut), article-level feedback overlay (relevance dropdown + 5-point emoji tone rating) used for both evaluation and future human-in-the-loop training.
- **Evaluation design (transferable):** 293 Mechanical Turk crowdworkers, 600 HITs, 1,500 articles (~0.35% of collection) across 150 named-entity queries; ≥3 raters per article (no self-repeat), raters blind to the LSTM's label; ground truth = rounded average of user ratings; Pearson r = 0.823 (n=1500, p<0.001) between LSTM classes and user averages; confusion matrix shows tight diagonal; intra-rater quality check (rusher detection: only 3/600 tasks needed repeats); survey: usability 3.28/5 (too complex), perceived LSTM accuracy 4.54/5.
- **Fake-news angle:** 14 entities yielded 29 outlier articles (≥3-point deviation); 28/29 from unverified sources; follow-up cross-checking: of 31 quotations, 20 existed nowhere else in the collection and 11 were context-contorted; of 89 facts, 77 uncorroborated, 12 taken out of context.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Model sentiment per ENTITY-sentence (not per document): an RNN/LSTM that resolves which entity a sentence's polarity attaches to, so multi-entity articles don't convolute; aggregate to a 5-class ordinal scale per article.
  2. Use a slanted-boundary 2D sentiment space (polarity × subjectivity) — subjective words reach extreme classes with less polarity than objective ones; magnitude = vector length; calibrate the numeric axis with a row of emoji for intuition.
  3. Make sentiment a first-class SEARCH dimension: filter checkboxes per tone class, sort-by-sentiment, tone-distribution bar above the results (skew visible pre-click), sentiment badge on every result.
  4. Pair sentiment with provenance: verified-source badge + verified-only filter; sentiment outliers from unverified sources are your fake-news candidate pool.
  5. Disambiguate entities before sentiment analysis: Wikipedia disambiguation API → category checkboxes + "this X appears in N% of articles" prevalence shortcut.
  6. Surface query refinement opportunities as sentiment-colored clickable term chips (the system proposes terms AND their tonal baggage).
  7. Validate with crowdsourced double-blind ratings (≥3 raters/article, raters blind to model output, rounded-average ground truth, Pearson correlation, rusher detection); report usability separately from accuracy — a complex interface with an accurate model still scores low on usability.
  8. For fake-news triage, corroborate outliers: extract quotations/facts from flagged articles and check for corroboration/contextual distortion elsewhere in the collection.
- **Scalability & Constraints:** Named-entity queries only (general concept queries untested); collection 84% verified sources (correlation may drop on unverified-heavy corpora); sentence-level scoring confuses adjacent entities in one sentence (phrase-level scoring proposed as fix); UI complexity rated 3.28/5; fake-news detection is a heuristic (outliers + corroboration), not a classifier; LSTM trained on English movie-review-domain treebank.
- **When to Use / When NOT to Use:**
  - *Use when:* You need perspective-diversity search over news for a named entity (person, org, place); sentiment-based filtering/sorting for media monitoring; fake-news candidate flagging via sentiment outliers + source verification; benchmarking sentiment models against crowdsourced human judgment.
  - *Avoid when:* Queries lack a clear named entity; the corpus is dominated by opinion columns (entity-referent sentiment blurs into author stance); phrase-level precision is required (sentence-level misattribution); you need bias (liberal/conservative) rather than sentiment — they are orthogonal dimensions; multilingual support (model is English).