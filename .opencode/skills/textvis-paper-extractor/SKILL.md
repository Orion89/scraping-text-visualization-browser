---
name: textvis-paper-extractor
version: 1.0.0
license: MIT
description: "Extract generalizable visual encodings, NLP feature pipelines, interaction patterns, and reusable design takeaways from academic text visualization papers into standardized structured records. Use when processing PDFs from the TextVis survey or information visualization literature to build a knowledge base for exploratory text analysis agents."
---

# TextVis Paper Extractor: Distill Visualization Papers into Reusable Design & Data Patterns

This skill extracts actionable, generalizable knowledge from academic papers on text visualization and visual text analytics. Instead of summarizing academic prose, it isolates the **data transformation pipeline**, **visual encoding rules**, **interaction idioms**, and **decision heuristics** so an AI agent can later apply them to new datasets.

## Extraction Rules

1. **Ground strictly in the attached Markdown or PDF file.** Do not invent metrics, datasets, or algorithms not present in the paper.
2. **Translate visual metaphors into concrete mappings.** Specify which data variable maps to which visual channel (position X/Y, color hue/luminance, size/area, connection/edge, glyph shape, spatial proximity).
3. **Abstract away domain-specific noise.** Extract the specific domain used in the paper (e.g., medical reports, tweets), then explicitly formulate how the technique generalizes to arbitrary text corpora.
4. **No ASCII diagrams.** Describe layouts and data flows using structured bullet points.
5. Write the result directly to disk using your file-writing tool, placing it in a folder with an appropriate name; in the chat, simply respond with a one-line log, for example: `[OK] paper_id.md generated`.

## Four-Pass Reading Protocol

- **Pass 1 (Abstract, Intro & Teaser Figure):** Identify the core analytic problem, target user goal, and primary visual metaphor.
- **Pass 2 (Data & NLP Pipeline):** Extract preprocessing steps, text representations (TF-IDF, n-grams, topic models, embeddings, POS tags, sentiment scores), and dimensionality reduction or clustering methods. You can make use of the image descriptions from the original paper, which begin with the phrase "The figure is..." and follow a text indicating the type of image—a text that itself starts with the label "[Figure Type]".
- **Pass 3 (Visual Encoding & Interaction):** Map data attributes to visual channels. Extract layout alignment (radial, linear, matrix, metric-dependent) and interactive operators (filtering, brushing & linking, semantic zoom, focus+context).
- **Pass 4 (Evaluation, Case Studies & Limitations):** Capture scalability limits (max documents/tokens before visual clutter), failure modes, and validated insights.

## Required Output Format

For each paper, output **ONLY** a valid Markdown block containing a structured YAML/JSON metadata header followed by concise technical sections. Write the result directly to disk using your file-writing tool, placing it in a folder with an appropriate name; in the chat, simply respond with a one-line log, for example: `[OK] paper_id.md generated`. Follow this exact schema:

```markdown
---
paper_id: "kebab-case-technique-name"
title: "Exact Paper Title"
authors: ["Author 1", "Author 2"]
year: 2013
doi: "10.xxxx/xxxxx"
taxonomy:
  analytic_tasks: []        # Choose from: [Summarization/Topics/Entities, Discourse, Sentiment, Event, Trend/Pattern, Lexical/Syntactical, Relation/Connection, Translation/Alignment]
  visualization_tasks: []   # Choose from: [Region of Interest, Clustering/Classification, Comparison, Overview, Monitoring, Navigation/Exploration, Uncertainty]
  domain: []                # Choose from: [Social Media, Communication, Patents, Reviews/Medical, Literature/Poems, Scientific Articles, Editorial Media, Domain-Agnostic]
  data_source: []           # Choose from: [Document, Corpora, Streams]
  data_properties: []       # Choose from: [Geospatial, Time-series, Networks, Hierarchical, None]
  dimensionality: "2D"      # "2D" or "3D"
  representation: []        # Choose from: [Line Plot/River, Pixel/Area/Matrix, Node-Link, Clouds/Galaxies, Maps, Text, Glyph/Icon]
  alignment: []             # Choose from: [Radial, Linear/Parallel, Metric-dependent]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** [1-2 sentences on what fails in standard reading or basic charts]
- **One-Line Takeaway:** [Actionable rule: "Use [Technique] when you need to [Analytic Goal] across [Data Structure]."]

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** [Character / Word / Sentence / Paragraph / Document / Corpus / Stream]
- **Text Processing & Features:** [Exact algorithms: e.g., LDA topic modeling, cosine similarity, POS tagging, recurrence quantification]
- **Data Reduction / Layout Math:** [e.g., MDS, force-directed layout, hierarchical clustering, temporal binning]

### 3. Visual Encoding Specification
- **Primary Metaphor:** [Name and concise structural description]
- **Channel Mappings:**
  - *Spatial X / Y (or Angle/Radius):* [What variable controls position]
  - *Color (Hue / Saturation / Luminance):* [What variable controls color]
  - *Size / Area / Width:* [What variable controls scale]
  - *Shape / Glyph / Texture:* [If applicable]
  - *Links / Containment:* [If applicable]

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** [How the user moves from macro patterns to raw text snippets]
- **Supported Operators:** [e.g., Dynamic filtering, cross-view brushing, semantic zoom, detail-on-demand tooltips, query expansion]

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:** [Step-by-step abstract algorithm (5-8 steps) to reproduce this visualization on any similar dataset using modern stacks like Python + Plotly/D3.js/Vega-Lite]
- **Scalability & Constraints:** [Known limits: e.g., "Degrades above ~500 documents due to label occlusion", "Requires timestamps"]
- **When to Use / When NOT to Use:**
  - *Use when:* [Condition 1, Condition 2]
  - *Avoid when:* [Condition 1, Condition 2]