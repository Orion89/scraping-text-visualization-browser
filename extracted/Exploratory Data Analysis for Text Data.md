---
paper_id: "text-eda-practitioner-pipeline"
title: "Exploratory Data Analysis for Text Data"
authors: ["Yonatan Hadar"]
year: 2020
doi: ""
# Blog post (BigPanda Engineering, Medium; published 2020-03-17). CRISP-DM-framed EDA review with Python code. Dataset: Donald Trump tweets (Kaggle).
taxonomy:
  analytic_tasks: [Summarization/Topics, Lexical/Syntactical, Trend/Pattern, Entities, Sentiment/Emotion, Comparison]
  visualization_tasks: [Overview, Comparison, Monitoring, Navigation/Exploration]
  domain: [Social Media/Twitter, Political Science/Communication, Domain-Agnostic]
  data_source: [Streams, Corpora, Document]
  data_properties: [Temporal, Time-series, None]
  dimensionality: "2D"
  representation: [Pixel/Area/Matrix, Text, Line Plot/River]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** A data scientist following CRISP-DM starts a text project with EDA, but the standard tabular EDA toolkit (histograms, bar plots, correlation matrices, scatter plots) has no direct text equivalent — the practitioner's question is: WHAT are the standard EDA moves when the main data type is raw text? The article reviews a concrete, ordered pipeline of text-EDA methods with runnable code, motivated by a real onboarding situation (BigPanda incident data, demonstrated on Trump tweets).
- **One-Line Takeaway:** Run a staged text-EDA pipeline — eyeball raw samples first, then length distributions and term/bigram frequencies, then unknown-word coverage against a dictionary, then engineered features (hashtags/entities/sentiment) reusing tabular charts, then LDA topic modeling with per-topic time-series resampling — to decide preprocessing, feature representation, and model choices BEFORE training anything.
- **Framing note (generalizable):** the pipeline is explicitly a DECISION pipeline: each step outputs evidence for an engineering decision (length → representation/model choice; unknown words → tokenizer/stemmer/embedding-dictionary compatibility; topics → semantic features; topic×time → anomalies and seasonality).

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Short documents / stream items (individual tweets; Kaggle Trump-tweet dataset with Date column); preprocessing observed in the raw: hashtags, @-usernames, URLs to remove.
- **Step 0 — LOOK AT THE DATA first:** read examples and ask fixed questions: does text need special preprocessing? special characteristics? are labels derivable from text or do they need domain knowledge? visible patterns? connections to other variables? (In the demo: Twitter artifacts — hashtags, usernames, many URLs.)
- **Step 1 — Text length statistics:** word-count per tweet (`str.split().apply(len)`) → `describe()` + histogram; findings drive representation choices: TF-IDF too sparse for short texts; average Word2Vec too noisy for long texts; LSTM > vanilla RNN on long texts (average 17 words; <10% under 5 words here).
- **Step 2 — Term frequencies:** CountVectorizer with English stop words PLUS domain-specific ones (e.g., 'com', later 'http'/'https'); top-50 unigrams (campaign vocabulary: Trump, Hillary, America, vote, poll) then top-50 BIGRAMS via `ngram_range=(2,2)` — bigrams reveal signature phrases ("crooked Hillary", "failing NYTimes") and competitor mentions (Hillary Clinton, Ted Cruz, Marco Rubio), which already hint at differential sentiment toward entities.
- **Step 3 — Unknown-word analysis:** external English word list (dwyl/english-words); clean text (drop @/# tokens, strip non-alphanumerics, lowercase); count tokens NOT in the list, sort by frequency; decisions it feeds: add frequent-but-uninformative tokens to domain stop words; names/bigrams fused → smarter tokenizer needed; stemming/lemmatization can reduce unknowns; CRITICAL when using pre-trained embeddings/networks — compare corpus vocabulary against the pre-trained resource's dictionary.
- **Step 4 — Feature engineering:** extract structured features from text (regex hashtag extraction → frequency → bar chart); the principle: once text yields FEATURES, all tabular EDA charts become applicable again; entity types and sentence sentiment are near-universal extractable feature families.
- **Step 5 — Topic modeling (ML-based EDA):** LDA (sklearn LatentDirichletAllocation; text says 10 topics, code instantiates 20) over CountVectorizer docs; print top-10 words per topic (readable themes: competitors, rallies, campaign phrases); assign each document its argmax topic; plot normalized topic-frequency bar chart; sample raw documents from any topic for qualitative validation.
- **Step 6 — Text × time-series coupling:** parse dates, set as index; per topic, `resample('7D').size().plot()`; read anomalies (topic #0: bursts >30 tweets/week May–August) and structures (topic #7 "radio and TV": drastic April drop then gradual rise to November — matching the two election periods); suggested extensions: time-series anomaly detection and clustering on topic streams.
- **Data Reduction / Layout Math:** CountVectorizer sparse matrices, LDA decomposition, weekly resampling aggregation, frequency tables.

### 3. Visual Encoding Specification
- **Primary Metaphor:** "text becomes structured data, then structured-data charts": every chart here is a repurposed tabular idiom applied to text-derived features — the innovation is the FEATURE EXTRACTION layer, not new chart types.
- **Channel Mappings:**
  - *Length histogram:* x = word-count bins, y = tweet counts; used as a representation/model selection instrument.
  - *Frequency tables (top-N unigrams/bigrams):* rank order = frequency; domain stop-word list is the filter knob; bigram tables double as entity-attitude signals.
  - *Unknown-word table:* rank = out-of-vocabulary frequency; the gap between corpus vocabulary and reference dictionary is the measured quantity.
  - *Hashtag bar chart:* x = hashtag category, y = count (top-20) — engineered feature fed to a standard bar chart.
  - *Topic-word lists:* per-topic top-10 words, rank = LDA weight — textual "legend" for each cluster.
  - *Topic-frequency bar chart:* normalized share per topic (argmax assignment) — corpus-level topic composition.
  - *Topic×time line plots:* one line per topic; x = week (7D resample), y = tweet count; spikes = anomalies, troughs/ramps = seasonal structure; small-multiples layout (one plot per topic) keeps comparisons honest.
- **Encoding philosophy:** no exotic encodings — the lesson is that text EDA is 90% feature engineering + 10% standard charts, and that per-topic small multiples are the right time-series decomposition.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** raw samples (qualitative feel) → aggregate statistics (length, frequencies) → vocabulary coverage → engineered features → semantic grouping (LDA topics) → per-topic drill-down: topic composition chart → pick a topic → sample its raw documents (`data[data.topic==0].Tweet_Text.sample(5)`) → topic time series → spot anomaly week → (implied) return to raw tweets of that week. The chain aggregates and disaggregates between MODEL OUTPUT and RAW TEXT at every level.
- **Supported Operators:** domain stop-word filtering (iteratively refined as unknown-word analysis reveals http/https); n-gram range switching (unigram↔bigram tables); topic-count selection; per-topic document sampling; time resampling granularity (weekly); anomaly and seasonality reading across topic lines.
- **Validation habits:** printed topic words checked against expected campaign themes; sampled documents inspected per topic; time patterns cross-checked against domain knowledge (election calendar) — every statistical view is anchored by raw text or domain facts.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Start by reading raw samples and answering a fixed question list (preprocessing needs? artifacts like mentions/hashtags/URLs? label derivability? patterns? links to other columns?) — before any code.
  2. Compute word-count length distribution (describe + histogram); map the result to representation decisions (TF-IDF sparsity for short texts, averaging noise for long texts, RNN/LSTM choice) and record the decision.
  3. Rank unigrams and bigrams with CountVectorizer using english + DOMAIN stop words; treat bigram tables as phrase/entity-attitude discovery (signature phrases, named competitors).
  4. Build an out-of-vocabulary report against an external word list; feed three decisions: extra stop words, tokenizer upgrade (fused names/phrases), stemming/lemmatization; if pre-trained embeddings will be used, diff corpus vocabulary against the model's dictionary.
  5. Engineer a few structured features (regex entities like hashtags, NER types, sentiment scores) and re-use ordinary bar/histogram charts on them — feature extraction is what reconnects text to the tabular EDA toolbox.
  6. Fit LDA with a generous topic count; print top-k words per topic as topic labels; assign argmax topic per document; chart normalized topic shares; sample raw documents per topic for qualitative sanity checks.
  7. If timestamps exist: per-topic weekly resample line plots (small multiples); read bursts as anomalies and ramps/troughs as seasonal structure; validate against domain calendar; extend with anomaly detection / series clustering on topic streams.
  8. Keep every aggregate view one click away from raw text (topic → sampled documents); EDA credibility comes from this aggregation↔raw-text loop.
- **Scalability & Constraints:** CountVectorizer/LDA scale fine to hundreds of thousands of short documents; small corpora make topic word-lists noisy; LDA topic count is a judgment call (10 vs 20 inconsistency in the article itself); argmax topic assignment discards mixed-topic documents; unknown-word analysis depends on the reference dictionary's coverage (dwyl list is plain English — social media jargon inflates OOV); no interactive/linked views — static charts and tables; tweet-era platform artifacts (URLs, mentions) require per-platform cleaning rules.
- **When to Use / When NOT to Use:**
  - *Use when:* Starting any new text-mining project (tweets, tickets, reviews, logs) and you need fast decisions on preprocessing, representation, and model class; you want interpretable semantic features (topics) before ML; data has timestamps and you must relate text volume/content to time.
  - *Avoid when:* You need publication-grade visual analytics (this is a terminal + matplotlib EDA routine); the text is very long per document (length-dependent steps assume short samples; use document-level pipelines instead); the question is about individual documents' meaning rather than corpus structure; deep linguistic analysis (syntax, coreference) is required — the pipeline is vocabulary/statistics-level.