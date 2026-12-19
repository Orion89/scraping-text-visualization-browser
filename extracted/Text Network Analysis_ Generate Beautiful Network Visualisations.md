---
paper_id: "text-network-plot-formats-circos-hive-matrix"
title: "Text Network Analysis: Generate Beautiful Network Visualisations"
authors: ["Petr Korab"]
year: 2022
doi: ""
# Blog post (Towards Data Science; published 2022-08-03). Third part of the text-network-analysis series (after "Theory and Practice" and "A Concise Review of Network Construction Methods"). Dataset: preprocessed IMDb 50K Movie Reviews. Tools: Pyvis, Nxviz, Hiveplotlib; references Krzywinski (Circos 2009, Hive plots 2012), Ma & Seth 2022. Code on author GitHub.
taxonomy:
  analytic_tasks: [Relation/Connection, Clustering, Comparison, Summarization/Topics]
  visualization_tasks: [Overview, Comparison, Navigation/Exploration, Clustering/Classification, Monitoring]
  domain: [Reviews/Media, Domain-Agnostic, Scientific Articles]
  data_source: [Corpora, Document]
  data_properties: [Network, Hierarchical]
  dimensionality: "2D"
  representation: [Node-Link, Pixel/Area/Matrix, Text]
  alignment: [Radial, Metric-dependent]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Text networks built from preprocessed data usually get dumped into the default force-directed "hairball" — dense, unreadable, insight-free. The article supplies (a) four field-tested dos/don'ts for text-network plotting and (b) three ADVANCED plot formats that replace the hairball — circos (circular/chord), hive (axes-based coordinate system), and matrix (adjacency grid) — each with a distinct analytic affordance: compact many-node display, intra/inter-group drill-down with cross-network comparability, and directionality detection.
- **One-Line Takeaway:** Before plotting any text network, fix the goal and the relationships to highlight, filter or group nodes to dodge hairballs (rule of thumb: >30 nodes is dangerous), emphasize significant edges via width/color, and choose position+color deliberately — then pick the format by question: circos for dense circular overview, hive plots for group-structured comparison, matrix plots for directedness.
- **Framing note (generalizable):** the format choice is an ANALYTIC decision, not aesthetic: "hive plots are founded on network properties, not on the aesthetic layout" — which is exactly why two hive plots can be compared structurally side by side.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Preprocessed co-occurrence data (nodes-edges form): text-derived nodes are semantic concepts, keywords, topic groups, or string entities (movie names, studios); edges = co-occurrence in the same document with joint-frequency counts. Demo: IMDb 50K reviews; research question "which movie studios are predominantly compared by reviewers?".
- **Text Processing & Features:** upstream construction assumed (series part 2 covers raw-text → network via Textnets/Infranodus community detection, and nodes-edges assembly); this article's pipeline starts at the graph: nodes + edges + NODE ATTRIBUTES (e.g., studio/category membership) loaded into a graph object.
- **Data Reduction / Layout Math:** hairball antidotes as data operations — node sorting/filtering (keep nodes with edges above a weight threshold), node grouping into categories (attributes), graph property adjustment (image size); hive plots require axis assignment (nodes → one of two-or-more radially oriented linear axes, possibly segmented) per Krzywinski 2012; matrix plots require a symmetric/asymmetric adjacency arrangement.
- **Tooling:** Pyvis (interactive graphic widgets), Nxviz (efficient circos/hive/matrix; also the theory source: Ma 2022 "How to think about network visualizations"), Hiveplotlib (more complex, better documented), plus the Circos family (Circos, PCircos, pyCircos); arc plots noted as the intuitive basis of circos for text networks.

### 3. Visual Encoding Specification
- **Primary Metaphor:** three geometries for one network: CIRCLE (relationships as chords across a rim), COORDINATE SYSTEM (nodes pinned to radial axes, edges as annotated curves), GRID (edges as filled cells) — the same graph re-geometrized to answer different questions.
- **Channel Mappings:**
  - *Circos/chord:* rim position = node identity (categorical); arcs inside the circle = edges; arc SIZE ∝ importance/strength of connection; lineage: Krzywinski 2009 genomics → labor economics (Malhotra 2016) → applied ML (Zoabi 2021) — the "display relations circularly with advanced insights on top" core idea.
  - *Hive plot:* AXIS assignment = node grouping (nodes on radially oriented LINEAR axes per a well-defined coordinate system; axes may be divided into segments); position along axis = node ordering within group; edges = CURVES between axes, annotatable with COLOR, THICKNESS, or LABEL for additional information; benefits: (1) intra-group AND inter-group connections visible simultaneously — a hairball can be drilled down; (2) two or more networks are DIRECTLY COMPARABLE because placement derives from network properties, not aesthetic layout.
  - *Matrix plot:* x/y axes = the same node set; filled square = edge; SYMMETRY of the filled pattern reveals directionality — directed graphs show asymmetry (worked example: airports/flights — Heathrow→CDG one-way vs round trip; undirected = symmetric matrix); movie-review co-occurrence is usually undirected (actors in same movie), so a non-text example demonstrates the directed case.
  - *Best-practice encodings (applicable to all):* significant edges get increased WIDTH or a distinguishing COLOR when the data story calls for it (contact-tracing analogy: an infected individual contacting many people is the "important" node — Ma & Seth 2022); node SORTING + opposite-side placement of node classes (movie titles vs features) + GROUP COLORING improved comprehension even on a tiny network (sorted vs unsorted demonstration).
- **Guiding quotes as design principles:** "The purpose of visualization is insight, not picture" (Shneiderman); "The heart of a graph lies in its edges, not in its nodes" (Quackenbush); "a graph visualization should first prioritize node placement in a fashion that makes sense" (Ma & Seth).

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** define story + relationships to highlight → filter/group nodes below hairball threshold → choose format by question → read structure (circos: dominant chords; hive: which axis-pairs carry edges — demo finding: few intra-Marvel edges, many Marvel↔Lucasfilm inter-group curves = reviewers compare the two studios because of similar genres; matrix: symmetric vs asymmetric) → optionally drill from hairball-level overview into group-structured hive views.
- **Supported Operators:** edge-weight thresholding (node sorting), category grouping via node attributes, axis assignment/segmentation (hive), emphasis encoding (width/color/label on selected edges), image-size adjustment, interactive widget configuration (Pyvis), side-by-side network comparison (hive plots).
- **Interpretation workflow:** the dos/don'ts sequence IS the workflow: goal first, then density management, then emphasis, then placement/color — each step changes what the reader can extract.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Write the data story and list the relationships to highlight BEFORE plotting; if you can't, the graph will be a hairball by default.
  2. Apply the 30-node rule of thumb: above ~30 nodes, plan density management — filter to nodes with edges above a weight threshold, group nodes into categories (attributes), or pick a high-capacity format (circos handles many nodes better).
  3. Encode importance on EDGES (width/color) rather than nodes when specific relationships matter (Quackenbush: the heart of a graph is its edges); keep the emphasis rule consistent with the story.
  4. Sort nodes deliberately, place node CLASSES on opposite sides of the plot, and color by group — positioning and coloring improve informativeness without changing data structure (demonstrated on a small movie network).
  5. Choose format by question: dense many-node overview → CIRCOS/chord (arcs ∝ strength); group-structured analysis or cross-network comparison → HIVE (axes = groups from node attributes; edges as annotated curves; placement from network properties ⇒ comparable plots); directionality check → MATRIX (symmetry = undirected).
  6. Implement with Nxviz (efficient circos/hive/matrix from NetworkX graphs) or Hiveplotlib (complexity + docs); Pyvis for interactive widgets; raw text → network via community-detection tools (Textnets, Infranodus) when starting upstream.
  7. For hive plots, assign axes from MEANINGFUL node attributes (studio, field, period) and segment axes when within-group order matters; annotate curves with color/thickness/labels only as the story demands.
  8. Validate the plot against the hairball test: can a first-time reader name the highlighted relationships in seconds? If not, go back to step 1.
- **Scalability & Constraints:** circos arcs tangle beyond moderate edge counts even when nodes fit the rim; hive plots need a defensible axis assignment (garbage grouping → misleading structure); matrix plots scale as O(n²) cells — thousands of nodes become sparse noise; the dos/don'ts are "selective and primarily based on personal experience"; directed-vs-undirected demos required non-text examples (text co-occurrence is usually undirected); all formats assume the network is already constructed and cleaned.
- **When to Use / When NOT to Use:**
  - *Use when:* Presenting text-network structure (keyword co-occurrence, entity associations, concept graphs) with a specific story; comparing two networks structurally (hive); checking directedness (matrix); avoiding hairball deliverables in reports/dashboards.
  - *Avoid when:* The network is still being constructed (fix data prep first — series part 2); edge/node counts are huge without filtering (aggregate first); the audience needs precise values (network plots are relational, not quantitative — pair with tables); temporal dynamics must be shown (static formats here don't encode time — combine with timeline views).