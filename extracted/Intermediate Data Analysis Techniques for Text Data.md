---
paper_id: "intermediate-text-eda-pos-sentiment"
title: "Intermediate Data Analysis Techniques for Text Data"
authors: ["Leonie Monigatti"]
year: 2022
doi: ""
# Blog post (TDS Archive / Medium; published 2022-09-13); sequel to "Fundamental EDA Techniques for NLP". Dataset: Women's E-Commerce Clothing Reviews (Kaggle, nicapotato, CC0); balanced subset of 450 five-star + 450 one-star reviews, columns: text + rating.
taxonomy:
  analytic_tasks: [Lexical/Syntactical, Sentiment/Emotion, Comparison, Summarization/Topics]
  visualization_tasks: [Overview, Comparison, Navigation/Exploration]
  domain: [Reviews/Medical, Domain-Agnostic]
  data_source: [Corpora, Document]
  data_properties: [None]
  dimensionality: "2D"
  representation: [Pixel/Area/Matrix, Text]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Fundamental text EDA (character counts, term frequencies, n-grams) treats words as undifferentiated tokens; it reveals WHAT is frequent but not WHICH KIND of word carries the signal (adjectives? verbs?) nor the emotional tone of documents. This "intermediate" tier adds two lightweight NLP-derived features — POS tags and sentiment polarity — turning frequency tables and boxplots into domain insights (e.g., customers complain about FIT, not quality).
- **One-Line Takeaway:** Enrich text EDA with two cheap annotators — POS tagging (frequency-ranked words WITHIN a grammatical category, per label facet) and lexicon sentiment polarity (per-sentence and per-document means, boxplotted per label) — to move from term counts to part-of-speech patterns and tone comparisons across document classes.
- **Framing note (generalizable):** both techniques follow one template: ANNOTATE EVERY TOKEN/SENTENCE with a model output → FILTER/AGGREGATE by category → RANK → PLOT per facet. The annotator is swappable (any POS tagger, any sentiment lexicon); the EDA skeleton stays fixed.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Documents (product reviews); balanced, simplified subset: 900 rows (450 rating==5 positive, 450 rating==1 negative), only text + rating columns — deliberate simplification for teaching.
- **Text Processing & Features:**
  - POS tagging: corpus = list of review texts → `word_tokenize` on the joined corpus → `nltk.pos_tag(tokens, tagset="universal")` (coarse 12-tag universal set — a robust choice across domains, avoiding fine-grained tagset confusion).
  - Category-filtered frequency: keep tokens whose tag == target (e.g., "ADJ") AND not in English stopwords → `Counter.most_common(10)`; repeated per rating class.
  - Sentiment: TextBlob per document; sentence-level polarities via `TextBlob(text).sentences`; document polarity = MEAN of sentence polarities; polarity scale −1 (negative) to +1 (positive); worked examples: "I love the cut" = 0.5, "I hate the color" = −0.8, combined = −0.15 (mean of parts — mixed sentences land near zero); multi-sentence: [0.5, 0.0, 0.5] shows neutral middle sentence.
- **Data Reduction / Layout Math:** token filtering + counting; mean aggregation over sentences; rating-class grouping for comparative plots.
- **Dependencies:** nltk (tokenize, pos_tag), TextBlob, seaborn/matplotlib, pandas — all off-the-shelf; no model training.

### 3. Visual Encoding Specification
- **Primary Metaphor:** "annotated word portraits": words colored/labeled by grammatical role in an example sentence (POS visualization tutorial referenced), and tone as a position on a −1..1 axis per document.
- **Channel Mappings:**
  - *POS-tagged sentence display:* color highlighting per tag category (categorical hue = grammatical class) — a teaching visual that makes the annotation layer visible.
  - *Adjective bar charts (per rating class):* y = word label (categorical), x = frequency; two panels (negative vs positive reviews) — facet-parallel comparison; the insight ("small/fit/big/large" dominate negatives → FIT complaints) comes from reading the category-filtered ranking.
  - *Polarity boxplot:* x = rating class (categorical), y = polarity distribution (−1..1); boxplot chosen to show distribution spread/median, not just means — the sentiment validation chart.
- **Encoding philosophy:** two standard seaborn chart types, but the ANALYTICAL upgrade is in the derived variables (tag-filtered counts; polarity means) — encoding simplicity is a feature for EDA legibility.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** term-frequency tables (fundamental tier) → pick a grammatical category → rank its top words per facet → interpret as domain signal; separately: polarity per document → distribution per rating class → verify that the cheap lexicon agrees with the human labels (boxplot separation validates both the annotator and the labels).
- **Supported Operators:** tag selection (swap ADJ for NOUN/VERB — the recipe is tag-parametric), stopword filtering, most_common(k) depth, facet switching (rating class), sentence-vs-document sentiment granularity.
- **Validation habit:** the sentiment boxplot doubles as a sanity check — if polarity distributions of the two rating classes don't separate, the lexicon or the labels are suspect; the article explicitly confirms expected separation.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Build a balanced, column-minimal subset of the corpus (e.g., 450+450 by label) — EDA on a simplified slice is faster to iterate and clearer to teach; keep the full data for final analysis.
  2. Tokenize and POS-tag with a COARSE tagset (universal POS) to maximize portability across domains and taggers.
  3. Implement a tag-parametric ranking: filter tokens by (tag == T) AND (not stopword), Counter.most_common(k), render a horizontal bar chart per label facet — repeat for each category of interest (ADJ, NOUN, VERB) to profile how each class differs between facets.
  4. Interpret category rankings as DOMAIN hypotheses: adjective dominance about sizes/fit → complaint theme is fit, not quality — the EDA output is a testable claim about user concerns.
  5. Compute sentiment polarity per sentence and per document (mean of sentence polarities); store as a dataframe column.
  6. Boxplot polarity by label facet: expect class separation; treat NON-separation as a red flag for lexicon/label quality — sentiment analysis here is EDA validation, not the end product.
  7. Remember the averaging semantics: document polarity = mean of sentence polarities, so mixed-tone documents compress toward 0 — inspect sentence-level values when a document's polarity seems flat.
  8. Keep annotators swappable (nltk tagger, any spaCy model; TextBlob, any lexicon or transformer) — the pipeline skeleton (annotate → filter → rank → plot per facet) is the durable artifact.
- **Scalability & Constraints:** nltk pos_tag on a joined corpus is slowish and memory-hungry for large corpora (tag per document instead); TextBlob polarity is lexicon-based (English-only, misses sarcasm/context, coarse); mean-of-sentences aggregation hides intra-document tone shifts; balanced subset discards class priors; no interactive views — static seaborn charts.
- **When to Use / When NOT to Use:**
  - *Use when:* Mid-level EDA on labeled text corpora (reviews, tickets, feedback): you want part-of-speech profiles per class and a quick tone check; you need explainable, dependency-light features before modeling; teaching NLP-adjacent EDA.
  - *Avoid when:* Lexicon sentiment is inadequate (irony, domain jargon, non-English) — use a contextual model instead; you need syntactically deep analysis (dependencies, coreference) — POS is coarse; corpus is huge without sampling (per-document tagging cost); the analytic goal is topic discovery rather than class comparison (use topic models — see other cards).