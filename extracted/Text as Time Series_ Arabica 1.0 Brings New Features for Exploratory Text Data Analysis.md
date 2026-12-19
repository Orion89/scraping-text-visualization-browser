---
paper_id: "arabica-timeseries-text-eda"
title: "Text as Time Series: Arabica 1.0 Brings New Features for Exploratory Text Data Analysis"
authors: ["Petr Koráb"]
year: 2022
doi: ""
# Blog post (Towards Data Science / TDS Archive; JSON-LD datePublished 2022-10-20, with an in-text EDIT Jan 2023 noting library updates — original Arabica intro article predates this). Library: "arabica" (pip install arabica). Demo data: 2016 USA presidential election tweets (data.world, public domain); subset of Trump tweets, campaign end through early presidency.
taxonomy:
  analytic_tasks: [Trend/Pattern, Summarization/Topics, Lexical/Syntactical, Comparison, Sentiment/Emotion]
  visualization_tasks: [Overview, Monitoring, Comparison, Navigation/Exploration]
  domain: [Social Media/Twitter, Political Science/Communication, Editorial Media, Domain-Agnostic]
  data_source: [Streams, Corpora]
  data_properties: [Temporal, Time-series]
  dimensionality: "2D"
  representation: [Pixel/Area/Matrix, Line Plot/River, Clouds/Galaxies, Text]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Real-world text is usually collected AS a time series (product reviews tracking quality changes; politicians' statements across the political cycle; central-bank announcements moving markets) — every row carries a date/time column — but EDA of such data is "not a trivial coding exercise": cleaning + n-gram counting + time aggregation + plotting must be re-implemented per project. Arabica packages this into one function call over (text, time) columns.
- **One-Line Takeaway:** Use a (text, time) → aggregated-n-gram-frequencies function with configurable cleaning (numbers/punctuation/multi-language stopwords/custom skip-list), lowercasing, aggregation granularity (daily/monthly/yearly OR ungrouped whole-corpus), and n-gram depth (max_words) to turn any timestamped text corpus into time-resolved frequency tables and charts in one call.
- **Framing note (generalizable):** the library's design encodes a general stance: TIME-SERIES TEXT EDA = cleaning parameters + temporal binning of n-gram counts; the 'ungroup' mode explicitly supports the "first simple EDA before complex analyses" workflow (same output tables, no time dimension).

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Timestamped documents (tweets in the demo: `tweet_text` + `created_at` columns); works with Latin-alphabet languages; standard date/datetime formats accepted (e.g., 2013-12-31, 31-Dec-2013, 2013-12-31 11:46:17).
- **Cleaning operations (parameters):** remove numbers (`numbers=True`), remove punctuation (`punct=True`), lowercasing before analysis (`lower_case=True` — so "Tree" ≡ "tree" for n-gram counting), stopword removal per language from the nltk stopword corpus — MULTI-LANGUAGE lists at once (`stopwords=['english','french','german']`, motivated by multilingual countries/foreign communities), and a custom `skip` list for dataset-specific strings (usernames, hashtags, mangled URL tokens like "httpstco", person names) — an explicit, user-curated noise list.
- **Aggregation & features:** n-gram frequency computation (unigrams, bigrams, trigrams; `max_words` controls depth — demo uses 2, recommends 4–5 for deeper exploration) over a selected period; `time_freq` = 'D' (daily), monthly, or yearly aggregation → time-binned n-gram frequency tables; `time_freq='ungroup'` → whole-corpus descriptive frequencies (no time dimension); results are dataframes, exportable to CSV.
- **Visualization module (added around v1.0):** word clouds, heatmaps, and line plots of unigram/bigram/trigram frequencies; later edits mention sentiment analysis, STRUCTURAL BREAKS analysis, metadata analysis, and customer-satisfaction measurement modules.
- **Data Reduction / Layout Math:** temporal binning (calendar aggregation) + token counting per bin; no dimensionality reduction — the output IS a frequency table per (period, n-gram).

### 3. Visual Encoding Specification
- **Primary Metaphor:** "text vocabulary as weather over time": each n-gram is a trace whose intensity varies across periods — heatmap = calendar of phrase activity; line plots = phrase trajectories; word clouds = period summaries.
- **Channel Mappings:**
  - *Heatmap:* rows/columns = periods × n-grams (matrix view); cell shade = frequency; reads as bursts and seasonality of phrases.
  - *Line plots:* x = time (daily/monthly/yearly bins), y = frequency; one line per selected n-gram — trajectory comparison across phrases.
  - *Word clouds:* frequency-sized phrases for a selected period (summary view, no time axis).
  - *Frequency tables (primary output):* period + n-gram + count — the sortable, exportable substrate all charts render.
- **Encoding cautions stated by the author:** European vs US date formats can silently swap months/days on small datasets — recommend US-style MM/DD/YYYY to avoid mismapped time bins (a data-hygiene warning that directly corrupts every temporal encoding).

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** ungrouped whole-corpus n-grams first (descriptive baseline: what dominates overall) → switch to daily/monthly aggregation (when does each phrase spike?) → increase max_words (4–5) for deeper multi-word phrases in a period of interest → visual module (heatmap/line/cloud) to see bursts → (later modules) sentiment and structural-break analysis on the same series.
- **Supported Operators:** parameter toggles as the interaction surface: aggregation granularity (D/M/Y/ungroup), n-gram depth (max_words), stopword language sets, custom skip-list, cleaning flags; output tables savable as CSV for downstream tools.
- **Exploration guidance:** the demo's narrative — raw messy tweets → cleaned bigram/trigram table reveals post-inauguration communication patterns → deeper n-grams for specifics — models the "clean → aggregate → look → refine parameters" loop; the skip-list is where domain knowledge enters (removing politician names/hashtags so remaining phrases carry signal).

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Assume timestamped text: require (text, time) columns; parse dates explicitly and WARN about day/month format ambiguity (normalize to ISO or US-style before aggregation).
  2. Parameterize cleaning as a reusable call: lower_case → remove digits → remove punctuation → multi-language stopword lists → user-supplied skip-list for corpus-specific noise (usernames, hashtags, URL fragments, names) — document the skip-list as domain knowledge injected into the pipeline.
  3. Compute n-gram frequencies (order 1..max_words) per temporal bin (daily/monthly/yearly) AND in 'ungroup' mode — always offer the no-time baseline for first-pass EDA; export both as tidy tables (period, ngram, count).
  4. Render three complementary views of the same table: heatmap (calendar of phrase activity — bursts/seasonality), line plots (per-phrase trajectories for comparison), word clouds (period-level summaries).
  5. Let max_words be exploratory: start at 2 for overview, raise to 4–5 once a period/theme demands multi-word detail.
  6. For multilingual corpora, union the relevant nltk stopword lists in one pass rather than preprocessing per language.
  7. Extend with derived modules on the same aggregated series: sentiment per period, STRUCTURAL BREAK detection (regime changes in phrase usage), metadata breakdowns — the aggregation table is the single substrate.
  8. Map the method to application frames explicitly: marketing positioning (do "fast delivery"/"good prices" bigrams appear, and do they change over time?), political content analysis (attitudes, fake news, populism over the cycle — cf. Saraisky 2015 media-content-analysis methods), review-quality monitoring.
- **Scalability & Constraints:** Latin-alphabet languages only (nltk stopword coverage); daily aggregation on large corpora produces sparse cells (need min-count thresholds — not addressed); custom skip-lists are manual and dataset-specific; word clouds lose ranking precision; library-era API (arabica_freq signature with many flags) — the PATTERN (clean→bin→count→chart) matters more than the package; no interactive linking between views.
- **When to Use / When NOT to Use:**
  - *Use when:* Any timestamped text corpus (reviews, tweets, statements, announcements) needs fast temporal EDA: phrase-frequency evolution, burst detection, before/after comparisons; multilingual stopword handling; CSV-first workflows feeding other tools.
  - *Avoid when:* Text has no time column (use plain corpus EDA); you need exact phrase counts for publication (use filtered frequency tables, not clouds); non-Latin scripts; real-time streaming (batch aggregation); deep semantic analysis (topics/embeddings) — n-gram frequencies are lexical, not semantic.