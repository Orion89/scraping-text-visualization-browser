---
paper_id: "text-network-theory-practice-survey"
title: "Text Network Analysis: Theory and Practice"
authors: ["Petr Korab"]
year: 2022
doi: ""
# Blog post (Towards Data Science; published 2022-06-05). First part of the text-network-analysis series (theory survey; followed by "A Concise Review of Network Construction Methods" and "Generate Beautiful Network Visualisations"). Reference-driven: Berge 1958, Borsboom 2021, Bail 2016, Shim 2015, Segev 2020, Krenn & Zeilinger 2020, Netzer 2012, Griffiths 2007, Paranyushkin 2019, Ma & Seth 2022.
taxonomy:
  analytic_tasks: [Relation/Connection, Summarization/Topics, Trend/Pattern, Classification, Comparison]
  visualization_tasks: [Overview, Navigation/Exploration, Clustering/Classification, Monitoring]
  domain: [Domain-Agnostic, Scientific Articles, Social Media/Twitter, Political Science/Communication, Editorial Media]
  data_source: [Corpora, Streams, Document]
  data_properties: [Network, Hierarchical, Time-series]
  dimensionality: "2D"
  representation: [Node-Link, Text]
  alignment: [Metric-dependent]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Text network analysis is "part of the broader skill set of most text-data-oriented analysts," but the literature is fragmented across four streams (semantic networks, graph neural networks, visualization methods, software implementation) and the tooling is scattered across Python/Julia/R/BI tools. Practitioners need an orienting map: what a network IS formally, what nodes/edges mean in text-mining practice, what the standard workflow looks like, and which tool does what.
- **One-Line Takeaway:** Ground any text-network project in the formal node-set/edge-set definition, pick the node/edge SEMANTICS from a catalog of proven text-mining instantiations (words-cooccurrence, actors-statement-similarity, concepts-in-sentence, users-follows), follow the research-question-to-inference workflow, and select tools by role (construction vs visualization vs both) — knowing that even non-text BI tools work once fed correctly transformed graph data.
- **Framing note (generalizable):** the article's core transferable asset is the NODE/EDGE SEMANTICS TABLE: every cited application is reduced to "nodes = X, edges = Y" — the single most important design decision in any text network, and the one beginners skip.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Varied by application — words (fake-news detection), senators/statements (discourse analysis), concepts (policy communication), users (social networks), actors/messages (advocacy conversation); data sources span corpora, streams, and transcript collections.
- **Drivers of data availability (context):** social network data (Twitter), transcripts of politicians' statements and central bankers' meetings, public APIs to text databases (Google Trends, RSS feeds, Wikipedia, Google Ngrams), big-data processing technology — together producing "vast amounts of text data easily accessible" and motivating relation-oriented analysis methods.
- **Literature streams (the four branches):**
  - Semantic networks: modeling inter-connections of concepts, topics, keywords (Netzer et al. 2012 market-structure surveillance; Griffiths et al. 2007 PageRank-on-Google predicting word fluency).
  - Graph neural networks: combining neural nets with network structures (Liao et al. 2021 sentiment GNN; Yao et al. 2019 GCN text classification; Krenn & Zeilinger 2020).
  - Network visualization methods: new plot/discovery methods (Paranyushkin 2019 InfraNodus; Celardo & Everett 2020 two-way classification).
  - Software/algorithm implementation (the tooling survey below).
- **Node/edge semantics catalog (text mining instantiations):**
  - Social/professional networks: nodes = individual users; edges = "user follows user".
  - Fake-news identification in newspaper articles: nodes = most frequent/relevant words of fake-news articles; edges = word co-occurrence in articles (Segev 2020).
  - US senators' impeachment discourse: nodes = senators; edges = similarity in public statements.
  - Policy communication: nodes = concepts in written communication; edges = concept co-occurrence within a sentence or paragraph (Shim et al. 2015).
  - Advocacy organizations shaping social-media conversation: nodes = actors in the conversation; edges = similarity of message content (Bail 2016).
- **Workflow:** research question definition → (data prep/construction) → analysis → inference and decision-making; full schematic per Borsboom et al. 2021; steps may be omitted for less complex tasks.
- **Forecasting stream:** graph structures used as MODELS whose weights are optimized by neural networks to predict variables of interest — e.g., Krenn & Zeilinger 2020 predict which quantum-physics research topics will emerge in the next five years from semantic + neural networks.
- **Tooling map (by role):**
  - Python construction: NetworkX, Snap, GraphiPy; visualization: Pyvis, Nxviz; both: Textnets (Python & R), NetworKit, Igraph.
  - Julia: GraphPlot, MatrixNetworks, EvolvingGraphs, Networks, EcologicalNetworks.
  - R: Textnets, visNetwork (list admittedly incomplete).
  - BI/commercial: Tableau (Gephi-based network viz tutorial, Data Surfers 2019), Power BI (network methods list); standalone: Infranodus (text network analysis), Neo4j (graph data science), Gephi (network visualization/exploration), SocNetV (social network analysis).
  - Key inclusivity claim: tools NOT designed for text still work "by feeding them with correctly transformed data" — the transformation layer, not the tool, carries the text semantics.

### 3. Visual Encoding Specification
- **Primary Metaphor:** the canonical graph drawing: nodes as shapes (commonly circles), edges as lines between them — with the reminder that the DRAWING is a projection of the node/edge sets, and the semantics live in what nodes/edges MEAN (the catalog above), not in the shapes.
- **Channel Mappings:**
  - *Node shape/position:* entity identity; position from layout algorithms (metric-dependent); *Edge lines:* recorded relationships; *Edge weight (implied):* relationship strength when quantified (co-occurrence counts, similarity scores).
  - *Implicit encoding principle:* the same drawing geometry can represent follows-relations, co-occurrence, or statement-similarity — channel meaning is assigned by the construction step, so documentation of node/edge semantics must accompany every network figure.
- **Formal definition anchor:** network = node set (entities) + edge set (pairs of entities recording relationships) — Berge 1958 graph-theory lineage; this formality is what separates a text network from a keyword list.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** the workflow schematic (Borsboom et al.) is the exploration spine: research question → data prep → construction → visualization → inference/decision-making; the series structure itself models the progression (theory → construction methods → plot formats → network-as-predictive-model).
- **Supported Operators:** tool-dependent: community detection/grouping (Textnets, Infranodus), interactive exploration (Gephi, Pyvis widgets), BI embedding (Tableau/Power BI), graph-database querying (Neo4j); the article's contribution is the SELECTION framework (construction vs visualization vs both) rather than operators.
- **Decision guidance:** choose the tool by the pipeline stage you're in and the audience (exploration vs publication vs BI integration); remember forecasting is a possible ENDPOINT (net as model), not just visualization.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Define the research question first; map it to the workflow (question → prep → construction → visualization → inference/decision), skipping steps only when the task is genuinely simple.
  2. Decide node/edge semantics EXPLICITLY from the catalog pattern: choose the entity level (words? concepts? documents? actors? users?) and the relation type (co-occurrence within document/sentence/paragraph? similarity of statements/content? explicit ties like follows?) — write the pair "nodes = X, edges = Y" into the analysis document before any code.
  3. Pick the relation MEASURE to match the semantics: co-occurrence counts for concept/word networks; similarity scores (e.g., statement embeddings) for actor networks; explicit interaction records for social networks.
  4. Select tools by role: construction (NetworkX/Snap/Textnets), visualization (Pyvis/Nxviz/Gephi), or both (Textnets/NetworKit/Igraph); for BI audiences, export transformed data to Tableau/Power BI — any tool works if fed correctly transformed graph data.
  5. Know the four literature streams so you can borrow methods: semantic networks (structure discovery), GNNs (learning on networks), visualization methods (new geometries), implementation (tooling) — and the forecasting stream (network as trainable model) when prediction is the goal.
  6. Document the network's provenance (construction method + semantics + weights) alongside every figure — a network drawing without its node/edge definition is uninterpretable.
- **Scalability & Constraints:** survey-level article: no benchmarks, no code, no scale guidance; the node/edge catalog covers common cases but novel semantics require original design; GNN/forecasting streams are named, not implemented; tool lists are ecosystem snapshots (2022) and partly incomplete (author's admission for R); "any tool works with transformed data" is true but the transformation is often the hard part.
- **When to Use / When NOT to Use:**
  - *Use when:* Orienting a team or yourself before starting a text-network project; deciding node/edge semantics for a new question; choosing between construction/visualization tools; teaching the fundamentals; scoping whether forecasting (net-as-model) is in play.
  - *Avoid when:* You need concrete construction code (use the series' part 2 / Textnets docs); you need algorithm benchmarks or scalability numbers (not here); the problem is pure text classification without relational structure (networks add complexity without benefit); you need latest-tool currency (2022 snapshot).