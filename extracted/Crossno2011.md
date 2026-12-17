---
paper_id: "linked-views-lsa-lda-topic-model-comparison"
title: "TopicView: Visually Comparing Topic Models of Text Collections"
authors: ["Patricia Crossno", "Andrew Wilson", "Timothy Shead", "Daniel Dunlavy"]
year: 2011
doi: ""
# Sandia National Laboratories technical report / demo (Nov 2011); no DOI in papers_bibtex.csv.
# NOTE: papers_md/Crossno2011.md is a slide-deck export (bullet slides + auto-generated
# figure descriptions); extraction is grounded in the slide text.
taxonomy:
  analytic_tasks: [Summarization/Topics, Comparison, Clustering]
  visualization_tasks: [Comparison, Navigation/Exploration, Region of Interest, Lookup/Search, Overview]
  domain: [Domain-Agnostic, Editorial Media]
  data_source: [Corpora]
  data_properties: [Network]
  dimensionality: "2D"
  representation: [Node-Link, Text, Pixel/Area/Matrix]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** LSA and LDA topic models output quantities with different ranges and meanings (LSA: truncated SVD → correlations in [−1,1]; LDA: Bayesian → probabilities in [0,1]), so direct numeric comparison is meaningless; analysts need a way to see whether two models of the same corpus agree, and to choose the right model/parameterization for the task.
- **One-Line Takeaway:** Build a linked-view comparison tool with two tabbed panels — "Conceptual Content" (bipartite concept↔document graph + term/topic tables) and "Document Relationships" (side-by-side LSA/LDA scatterplots + document-topic weight table) — with shared selection, edge-weight and degree-threshold sliders, and a full-text reader, so users can visually diff two topic models of the same corpus.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Document → term-document frequency matrix (bag-of-words); user-specified number of dimensions/concepts/topics.
- **Text Processing & Features:** Both models consume the same term-document matrix: LSA via truncated SVD producing correlations (−1..1) and weighted term lists per concept; LDA via Bayesian inference producing probabilities (0..1) and topic weights per document; results feed document-relationship measures. Preprocessing parameters visible in the window title (e.g., "DUC03-2_mc5_mv-0.9_rank-285"): min-co-occurrence and min-value filters and term rank truncation.
- **Data Reduction / Layout Math:** Concept/document bipartite graph with edge weights = model similarity scores; document scatterplots embed documents in latent space (LSA and LDA side by side); document-topic table shows per-document weights on selected topics (cells shaded by magnitude; LSA values may be negative, LDA non-negative); edge filtering by weight threshold (slider over [−1,1]) and degree threshold (per-model degree-1 toggles).

### 3. Visual Encoding Specification
- **Primary Metaphor:** Side-by-side mirrored panels for model A (LSA) vs model B (LDA) over one shared corpus, plus a concept↔document bipartite graph as the conceptual-content hub.
- **Channel Mappings:**
  - *Spatial X / Y:* Bipartite graph — left column = concepts (blue boxes), right column = documents (orange/red boxes); scatterplots — latent-space position = document similarity, color = cluster/topic group.
  - *Color (Hue / Saturation / Luminance):* Edge color = similarity weight band (red = high, gray/reddish-brown = medium, green = low/negligible); node color = model-specific cluster/topic assignment; table cell shading = weight magnitude; selected items get distinct highlight colors (blue box = selected concepts, green = selected edges, orange = selected topics).
  - *Size / Area / Width:* Not a primary channel; line presence/absence = thresholded in/out.
  - *Shape / Glyph / Texture:* Numbered rectangular nodes for concepts vs documents; term lists rendered as text columns under topic headers.
  - *Links / Containment:* Edges connect concepts to the documents that carry them; "Linked Selection" synchronizes a choice across the bipartite graph, the term/topic tables, the scatterplots, and the full-text reader.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Tabbed panels switch between conceptual content and document relationships; selecting a concept highlights its documents and reveals their top terms; selecting documents opens their full text; sliders prune the graph to strong or weak edges to expose structure at different granularities.
- **Supported Operators:** Edge-weight threshold slider (range −1..1, with explicit "Low Weight Edges" mode); degree-threshold slider with per-model "LSA Degree 1"/"LDA Degree 1" toggles; linked selection of concepts/edges/topics across all views; document full-text reader; tab switching; corpus loading with model parameter labels in the window title.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Normalize the comparison target: run both topic models on the identical term-document matrix with the same user-chosen topic count; never compare raw outputs numerically (different ranges/meanings) — compare structures visually.
  2. Provide two mirrored analysis panels: "Conceptual Content" (what does each model think the topics are: bipartite concept-document graph + ranked term lists per topic) and "Document Relationships" (how do documents relate: side-by-side latent scatterplots + document-topic weight table).
  3. In the bipartite graph, fix concepts on one side and documents on the other; color edges by weight band (3 bands: high/medium/low) so density differences read instantly.
  4. Add two orthogonal pruning sliders — edge weight threshold and edge degree threshold — with per-model toggles, so analysts can isolate strong-core vs weak-periphery structure and compare how each model distributes mass.
  5. Implement linked selection as the backbone: one selection object shared by graph, tables, scatterplots, and a full-text reader; highlight selected concepts/edges/topics with distinct, legend-explained colors.
  6. Keep a document-topic numeric table next to the scatterplots so spatial impressions can be verified with weights (shaded cells; expect negative LSA values, non-negative LDA values).
  7. Validate the tool on a synthetic ground-truth corpus (e.g., N clusters of documents sharing a single distinguishing letter) before real corpora; then demonstrate on a human-categorized news corpus (DUC-style clusters).
  8. Surface model parameters in the window title/file naming for reproducibility of each screenshot.
- **Scalability & Constraints:** Built on the Titan Informatics Toolkit (Java); bipartite graph degrades with very many concepts/documents (no clustering/collapse described); only two models compared at a time; no quantitative model-fit metrics (comparison is purely visual); slide-deck artifact — several interaction details inferred from UI screenshots.
- **When to Use / When NOT to Use:**
  - *Use when:* You must choose between LSA and LDA (or tune dimensions/thresholds) for a text corpus and need intuitive evidence about which model gives better-labeled, better-separated topics; you want linked exploration from topics → terms → documents → full text.
  - *Avoid when:* You need statistical model-selection criteria (perplexity, coherence scores); the corpus is huge (graph clutter); you need streaming/incremental topic updates; a single-model view suffices (no comparison task).
- **Findings (from Conclusions):** LSA concepts summarize broad document groups well but can create extraneous connections between disparate topics; LDA topics focus on smaller groups and its limited groups + probabilistic mechanism give better labeling; LSA document relationships avoid spurious cross-topic links — i.e., the two models are complementary, which is exactly why side-by-side comparison is useful.