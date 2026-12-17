---
paper_id: "email-country-mention-correlation-sentiment"
title: "Analyzing Hillary Clinton's Emails"
authors: ["Vasundhara Dehiya", "Klaus Mueller"]
year: 2016
doi: ""
# PacificVIZ-style poster (Stony Brook University / SUNY Korea); no DOI in papers_bibtex.csv.
taxonomy:
  analytic_tasks: [Entities, Sentiment, Correlation, Trend/Pattern, Prediction, Summarization/Topics]
  visualization_tasks: [Comparison, Trend/Pattern Detection, Region of Interest, Overview, Lookup/Search]
  domain: [Domain-Agnostic]
  data_source: [Corpora, Document]
  data_properties: [Time-series, Network]
  dimensionality: "2D"
  representation: [Pixel/Area/Matrix, Text]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** A large, heavily redacted email corpus (~8k messages) cannot be read manually; analysts need to infer which foreign-policy topics dominated, how countries co-occurred, how sentiment toward each country drifted year by year, and — for redacted emails — predict content features from whatever remains (length, surviving country names).
- **One-Line Takeaway:** Chain four small views — country mention-frequency bars, a diverging country×country co-mention correlation heatmap, year-grouped per-country net-sentiment bars, and a yearly sentiment↔length correlation line — to turn a redacted email corpus into a policy-sentiment narrative and a basis for redaction-content prediction.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Email (content + sender/receiver/timestamp metadata) → country-name entity mentions.
- **Text Processing & Features:** Country-name extraction over email text (database of countries mentioned per unique email); lexicon-based sentiment scoring per email = (# positive terms − # negative terms) restricted to content referring to a given country; email length as a proxy feature. Email-mining caveats acknowledged: short cursory text, spelling/grammar noise, acronyms, HTML tags and attachments must be stripped, class distributions drift over time.
- **Data Reduction / Layout Math:** Frequency counts per country over 7,945 emails (Kaggle-cleaned State Dept release, Aug 2015); pairwise co-mention correlation matrix over the top ~30 countries (values ≈ −0.2..+0.6); per-country per-year aggregation of net sentiment (range ≈ −400..+400); Pearson-style correlation of sentiment vs email length computed per year (2009: 0.011, 2010: −0.367, 2011: 0.841, 2012: 0.949).

### 3. Visual Encoding Specification
- **Primary Metaphor:** Four-panel visual-analytics poster: "who is talked about" (bars) → "who is talked about together" (matrix) → "how they feel about it, per year" (grouped bars) → "can we predict redacted content" (line).
- **Channel Mappings:**
  - *Spatial X / Y:* Bar charts — X = categorical country order (alphabetical/frequency), Y = frequency or net sentiment; heatmap — X/Y = the same country list on both axes (lower-triangle layout to avoid duplicated pairs), x labels rotated 45°; line plot — X = year, Y = correlation coefficient.
  - *Color (Hue / Saturation / Luminance):* Diverging heatmap scale — red/hatched = negative correlation, cyan = near-zero, blue (darker = stronger) = positive; single highlight color (yellow) for the max-frequency country (Iran); year-coded bar colors (orange 2009, yellow 2010, green 2011, brown 2012).
  - *Size / Area / Width:* Bar height = frequency / net sentiment magnitude; bar value labels printed on top for exact reading.
  - *Shape / Glyph / Texture:* Hatching distinguishes the negative-correlation region; grouped (side-by-side) bars within each country separate years.
  - *Links / Containment:* Not applicable (no graph view); correlation matrix cells act as implicit links between country pairs.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Static poster-style overview (no live interaction described): frequency bars rank topical importance (Iran 119, Iraq 118, Afghanistan 103, China 97, Pakistan 89); the heatmap reveals co-discussion structure (strong positives Korea–Japan, Afghanistan–Iraq; Iran/Iraq positively correlated with many countries; Honduras, Qatar, Cuba negatively correlated with almost everything = discussed in isolation); year-grouped sentiment bars expose per-country drift; the correlation line marks the 2010→2011 turning point.
- **Supported Operators:** Visual querying by scanning (find max/min bars, extreme heatmap cells); cross-view reasoning (heatmap + length together to guess a redacted email's country topic and sentiment); year filtering is implicit via the per-year color groups.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Extract a salient entity type from email text (here: country names) and build a mention database per unique email; respect email-specific noise (strip HTML/attachments, tolerate short informal text).
  2. View 1 — rank entities by mention frequency (bar chart, highlight the max).
  3. View 2 — compute pairwise co-mention correlations over the top-N entities; render a lower-triangle heatmap with a diverging scale (negative hatched, neutral light, positive saturated); interpret isolated-vs-coupled entities (near-universal negative correlation = discussed alone).
  4. View 3 — lexicon sentiment per email (positive terms − negative terms) aggregated per entity per year; grouped bars colored by year to expose drift and sparse-year artifacts.
  5. View 4 — test whether a cheap surviving feature (email length) correlates with sentiment per year; plot the yearly correlation as a line to find structural turning points.
  6. Use the correlation evidence to justify predicting redacted content from partial signals (length + surviving entity names).
  7. Anchor sentiment spikes to external world events for narrative validation (2009 India defense pact ↔ positive sentiment; 2010 Israel policy condemnation ↔ negative sentiment).
- **Scalability & Constraints:** Poster format — no interactive refinement; lexicon sentiment is crude for diplomatic nuance; correlation≠causation for redaction prediction (length–sentiment correlation emerged only in 2011–2012, may be a release artifact); sparse years (2011–2012) undermine statistics; 30-country matrix is small enough to render exhaustively (no sorting/clustering of axes described).
- **When to Use / When NOT to Use:**
  - *Use when:* You have a moderate email/document corpus with heavy redaction or missing fields and need quick geopolitical/thematic triage: frequency + co-occurrence + sentiment-over-time + a predictable proxy feature; stakeholder posters where each view answers one question.
  - *Avoid when:* You need deep semantic understanding (irony, negation, stance) beyond lexicon counts; entity lists are large (matrix clutter without axis reordering); the corpus is streaming (no incremental design); precise causal claims about redacted content are required.