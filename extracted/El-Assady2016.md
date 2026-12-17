---
paper_id: "topic-space-discussion-floor-views"
title: "ConToVi: Multi-Party Conversation Exploration using Topic-Space Views"
authors: ["Mennatallah El-Assady", "Valentin Gold", "Carmela Acevedo", "Christopher Collins", "Daniel Keim"]
year: 2016
doi: ""
# Univ. of Konstanz + UOIT (PacificVis 2016); no DOI in papers_bibtex.csv.
taxonomy:
  analytic_tasks: [Discourse, Stance/Sentiment, Trend/Pattern, Relation/Connection, Summarization/Topics]
  visualization_tasks: [Monitoring, Navigation/Exploration, Comparison, Region of Interest, Trend/Pattern Detection, Lookup/Search]
  domain: [Domain-Agnostic]
  data_source: [Corpora, Document]
  data_properties: [Time-series, Hierarchical, Network]
  dimensionality: "2D"
  representation: [Glyph/Icon, Text]
  alignment: [Metric-dependent]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Transcribed multi-party conversations (debates, arbitrations, forums, chats) are noisy, serial, and interaction-shaped; political scientists analyze them by manual reading/coding (slow, subjective, non-reproducible), while ThemeRiver-style views show topic evolution over time but cannot express speaker dynamics relative to content; plain RadViz-style radial topic plots suffer central clutter and uninterpretable positions.
- **One-Line Takeaway:** Model the conversation as a "discussion floor" — topics as ring dimensions around a circular Topic-Space, speakers/utterances as dust pulled by topic magnets via force-directed layout — and explore it with four views (overview animation, speaker trails, utterance sedimentation, speaker path) plus topic/argumentation glyphs and similarity-based dimension reordering.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Speaker turn / utterance within a multi-party conversation transcript (German Stuttgart 21 arbitration: ~6,000 utterances, 60 speakers; US presidential debates: 160–180 utterances each).
- **Text Processing & Features:** (a) Hierarchical topic modeling designed for linearly structured conversational corpora, chosen for determinism (same data → same topic structure → comparable runs); (b) rule-based lexical-grounded stance annotation disambiguating functional words/connectors to detect 8 common speaker stances (e.g., common ground, consensus willing, regret/accusation); (c) argumentation-scope extraction: justification markers split into Reason (explanation/justification) and Conclusion (results), measured relative to utterance length; (d) per-utterance statistical features: politeness, sentiment, certainty, eloquence. Framework is algorithm-agnostic and (except the linguistic features) language-independent.
- **Data Reduction / Layout Math:** Utterance position = force-directed layout inside the ring, weighted by relative topic membership degrees (Dust-and-Magnet metaphor: topics = magnets, utterances = dust). Speaker position at time t = position of her last turn; movement = interpolation across utterances. Trails/paths = B-spline interpolation with control-point duplication (avoids segment occlusion). Sedimentation view = physics engine with per-topic gravitational force pulling utterances to their dominant topic's ring segment; sizes scaled to fit segments, so no aggregation is needed and distance-to-edge preserves utterance sequence (edge = earliest). Clutter countermeasures: weighted repelling force from center, subset-only display per view, animation time-windowing, filtering.

### 3. Visual Encoding Specification
- **Primary Metaphor:** Topic-Space = discussion floor; ring plot extending RadViz/Dimensional Anchors; four coordinated views V1–V4 over the same space.
- **Channel Mappings:**
  - *Spatial (radial):* Outer ring segments = upper-level topics, arc length ∝ topic size, initial order = first appearance in conversation (reorderable by user); inner position = topic-membership mixture; in sedimentation view, distance-to-edge = temporal order within topic.
  - *Color (Hue / Saturation / Luminance):* Speaker color (consistent across views); dot color intensity fades with time since last utterance (staleness); trail color gradient = movement direction; path width/saturation = utterance length or sentiment; topic-similarity reordering shown with black-to-white colormap; glyph stance segments colored so highly-correlated stances get distinct colors.
  - *Size / Area / Width:* Speaker dot size ∝ speaker's text amount; utterance dot size ∝ text length; glyph size ∝ utterance length; trail thickness and outer glyph segments (Reason/Conclusion) ∝ relative amounts; ring segment length ∝ topic size.
  - *Shape / Glyph / Texture:* Topic glyph = mini-ring mirroring the outer dimensions (angle = topic, darkness = similarity), fixed orientation for cross-object comparability, on-demand with fade-out; argumentation glyph = circle with outer segments (Reason/Conclusion, white 0% → black 100%) + inner equal circle-segments for the 8 stances (double-encoded by color AND angle, per Borgo DG5 pre-attentive guidelines); glyph table rows per speaker reveal typical patterns and outliers.
  - *Links / Containment:* Speaker trails link consecutive utterances; speaker paths aggregate a whole conversation for one speaker; glyph overlays connect objects to their topic mixture.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** V1 Discussion Overview (animated, all speakers; enter/leave floor by activity; end state = average positions) → V2 Speaker-Trail-View (selected speakers; trails + fading topic glyphs; feature-mapped trail thickness/color) → V3 Utterance-Sedimentation View (utterance-level history accumulating at topic edges; sequence retraceable) → V4 Speaker-Path View (static full path per speaker; overlay or side-by-side comparison of paths; animated dot retracing). Detail panel per glyph: horizon graph of the conversation timeline (top = Reason/Conclusion, bottom = 8 stances) + full utterance text with feature highlighting + glyph dimensions — the doorway to manual hypothesis verification.
- **Supported Operators:** Speaker selection; numerical range queries on utterance attributes; logical queries on speech/argumentation patterns; time-range filters; topic-dimension reordering by similarity to a reference topic; glyph hover isolation; trail/path feature mapping switches; animation play/scrub; overlay vs side-by-side path comparison.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Compute a deterministic hierarchical topic structure for the conversation (order matters for serial text); align top-level topics as ring segments with arc length ∝ topic size, ordered by first appearance.
  2. Place each utterance by force-directed layout weighted on relative topic memberships (magnets-attract metaphor); derive speaker positions from last-turn positions; interpolate movement with B-splines (control-point duplication) to avoid occlusion.
  3. Fight RadViz pathologies explicitly: (a) similarity-based reordering of ring dimensions around a user-selected reference topic; (b) weighted central repulsion; (c) show subsets per view; (d) animate time windows; (e) filters.
  4. Provide four task-matched views on one space: animated all-participant overview (fade = staleness), trails for selected speakers (encode behavioral features on thickness/color), sedimentation (physics gravity per topic; no aggregation so distance-to-edge = time sequence), and full-path view with overlay/side-by-side comparison.
  5. Build two glyph families: topic glyphs (mini-ring mirroring outer dimensions, fixed orientation, fade-out, hover-isolate) to explain positions; argumentation glyphs (size = utterance length; outer arcs = justification Reason/Conclusion with luminance ramp; inner segments = nominal stances double-encoded by color + angle) to abstract per-utterance linguistics into pre-attentive shapes.
  6. Keep a glyph-table view (one row per speaker over time) for pattern/outlier spotting, and a text-level detail panel (timeline horizon graph + highlighted utterance text) so every abstraction can be verified against raw text.
  7. Drive features with a rule-based lexical-grounded annotation of stance/connectors + justification markers relative to utterance length; keep the visual layer algorithm-agnostic.
- **Scalability & Constraints:** Radial layout scales poorly with many outer dimensions (mitigated by reordering + repulsion + subsetting); sedimentation sizes scaled to fit segments distort absolute text-length comparisons; stance/argumentation extraction depends on language-specific rules (8 most frequent stances shown); topic label detail/placement left as future work; no direct speaker-interaction (addressee) detection yet; evaluation = 2-expert case study (H1–H6 verified), no controlled user study.
- **When to Use / When NOT to Use:**
  - *Use when:* Analyzing dynamics of multi-party conversational text (parliamentary debates, arbitrations, panel discussions, forum threads, chats): who leads/follows, who introduces/switches topics, moderator influence, stance and argumentation patterns per speaker, speaker-similarity comparison; when reproducibility of topic structure matters; when analysts must drill from animation to exact utterance text.
  - *Avoid when:* The text has no speaker/turn structure (single-author documents); topics are unstable across runs (deterministic modeling assumed); the number of speakers/dimensions is huge without subsetting; precise quantitative per-utterance statistics are needed (glyphs are qualitative abstractions).