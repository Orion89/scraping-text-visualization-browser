---
paper_id: "news-corpus-climate-coverage-hypothesis-testing"
title: "Tutorial: Text Analysis in Python to Test a Hypothesis"
authors: ["Cindi Thompson"]
year: 2019
doi: ""
# Blog post (Dataquest; published 2019-05-16). Dataset: Kaggle news corpus (Andrew Thompson) — 142,000+ articles, 15 US news outlets, mostly 2016-2017, three CSVs. Further reading: Olteanu et al. 2015 (ICWSM, climate-change coverage in news vs social media).
taxonomy:
  analytic_tasks: [Comparison, Trend/Pattern, Summarization/Topics, Lexical/Syntactical, Classification]
  visualization_tasks: [Overview, Comparison, Monitoring, Navigation/Exploration, Region of Interest]
  domain: [Editorial Media, Political Science/Communication, Climate/Environment]
  data_source: [Corpora, Document]
  data_properties: [Temporal, Hierarchical, Network]
  dimensionality: "2D"
  representation: [Pixel/Area/Matrix, Text, Line Plot/River]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** People suspect important subjects (e.g., climate change) get too little news coverage, but testing such suspicions requires connecting TEXT CONTENT to OUTLET-LEVEL METADATA (ownership, political leaning) with proper statistics — a workflow most tutorials skip (they stop at word counts). The article demonstrates the full arc: hand-collected metadata → corpus EDA on text properties → keyword-regex topic detection → proportional comparison → formal hypothesis testing with confidence intervals on proportion DIFFERENCES.
- **One-Line Takeaway:** To test whether text-content prevalence differs across document groups, combine three layers: (1) a curated metadata table (ownership type, political slant) joined to the corpus, (2) regex-based topic detection with ambiguity guards, and (3) confidence intervals on the difference of proportions (baseline-adjusted), where excluding zero = statistically significant difference — yielding publishable findings like "right-leaning outlets cover climate change ~2pp less; corporations/LLCs less than non-profits".
- **Framing note (generalizable):** the tutorial's pedagogy is "text analysis as hypothesis testing": every text-derived quantity (topic-flag boolean, proportion) exists to feed a statistical comparison; EDA (lengths, unique words, stopwords-filtered frequencies) is framed as corpus validation, not the endpoint.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Documents (news articles): Kaggle corpus of 142,000+ articles from 15 outlets (Atlantic, Breitbart, Business Insider, Buzzfeed News, CNN, Fox News, Guardian, National Review, NY Post, NYT, NPR, Reuters, Talking Points Memo, Washington Post, Vox), mostly 2016–2017; three CSVs with columns [id, title, publication, author, date, year, month, url, content]; combined into one DataFrame.
- **Hand-collected metadata (the crucial human layer):** per-outlet OWNERSHIP (independent / non-profit / corporate / private-LLC; e.g., Guardian→Scott Trust Ltd; NYT→NYT Company; WaPo→Bezos's Nash Holdings; NPR→non-profit; Atlantic→Emerson Collective non-profit) and POLITICAL LEANING (left / center / right, sourced from Wikipedia, outlet pages, allsides.com, mediabiasfactcheck.com) — assigned via dictionary lookup creating a `bias` column; sensitivity variant re-assigns Business Insider, NY Post, NPR to "center" because slant assignment is subjective.
- **Text EDA features:** cleaning = punctuation removal + lowercasing (no syntactic analysis needed); `tokenized` column; `num_wds` (word count) and `uniq_wds` (unique words via Python SET — set semantics taught explicitly: duplicates dropped); empty-article removal (zero-word articles); distributions of both measures (word counts skewed; unique-word counts closer to Gaussian); groupby(publication) aggregations (counts, means of both measures); corpus-wide word frequency via collections.Counter with NLTK English stopword removal; `most_common(k)` — artifact discovery: "u" ranks among top words (from U.S./U.N. acronyms), accepted as a known exploration artifact rather than over-cleaned.
- **Topic detection (regex, not models):** deliberate choice of KEYWORD REGEX over clustering/topic modeling for simplicity; ambiguity discipline: avoid "environment"/"sustainability"/bare "climate" (polysemous); pattern design: stem "chang" followed by "climate" within 1–5 words OR reverse order, implemented with `(?:\w+\W+){1,5}?` gap quantifier and `|` alternation; function TESTED against real mentions and false-positive contexts ("change" in other senses) before use; output = boolean column `cc_wds` per article.
- **Statistical layer:** raw counts are invalid for comparison (outlets publish different volumes) → PROPORTIONS: cc-flag sum ÷ total articles per group; corpus baseline 3.1%; null hypothesis H0: population proportions equal between groups (e.g., Left vs Right); 95% CONFIDENCE INTERVAL on the difference p1−p2 = point estimate ± critical value × standard error (helper functions for each piece); decision rule: interval excluding zero → reject H0; explicit note correcting a common misunderstanding about significance testing; results: Left−Right CI [1.8%, 2.1%] (significant); LLC vs corporation [0.3%, 0.7%] (significant); non-profit vs LLC [0.6%, 1.2%] (significant); private vs non-profit [−0.3%, 0.5%] (contains zero → NOT significant); ownership groups: LLC, corporation, non-profit, private.

### 3. Visual Encoding Specification
- **Primary Metaphor:** "corpus vitals then group comparisons": bar charts of article volume per outlet (sorted by name to reproduce the source chart, then re-sorted by count to see data provenance), histogram distributions of text properties, and sorted proportion bars per outlet/group — each chart answering one EDA or hypothesis question.
- **Channel Mappings:**
  - *Article-count bar chart:* x = publication (categorical), y = article count; two sort orders = two readings (lookup-by-name vs magnitude-ranking).
  - *Word-count / unique-word histograms:* x = binned counts, y = articles; skewness reading guides whether means are outlier-driven (explicit motivation for visualizing distributions rather than trusting averages).
  - *Groupby bar charts:* x = publication or bias group, y = aggregated measure (count, mean words, mean unique words) — text properties compared across outlets.
  - *Most-common-words list:* rank-ordered frequency after stopword removal (textual, not charted) — corpus vocabulary sanity check.
  - *Coverage-proportion bars:* x = outlet/group, y = proportion of climate-change articles; sorted by value for immediate ranking (Vox 8% max → NY Post 0.7% min); baseline 3.1% as reference line context.
  - *Confidence intervals (computed, charted per comparison):* interval on proportion difference per group pair; zero-exclusion as the significance visual.
- **Encoding philosophy:** plain pandas/matplotlib bars and histograms throughout; the analytical value is in the DERIVED quantities (proportions, CIs), not the chart forms.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** reproduce the dataset's own summary chart (verify nothing missing) → merge/inspect structure (publication names, year range via value_counts) → clean and measure text properties (lengths, diversity, empties) → group comparisons by publication → corpus vocabulary (Counter + stopwords) → define topic flag with tested regex → proportions per outlet with baseline → formal tests per group pair with CIs → sensitivity analysis (re-slanted bias variant). Each stage gates the next: EDA validates the corpus before hypothesis testing touches it.
- **Supported Operators:** sorting toggles (name vs value), groupby re-aggregation, stopword filtering, regex pattern refinement (tested against false positives), group re-definition (center-bias variant), pairwise CI computation with helper functions.
- **Validation habits:** regex function tested on examples before batch application; zero-word articles removed and the effect on means re-measured; distribution plots checked before relying on averages; subjective metadata stress-tested via an alternative assignment — a rare and commendable sensitivity practice for a tutorial.
- **Findings narrative:** right-leaning sources cover climate change less (significant); corporations and LLCs less than non-profit/private outlets (significant for LLC/corp vs non-profit pairs; private vs non-profit not significant); overall coverage low (3.1% baseline) — matching the initial suspicion that motivated the hypothesis.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Start from a suspicion ("outlet type X covers topic Y less") and write it as a FORMAL null hypothesis about population proportions before touching data; collect the group-defining metadata by hand (ownership, slant) with cited sources (Wikidata/Wikipedia, bias-rating sites) — this human layer is what turns text analysis into a testable study.
  2. Merge multi-file corpora into one DataFrame; verify against the source's own summary chart (article counts per outlet) to catch missing data early.
  3. Run corpus-validation EDA: cleaning (lowercase, punctuation), length and unique-word (set-based) distributions, empty-document removal, groupby aggregates per outlet, stopword-filtered frequency lists — accept minor artifacts ("u" from acronyms) instead of over-cleaning when the hypothesis doesn't depend on them.
  4. Detect the topic with a TESTED regex, not a model, when the concept is lexically identifiable: use stems with bounded-gap alternation ("chang … climate" within 1–5 words in either order), explicitly exclude ambiguous keywords ("environment", "sustainability", bare "climate"), and validate matches against true and false examples before batch-applying; store the result as a boolean column.
  5. Convert to PROPORTIONS per group (flag sum ÷ group size) — never compare raw counts across unequal-volume groups; compute the corpus-wide baseline proportion as a reference.
  6. Test pairwise group differences with 95% confidence intervals on p1−p2 (point estimate ± critical value × standard error); decision rule: zero excluded → significant; report every pair, including NON-significant ones (private vs non-profit) — the null result is part of the finding.
  7. Stress-test subjective group assignments with a sensitivity variant (re-slant borderline outlets to "center") and report whether conclusions survive.
  8. Chart each stage minimally: sorted bars for rankings, histograms before trusting means, proportion bars against baseline, CI plots per comparison.
- **Scalability & Constraints:** regex keyword detection has recall limits (misses articles ABOUT climate change without the phrase — topic models/clustering would catch more, as the article acknowledges); hand-collected metadata doesn't scale beyond ~15 outlets; proportion CIs assume independent articles (same-outlet correlation could inflate significance); date handling kept as floats (temporal analysis deferred); no multiple-testing correction across the many pairwise comparisons; single-topic focus.
- **When to Use / When NOT to Use:**
  - *Use when:* Testing whether a lexically-identifiable topic's coverage/prevalence differs across document groups (outlets, departments, platforms, time periods); you can hand-curate group metadata; you need statistically honest comparisons (CIs, baselines, sensitivity checks) rather than raw count rankings; teaching the full text-analysis-to-hypothesis arc.
  - *Avoid when:* The topic has no reliable lexical signature (use topic modeling + classification instead); groups number in the hundreds (metadata curation won't scale — use automatic classification); per-document prediction is the goal (supervised learning); temporal dynamics are the question (dates were deprioritized here); publication requires multiple-testing rigor (add corrections).