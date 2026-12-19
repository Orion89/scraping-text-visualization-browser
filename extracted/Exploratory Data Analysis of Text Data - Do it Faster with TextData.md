---
paper_id: "textdata-library-text-eda-shortcuts"
title: "Exploratory Data Analysis of Text Data – Do it Faster with TextData"
authors: ["Petr Koráb"]
year: 2022
doi: ""
# Blog post (Towards Data Science, Medium; published 2022-04-14). Library review/tutorial of the Python package "TextData" (text_data). Dataset: IMDb 50K Movie Reviews, cleaned 5000-review subset (same corpus as the "Advanced Visualisations" tutorial — recurring demo dataset).
taxonomy:
  analytic_tasks: [Summarization/Topics, Lexical/Syntactical, Comparison, Trend/Pattern]
  visualization_tasks: [Overview, Comparison, Navigation/Exploration, Lookup/Search]
  domain: [Reviews/Media, Domain-Agnostic]
  data_source: [Corpora, Document]
  data_properties: [None, Hierarchical]
  dimensionality: "2D"
  representation: [Pixel/Area/Matrix, Text]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Elementary text EDA in Python requires stitching together pandas + nltk + seaborn/matplotlib/plotly (descriptive stats, histograms, heatmaps, n-gram extraction, frequency bar charts) — "fun but expensive in coding time". The article promotes TextData (`text_data`), a library whose Corpus abstraction packages the essential EDA moves behind few-method calls, integrated with Altair for rendering.
- **One-Line Takeaway:** Wrap a text collection in a Corpus object and get, with one-liners: vocabulary/word counts, sentiment-sliced subcorpora by index sets, document-match queries (count and %), most-common n-grams (bigram/trigram indexes), length distributions, and bar/histogram/heatmap renderings — trading flexibility for speed in first-pass text EDA.
- **Framing note (generalizable):** the value proposition is API consolidation: the SAME five EDA questions (how big is the corpus? what are frequent terms/n-grams per facet? how do lengths distribute per facet? which documents match a phrase? how do facets compare?) become method calls instead of bespoke pipelines; the underlying analytics (n-gram indexing, document frequency) are standard and reproducible without the library.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Documents (movie reviews); IMDb 50K dataset, pre-cleaned 5000-review subset (numbers, stopwords, special characters removed) wrapped as `td.Corpus(list_of_texts)`.
- **Text Processing & Features:**
  - Corpus-level summary stats: `vocab_size` (49,539 unique words), `num_words` (611,098 total).
  - Facet slicing: `corpus.slice(set_of_indices)` produces sentiment subcorpora (pos/neg) that keep the full Corpus API — slicing by document-index SETS is the reusable pattern for any labeled facet.
  - Document-match queries: `search_document_count("excellent movie")` (195 matches) and `search_document_freq(...)` (3.9% of subset) — phrase-level document frequency, not just term frequency.
  - N-gram indexing: `add_ngram_index(n=2)` builds and stores bigram/trigram indexes; `ngram_indexes[2].most_common(10)` returns frequency-ranked n-grams per facet.
  - Document lengths: `doc_lengths` values feed distribution histograms.
- **Data Reduction / Layout Math:** frequency counters over tokens/n-grams; histogram binning (`max_bins=20`); the library mentions further methods (heatmap, frequency map, LOG-ODDS RATIO) — log-odds ratio is the classic per-facet discriminative-terms measure, notable even though unimplemented in the demo.
- **Visualization backend:** `td.display.render_bar_chart` / `td.display.histogram`, Altair-integrated (declarative spec generation), numpy arrays for labels/values.

### 3. Visual Encoding Specification
- **Primary Metaphor:** "facet-parallel frequency charts": the same chart type rendered once per sentiment subset so differences pop visually; plus phrase-level document-frequency queries as a search-style probe.
- **Channel Mappings:**
  - *Bigram bar chart:* y = bigram label (categorical), x = frequency; known defect observed by the author: labels plotted UNORDERED (a real usability bug worth remembering — always sort categorical axes).
  - *Length histograms (per facet):* x = document length bins (max 20), y = document count; two side-by-side histograms (pos vs neg) — the comparison IS the analysis: negative reviewers write longer reviews ("write their hearts out"), positive reviewers slightly shorter.
  - *Implied (library):* heatmap and frequency-map views for term co-occurrence/distribution; log-odds ratio for facet-discriminative vocabulary.
- **Encoding philosophy:** minimal, chart-first EDA; no exotic encodings; the design lesson is pairing (identical chart per facet, shared binning) rather than novel channels.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** corpus summary (sizes) → per-facet most-common lists (words, bigrams, trigrams) → distribution check (lengths per facet) → phrase query (which/how many documents contain "excellent movie") → sample documents by facet slice. The query methods double as drill-down: from an aggregate finding, immediately count or frequency-rank its supporting documents.
- **Supported Operators:** index-set slicing (facet creation), phrase search with count/frequency modes, n-gram order selection (n=2, n=3), most_common(k) ranking per facet, histogram bin control.
- **Workflow observation:** sentiment split happens BEFORE analysis (via pandas labels), so every subsequent method is automatically facet-aware — facet-first organization is the interaction model; there is no brushing/linking (static Altair output).

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Build a Corpus-like wrapper over a list of documents exposing: vocab_size, num_words, doc_lengths, most_common(k), n-gram indexes, and document-match queries — a thin abstraction that eliminates boilerplate in repeated EDA.
  2. Implement facet slicing by document-index sets so all Corpus methods work unchanged on subsets; derive facets from existing labels (sentiment, category, time bucket) before any analysis.
  3. Provide both search_document_count and search_document_freq (absolute and relative phrase prevalence) — percentage form makes cross-corpus comparisons possible.
  4. Store n-gram indexes per order (n=2,3,...) lazily computed and cached; expose most_common(k) per order per facet.
  5. Render facet-parallel charts: same chart type + same binning per facet, placed side by side (length histograms pos vs neg); ALWAYS sort categorical axes by value (the unordered-bar-chart bug is the cautionary tale).
  6. Offer log-odds-ratio computation for facet-discriminative vocabulary as a first-class method — it turns "most common per facet" into "most DIFFERENTIAL per facet", the sharper EDA question.
  7. Use a declarative plotting backend (Altair/plotly) inside the library so renders are reproducible and exportable.
  8. Be explicit about gaps: the article honestly lists missing expectations (no word cloud) and under-development issues — library reviews should state coverage limits.
- **Scalability & Constraints:** 5000-document demo; in-memory n-gram indexes grow with corpus size; library-specific API (TextData is early-stage, possibly unmaintained — the patterns transfer, the package may not); no interactive/linked views; no word cloud/advanced text graphics; sentiment labels required for the facet workflow.
- **When to Use / When NOT to Use:**
  - *Use when:* Rapid first-pass EDA on document collections with labeled facets; you want phrase-prevalence queries and per-facet n-gram/length summaries without writing pandas+nltk glue each time; teaching EDA where API brevity matters.
  - *Avoid when:* Production analytics (library maturity is low); large-scale corpora (in-memory indexes); you need rich text graphics (word clouds, networks, topic models — outside its scope); reproducible custom pipelines are required (thin wrappers add an indirection layer with little gain once your own helper module exists — which is itself the durable takeaway: write your own Corpus helper).