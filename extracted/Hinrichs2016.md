---
paper_id: "speculative-wanderverse-literary-collection-explorer"
title: "Speculative Practices: Utilizing InfoVis to Explore Untapped Literary Collections"
authors: ["U. Hinrichs", "S. Forlini", "B. Moynihan"]
year: 2016
doi: "10.1109/TVCG.2015.2467452"
# IEEE TVCG (PacificVis 2016), Univ. of Calgary; DOI from papers_bibtex.csv.
taxonomy:
  analytic_tasks: [Summarization/Topics, Comparison, Trend/Pattern, Correlation, Entities]
  visualization_tasks: [Overview, Navigation/Exploration, Region of Interest, Lookup/Search, Comparison, Trend/Pattern Detection]
  domain: [Domain-Agnostic]
  data_source: [Corpora, Document]
  data_properties: [Hierarchical, Time-series]
  dimensionality: "2D"
  representation: [Text, Node-Link, Pixel/Area/Matrix, Glyph/Icon]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** A ~40,000-item speculative-fiction collection (the Gibson Anthologies: 890+ handcrafted anthologies of magazine cuttings, 1840s–1990s, with hand-drawn covers and an unlabeled personal symbol system) is too unique and material-bound for text mining (OCR noise) and too unknown for scholars to pose questions; humanities InfoVis tools either serve casual audiences OR experts, produce RESULTS not PROCESS, and flatten away the collection's material identity.
- **One-Line Takeaway:** Build a coordinated four-view explorer (Item View with anthology-cover backgrounds, familiar Keyword Cloud, radial Bleiler-motif Hierarchy whose circular layout deliberately implies no motif superiority, symbol-cluster center, plus a timeline-as-slider) over manually extracted metadata, and use it as an evolving research PROCESS — deployed both at public open houses (walk-up-and-use) and inside the scholars' own 1.5-year archival workflow (autobiographical design) — bridging general readers and literary scholars on four design-space axes: audience, quantitative↔interpretive, result↔process, identity↔utility.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Anthology item (a story/poem/comic cut from a periodical) within one of 72 hand-selected earliest anthologies (1,513 items; 52 anthologies digitized).
- **Text Processing & Features:** NO text mining (OCR noise on material-bound sources) — instead, teams of English-literature scholars + students manually read every item and recorded: title, author, author gender (if known), publication/reprint year, source magazine, Gibson's symbol, containing anthology, literary form, researcher-written abstract, and keywords; keywords follow Bleiler's established early-SF motif taxonomy (nine major motifs: astronomy/astrophysics, mankind, technology, supernatural, etc.) enabling comparison of Gibson's curation against an authoritative genre classification; metadata stored in a relational database.
- **Data Reduction / Layout Math:** Radial tree layout (d3 radial tree) for the keyword hierarchy — node distance from center = generality, edge weight = number of items under the target node; keyword cloud = flat frequency view of the same keywords (hierarchy sacrificed for familiarity); symbol cluster = counts of Gibson's mystery symbols under current filters; timeline = one rectangle per item at its pub/reprint year.

### 3. Visual Encoding Specification
- **Primary Metaphor:** "W@nderverse" — four coordinated views + filter panel over one relational database; each view intentionally serves a different audience/interpretation stance (cloud for casual visitors, radial hierarchy for motif-literate scholars); the visualization itself encodes an interpretive position (no hierarchy implied by layout).
- **Channel Mappings:**
  - *Spatial X / Y:* Radial tree — angle = branch, radius = hierarchy depth, size of branches ∝ item counts (topical trends emerge from content, not imposed order); timeline — X = year, one rectangle per item; item list = grouped by anthology, ordered within.
  - *Color (Hue / Saturation / Luminance):* Selected keyword branch highlighted orange; intersecting branches blue; non-intersecting grayed out AND made unselectable (prevents empty-result queries); hover linking line between cloud keyword and hierarchy node.
  - *Size / Area / Width:* Radial edge weight ∝ item count; selected node enlarged; symbol cluster circle sizes ∝ symbol frequencies; blank circle = item with no symbol (deliberate or accidental inclusion).
  - *Shape / Glyph / Texture:* Stylized replicas of Gibson's handwritten symbols shown per item (the central research mystery); ANTHOLOGY COVER IMAGES as list-row backgrounds — material/visual identity embedded directly in the data representation, click-to-expand full-screen.
  - *Links / Containment:* Hover cloud→hierarchy line (replaces permanent node labels, kills clutter); items grouped by anthology via cover background; per-item links to abstract (opens in-view) and to the digitized item.
- **Filtering as first-class encoding:** keyword selection (multi-select with intersection exploration), symbol selection, timeline slider (temporal filter), gender filter, free-form autocomplete search over keywords/authors/anthologies/magazines — every view updates immediately against the active filter set.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Casual path: land on keyword cloud → recognize intriguing keywords ("glassed over cities", "living brains in jars") → filter → browse item list with covers → open abstract/scan digit. Scholar path: confirm hypotheses (SF-formative peak in 1880s–90s visible in timeline; "dot" symbols = quality rating, more 1–2 dots than 3–4), refine open questions into parameterized ones (motif presence + late-19th-century zoom + female-author frequency), discover NEW lenses (periodicals' role in shaping 19th-century SF — unthought-of before the coordinated views), shuttle quantitatively↔qualitatively (symbol counts → motif associations → back to archive → new visualization ideas).
- **Supported Operators:** Keyword/symbol/time/gender filters; multi-keyword intersection selection; hover cross-view linking; cover click-to-expand; abstract in-view; autocomplete search; timeline slider; reset by re-selecting active keyword.
- **Dual evaluation (transferable):** (1) Two open-house events (university digital table + wall display, public-library laptops; ~50 visitors, 27 questionnaires): 74% learned something, 96% understood, 92% found it easy, 96% would reuse; high-level insights (collection diversity, richness) AND low-level ones (specific stories/motifs) within 2–20 minute sessions; visitors begged for links to full digitized texts. (2) In-team 1.5-year autobiographical design: two literary scholars logged hypotheses, questions, and discoveries across archival work + visualization iterations; visualization evolved alongside the metadata itself (data extraction and visualization design co-evolved).

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. For material-bound, non-standardized collections, prefer manual expert metadata extraction over noisy automated pipelines when the corpus is small enough (1,513 items read by scholar-student teams); design the metadata schema AROUND an established domain taxonomy (Bleiler motifs) so findings compare against canonical classifications.
  2. Provide the same keyword data in TWO views: a familiar flat cloud (casual entry) and a structured hierarchy (expert depth), linked by hover-lines instead of permanent labels; make the hierarchy's layout an interpretive statement (radial = no motif is superior; content sizes branches instead of imposed numbering).
  3. Embed the collection's material identity in the data encoding: use artifact imagery (covers) as list backgrounds — it both groups items and triggers public curiosity ("cover snippets are beautiful & have character"); expand-on-click for full-screen artifact viewing.
  4. Encode the collection's open mysteries as data views: Gibson's unlabeled symbols became a filterable symbol-cluster view whose counts (1–2 dots ≫ 3–4 dots) directly substantiated the quality-rating hypothesis; blank-circle handling for "no symbol" (with reasons) respects accidental inclusions.
  5. Selection semantics that prevent dead ends: gray out AND disable non-intersecting options; multi-select explores intersections; every view reflects all active filters; timeline doubles as a slider filter.
  6. Position visualization as PROCESS, not result: introduce prototypes early, iterate biweekly alongside data extraction, keep a shared research log (autobiographical design) — exploration sessions exposed conceptual flaws (missing material qualities) that drove the next iteration.
  7. Design for a mixed audience on a continuum (readers/fans/scholars): lightweight contextual access (abstracts, digit links) serves the public; coordinated views + quantitative filters serve scholars; the same tool converts skeptical humanists ("can see utility of digital humanities").
  8. Frame the contribution with a design space of four tensions — audience, quantitative↔interpretation, result↔process, material identity↔utility — and audit your tool against it; the paper's own honest gap: material/visual qualities were only "scratching the surface" (covers as backgrounds), calling for texture/typography-aware representations and constructive-visualization methods for scholar-designer collaboration.
- **Scalability & Constraints:** Metadata extraction is manual (does not scale to 40,000 items; subset strategy chosen); Bleiler keywords sometimes don't fit Gibson items (free-form/crowdsourced keywords planned); hybrid tool cannot replace specialized deep-analysis instruments; evaluation mixes anecdote (open house) with insider logs (autobiographical design) — no controlled user study; digitized coverage partial (52/72 anthologies).
- **When to Use / When NOT to Use:**
  - *Use when:* Exploring an untapped or under-described cultural/literary collection whose value is unknown until browsed; you need one tool spanning public outreach and expert inquiry; metadata is expert-curated against a domain taxonomy; the collection has material/visual identity worth showcasing; you want visualization to shape research questions iteratively.
  - *Avoid when:* The corpus is too large for manual metadata (automated NLP + sampling needed); the audience is a single expert community with deep analytic tasks (build specialized instruments); rigorous quantitative claims are the goal (exploratory lens only); OCR-quality digitization already exists and text mining would be cheaper; you need a finished "result" visualization for publication rather than a living research process.