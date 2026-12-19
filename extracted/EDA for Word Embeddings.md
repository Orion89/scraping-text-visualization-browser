---
paper_id: "glove-embeddings-eda-techniques"
title: "Diving into Word Embeddings with EDA"
authors: ["Harys Dalvi"]
year: 2023
doi: ""
# Blog tutorial (TDS Archive / Medium); filename slug "EDA for Word Embeddings"; year estimated (TDS Archive era, post-2023). Dataset: GloVe 6B.300d (Pennington et al. 2014); bias method follows Bolukbasi et al. 2016. Full code: github.com/crackalamoo/glove-embeddings-eda.
taxonomy:
  analytic_tasks: [Summarization/Topics, Clustering, Lexical/Syntactical, Trend/Pattern, Comparison, Uncertainty]
  visualization_tasks: [Overview, Clustering/Classification, Navigation/Exploration, Region of Interest, Comparison]
  domain: [Domain-Agnostic, Scientific Articles]
  data_source: [Corpora]
  data_properties: [None, Network]
  dimensionality: "2D"
  representation: [Node-Link, Pixel/Area/Matrix, Text, Glyph/Icon]
  alignment: [Metric-dependent]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** EDA is standard for tabular data (house prices etc.) but there is no comparable routine for WORD EMBEDDINGS — the highest-dimensional "hottest" dataset type (300-d GloVe vectors over 40K+ words). Without EDA, users treat embeddings as black boxes: they don't know what directions encode, what biases the corpus injects, whether similarity behaves sanely, or whether low-dimensional projections are even readable. The article builds the EDA playbook for embedding spaces: similarity metrics, analogy vector arithmetic, magnitude inspection, bias probes, clustering, PCA, and covariance — treating the embedding matrix as the dataset.
- **One-Line Takeaway:** Apply a fixed battery of vector-space diagnostics (nearest-neighbor sanity checks, analogy arithmetic, magnitude histograms, concept-direction bias tests, k-means cluster reading, PCA loadings, covariance heatmap) to ANY word-embedding matrix before training downstream models — the structure, biases, and redundancy of the space become visible and auditable.
- **Framing note (generalizable):** the embedded "dataset" is the embedding file itself (word → 300 components); every technique is plain linear algebra + sklearn + matplotlib, no deep learning needed. The pedagogy — ask a question, compute a vector quantity, INSPECT the top/bottom words to interpret — is the transferable unit.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Pre-trained word embeddings: glove.6B.300d.txt (word + 300 space-separated components per line), derived from 6B tokens of Wikipedia+news co-occurrence; top 10% of lines loaded (`//10`) for noise reduction/speed → 40,000 embeddings.
- **Text Processing & Features:** no NLP beyond loading — the embeddings ARE the features; similarity quantified two ways: EUCLIDEAN DISTANCE (Pythagorean) and COSINE SIMILARITY (angle; 1=self, −1=opposite, 0=orthogonal), implemented directly in NumPy; nearest/farthest word lookup functions with a `reverse` option (needed because higher Euclidean distance = LOWER similarity).
- **Derived structures:**
  - Concept direction: masculinity vector = average of difference vectors (he−she, man−woman, …) — the mean-difference construction from Bolukbasi et al. 2016.
  - Cluster assignment: k-means (sklearn) with k=300 over the 40K vectors.
  - PCA: sklearn PCA → components (directions of maximal variance) + 2-D projection.
  - Covariance: 300×300 feature covariance matrix; "loadings" probed as cosine similarity to basis vectors (zero vector with one in the component position), INCLUDING the reversed direction.
- **Data Reduction / Layout Math:** k-means clustering (non-deterministic — different runs differ), PCA projection to 2 axes, covariance heatmap as a matrix view.

### 3. Visual Encoding Specification
- **Primary Metaphor:** "the embedding space as a map you interrogate": words are points; questions are asked with vector operations; answers come back as WORD LISTS (top-10 nearest/farthest, largest/smallest magnitude, most masculine/feminine, cluster members, component extremes) plus two chart types — histograms and a covariance heatmap — and one scatter projection.
- **Channel Mappings:**
  - *Nearest-neighbor lists (text output):* rank order = similarity rank; reverse mode exposes the ANTIPODES (least similar words) — a cheap uncertainty/negative-space probe.
  - *Magnitude histogram:* x = vector norm (Euclidean distance from zero vector), y = frequency; distribution ≈ normal; range 2.6–17.
  - *PCA 2-D scatter:* x/y = first two principal components; COLOR = k-means cluster id — the overlay is the key encoding decision (cluster structure vs variance axes); result honestly judged "a total mess" except two pockets: NAMES cluster near the top, DECIMAL NUMBERS form a distinct blob bottom-left.
  - *Component interpretation:* per-component word list with positive vs negative loadings (e.g., component 9: positive ↔ Middle Eastern/South Asian/Southeast Asian terms, negative ↔ North American/British terms; component 3: decimal numbers; component 8 similar).
  - *Covariance heatmap (matrix view):* rows/columns = embedding dimensions; cell shade = covariance; strong self-correlation diagonal expected; near-uniform blank field = dimensions nearly uncorrelated (a GOOD sign — little redundancy); one notable off-diagonal: components 9 & 276, covariance 0.308.
- **Interpretation discipline:** every quantitative result is anchored by printing the actual associated words — the visual/table is only a prompt; the WORDS are the evidence (e.g., covariance 0.308 means nothing until reversed-direction loadings reveal both components track function words + ubiquitous numbers).

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** no linked interactive views; the exploration loop is computational: (1) pick a word → list 10 nearest and 10 farthest vectors (sanity check: does "Boston Red Sox" appear under an unrelated word? does verb "share" behave like a verb? — NO, revealing corpus usage artifacts); (2) pick a concept pair → build difference vector → rank "most masculine/feminine"; (3) pick a word → print its whole k-means cluster + nearest/farthest clusters (bird cluster → DISEASE words, because the corpus discusses bird flu — a corpus-bias discovery with no visual cue); (4) pick a PCA component → read extreme-loading words on both poles; (5) covariance outlier → trace to basis-vector similarities in both directions.
- **Supported Operators:** similarity ranking with reverse (both poles of the space), cluster inspection with cluster-distance context, component loading inspection with sign-reversal, bias hypothesis testing (nurse–man vs nurse–woman cosine gap: large; calibrated against a reference pair — 0.45 ≈ cat–leopard similarity), magnitude distribution checking (histogram; Q-Q plot suggested for rigor).
- **Negative-result reporting as a feature:** several probes FAIL (naive analogy king−man+woman fails under cosine: queen 0.78 vs king 0.66; aunt/uncle 0.7348 vs 0.7344 barely better; works only with Euclidean+reverse; 2-D PCA projection unreadable) — the article keeps them, teaching that EDA also documents what does NOT work.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Load any embedding file (word, d components) — subsample (e.g., top 10% or a frequency filter) when 40K+ vectors slow exploration.
  2. Implement cosine similarity and Euclidean distance in NumPy; build nearest/farthest-k lookup with a reverse flag; run SANITY probes on a handful of known words — semantic plausibility check of the whole space.
  3. Test analogy arithmetic (A − B + C) under BOTH metrics; report similarity scores for expected vs actual winners; if naive arithmetic fails, note the metric sensitivity instead of abandoning the probe.
  4. Compute vector norms; rank largest/smallest; histogram the norms (expect common words at LOW magnitude, specific/rare words at HIGH); interpret extremes by printing words.
  5. Build concept directions as mean-difference vectors over curated contrast pairs; rank corpus words by projection; run a BIAS TEST with a theoretically neutral word (similarity to both poles should be equal — measure the gap and calibrate against a known unrelated pair).
  6. Run k-means (choose k generously, e.g., ~300 for 40K words); write an inspector: given a word, print its cluster members + nearest/farthest clusters; expect corpus-usage surprises (topic-shifted senses) and non-determinism across runs.
  7. Fit PCA; for each of the first ~10 components, print top positive and top negative loadings as word lists — components become interpretable concepts (geography, number formats, …).
  8. Project to 2-D, color by cluster; judge readability honestly — often only a few pockets (names, numbers) are interpretable; do not present the scatter as a semantic map.
  9. Compute the feature covariance matrix; render as heatmap; near-blank = low redundancy (dimensionality could be reduced); investigate every off-diagonal outlier by printing loadings in BOTH sign directions before concluding.
  10. Always pair every number with its WORD EVIDENCE (top/bottom lists) — in embedding EDA the tables/heatmaps are navigation, the words are the findings.
- **Scalability & Constraints:** sklearn k-means/PCA on 40K×300 is fine (GBs of RAM/disk); the //10 subsample trades coverage for speed; k-means non-determinism requires fixed seeds for reproducibility; 2-D PCA of 300-d embeddings is mostly uninterpretable (only pockets); bias-direction construction depends on curated contrast pairs (quality of pairs bounds findings); GloVe-specific quirks (verb "share" behaving oddly) warn that results reflect corpus, not language, in general; no interactive/linked visualization — everything is terminal/report style.
- **When to Use / When NOT to Use:**
  - *Use when:* You inherited or selected an embedding matrix and must understand its structure, sanity, biases, and redundancy before fine-tuning or retrieval work; you need cheap, model-agnostic diagnostics; you want to teach linear-algebra intuitions about semantic spaces.
  - *Avoid when:* You need a production EDA dashboard (these are one-shot analyses); embeddings are contextual/transformer-based and dynamic per-token (static-file assumptions break); the research question requires formal bias METRICS rather than exploratory inspection (cite dedicated debiasing literature); visual deliverables for stakeholders are required (text-list EDA doesn't present well without added rendering).