---
paper_id: "data-portraits-intermediary-topics-diversity"
title: "Data Portraits and Intermediary Topics: Encouraging Exploration of Politically Diverse Profiles"
authors: ["Eduardo Graells-Garrido", "Mounia Lalmas", "Ricardo Baeza-Yates"]
year: 2016
doi: "10.1145/2856767.2856776"
# ACM IUI 2016; authors at Telefónica I+D and Yahoo Labs; deployed in the wild as Aurora Twittera (Chile).
taxonomy:
  analytic_tasks: [Recommendation, Summarization/Topics, Entities, Correlation]
  visualization_tasks: [Overview, Navigation/Exploration, Comparison, Lookup/Search, Region of Interest]
  domain: [Domain-Agnostic, Social Media]
  data_source: [Social Media]
  data_properties: [Network, Hierarchical]
  dimensionality: "2D"
  representation: [Text, Pixel/Area/Matrix, Glyph/Icon]
  alignment: [Metric-dependent]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Homophily + engagement-maximizing recommenders trap users in filter bubbles; DIRECT approaches to expose people to opposing political views fail because most users are challenge-averse and selective exposure triggers cognitive dissonance — users never even browse the challenging recommendations; neither a recommender nor a UI alone changes behavior.
- **One-Line Takeaway:** Mix an INDIRECT recommender (politically distant users who share "intermediary topics" — central latent topics shared by ideologically diverse users, scored as an F-score of topical KLD-distance vs intermediary-topic Jaccard similarity) with a Casual-InfoVis data portrait (word cloud of n-gram interests + Bezier-linked tweeting-activity histogram + tweet overlays) that hosts recommendations rendered as an organic circle-packing enclosure of topic clusters, and evaluate "in the wild" with engagement metrics — the mixture (not each part alone) enabled unbiased exploration for politically-involved users.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** User → timeline of tweets (up to 300 top interests by n-gram frequency, n≤3, sized for 1024×768 portrait).
- **Text Processing & Features:** LDA over user microblog documents → per-user topic distribution vector p(ti|u); topic graph: nodes = topics, weighted edges when two topics contribute content to the same user (weight = fraction of users contributing); weighted closeness centrality → intermediary topics = top 50% central topics (shared among politically diverse users). Candidate set refreshed daily from users who tweeted in the last 48h (latent topics estimated on that 48h corpus).
- **Data Reduction / Layout Math:** Topical distance D = normalized Kullback-Leibler symmetric distance (divide by max observed distance); intermediary-topic set IT(u) = topics with p≥ε (gensim default 0.01) that are intermediary; similarity S = Jaccard IT(u1)∩IT(u2)/union (the paper's formula as printed is inverted, intent is standard Jaccard); recommendation score = F-score of S and (1−D) with balance γ (γ=1 default; γ>1 favors similarity, γ<1 favors distance); circle-packing clusters: recommendees sharing the same most-contributing latent topic.

### 3. Visual Encoding Specification
- **Primary Metaphor:** Two-unit page: (1) the user's DATA PORTRAIT — "Perfil Visual de Temas Frecuentes": Wordle-style word cloud (all words rotated −7° with sans-serif font for playfulness + readability) above a monthly tweeting histogram; (2) recommendations below as a circle-packing enclosure diagram (clusters of avatars in nested circles) — casual, no expertise needed, hierarchy-revealing, aspect-ratio-preserving (unlike treemap cells, circles keep avatars undistorted).
- **Channel Mappings:**
  - *Spatial X / Y:* Word cloud — size = n-gram frequency, playful tight packing; histogram — X = time bins (Sturges' formula, d3.js), Y = tweet count; CP — nesting = topic-cluster hierarchy, circle size = cluster volume.
  - *Color (Hue / Saturation / Luminance):* Word category = color from darkened colorblind-safe Set2 palette: hashtags (#7570b3 purple), mentions (@user, #d95f02 orange), regular words (#1b9e77 teal); inactive circle = desaturated gray; selected elements highlighted; histogram bars purple.
  - *Size / Area / Width:* Word size ∝ frequency; each histogram bin gets a uniform-size circle at its upper-left as a click target (equal-size circles make low-activity bins clickable — deliberate anti-size-bias); avatar circles keep aspect ratio.
  - *Shape / Glyph / Texture:* Invisible boxes around each word = clickable area + highlight indicator; per-bin circle toggles its tweet overlay on/off; avatar + username + bio + Follow button per recommendation.
  - *Links / Containment:* ALWAYS-VISIBLE Bézier curves link words to their temporal bins ("make the structure behind the data portrait explicit") — non-highlighted by default, highlighted on interaction; CP encloses recommendees within their topic cluster = implicit explanation of the recommendation (structure shown instead of "Topic 5" text).
- **Portrait extras:** user avatar + self-reported bio displayed; background customization deliberately disallowed (aesthetic control); "How it Works?" popup; "Share my Profile" viral button; "Reset Portrait".

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Provide overview + match mental model (Yi et al.'s insight processes) via familiar word-cloud self-portrait ("known data" like Themail's email portraits: users expect to find their own content, enjoyment reinforces non-conflicting interests, mitigating dissonance from challenging recommendations); click word → related bins + words highlight via Béziers; click bin → context-dependent tweet overlay (most popular tweet overall, or most popular relevant to a selected word) + all words of that bin highlight; click circle again → toggle overlay off; recommendations start as an empty CP with an invitation message → click cluster → highlight + detail list (name, bio, Follow) on the right.
- **Supported Operators:** Word/bin/circle clicks with bidirectional linkage; tweet overlay toggle; reset; follow button direct to Twitter profile; CP cluster selection.
- **"In the wild" evaluation design (transferable):** between-groups deployment (Aurora Twittera, Chile, Spanish-only); random assignment of each signup to one 〈UI, RecSys〉 condition pair: UI ∈ {baseline card-grid text list, Circle Pack}, RecSys ∈ {KLD homophily-only baseline, Intermediary Topics}; promoted via Twitter bot (@todocl, portraits ready <1 min, updates every 3 days), demo portraits of popular accounts, paid ads (42,190 promoted tweets, 0.51% engagement), share button; regression analysis (logit for exploration/acceptance, negative binomial for dwell time) on behavioral IVs extracted from profiles: tweet ratio, mention fraction, RT fraction, political content presence, hub ratio, URL fraction.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. To counteract bias without triggering cognitive dissonance, go INDIRECT: recommend through a shared-interest proxy (intermediary latent topics = high closeness-centrality topics shared across ideological groups) and present recommendations inside a joyful self-portrait, not as "opposing view" confrontations.
  2. Score candidates as a balance (F-score) between two competing objectives: dissimilarity in the sensitive dimension (normalized KL divergence over topic distributions) and similarity in the safe dimension (Jaccard over intermediary-topic sets) with an explicit balance parameter γ.
  3. Build the data portrait from the user's OWN content (top-300 n-grams sized to the screen): word cloud (fixed small rotation for playfulness, sans-serif for readability; category colors from a darkened colorblind-safe palette) + activity histogram with Sturges-binned bars; link the two with always-visible Bézier curves so the model's structure is explicit; give every bin an equal-size click target regardless of value.
  4. Render recommendations as a circle-packing enclosure of simple clusters (same top topic) — organic appearance, hierarchy revealed, avatars undistorted; hide details until a cluster is clicked; pair each cluster with a detail list (avatar, name, bio, one-click follow).
  5. Visualize the recommendation rationale implicitly through the cluster structure rather than natural-language explanations; the portrait doubles as an explanation of "how the system models you".
  6. Deploy in the wild with a between-groups design and measure engagement metrics (dwell time, revisit days, exploration count, acceptance) instead of task performance; extract individual-difference variables from behavioral profile statistics (RT fraction, mention fraction, tweet ratio, political content) and regress outcomes on them.
  7. Key findings to internalize: visualization (CP) increased exploration regardless of algorithm (strongest controllable effect); RT fraction (looking for sources to share) dominated both exploration and acceptance; the diversity algorithm alone REDUCED exploration/acceptance (homophily confirmed); the triple interaction (diversity algorithm × CP × politically-involved users) produced slightly longer, unbiased exploration — conscious decision-making rather than mere action counts; one-size-fits-all fails: target politically-involved users and pair diverse algorithms only with visual presentation.
- **Scalability & Constraints:** Proof-of-concept recommender (topic-graph intermediary topics; no network features, no sentiment proxy — sentiment analysis rejected as culture/language-dependent); LDA + topic graph recomputed daily over 48h candidate corpus; word cloud capped at ~300 terms by screen size; in-the-wild study has no task control, individual differences confound; anonymity enforced by pixelating recommendee avatars in figures; Spanish-only deployment.
- **When to Use / When NOT to Use:**
  - *Use when:* Building recommendation/exposure systems for polarizing or sensitive topics; you want users to make conscious choices rather than force "diverse" clicks; you need casual, non-task InfoVis that people share (self-portrait + organic CP); you must evaluate behavioral interventions in the wild with engagement metrics.
  - *Avoid when:* The audience is already diversity-motivated (direct approaches suffice); the domain isn't bias-sensitive; you need analytically precise topic control (word clouds are not analytical); recommendations must be explained in text/feature terms for audit; the user base is small enough that 48h candidate corpora lack LDA signal.