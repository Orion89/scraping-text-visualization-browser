---
paper_id: "rule-based-visual-mappings-poetry"
title: "Rule-based Visual Mappings - with a Case Study on Poetry Visualization"
authors: ["A. Abdul-Rahman", "J. Lein", "K. Coles", "E. Maguire", "M. Meyer", "M. Wynne", "C. R. Johnson", "A. Trefethen", "M. Chen"]
year: 2013
doi: "10.1111/cgf.12125"
taxonomy:
  analytic_tasks: [Lexical/Syntactical, Discourse, Summarization/Topics]
  visualization_tasks: [Comparison, Navigation/Exploration, Region of Interest]
  domain: [Literature/Poems]
  data_source: [Document]
  data_properties: [None]
  dimensionality: "2D"
  representation: [Text, Glyph/Icon]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Visualizing a poem exposes 26+ poetic variables (phonetic + semantic); giving users a fully free mapping control panel is tedious and overwhelming, while a fixed mapping privileges some variables and blocks new ones. A rule-based "artificial assistant" reduces mapping options automatically and context-sensitively.
- **One-Line Takeaway:** Use a rule-based visual-mapping advisor (spatial separation + type compatibility + channel capacity + channel-availability scoring) when you need end users to explore many heterogeneous variables of a single long document without facing a fully free encoding control panel.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Character (IPA phoneme) / Word / Line / Stanza of a single poem.
- **Text Processing & Features:** IPA transcription (via text-to-phonetics conversion); UCREL CLAWS5 POS tagging; Nielsen sentiment lexicon (ANEW) lookup; articulatory-features lookup table for vowels/consonants; computation of rhyme relations (end rhyme, internal rhyme, assonance, consonance, alliteration), word repetitions with frequency and connectivity. Variables curated through two domain-expert questionnaires: 52 observation tasks → 33 measurable variables → 26 final (semantic group + phonetic group).
- **Data Reduction / Layout Math:** Four latitudinal layout algorithms: (a) basic sequential x_new = x_prev + width; (b) uniform downsampling x_new = x_prev + width·h (h<1); (c) focus+context using a Gaussian curve per focal point as transfer function for non-uniform x-scaling; (d) organic/structural poem layout with connection arcs on left (semantic) and right (phonetic) sides. All real-time on a 2.8GHz laptop.

### 3. Visual Encoding Specification
- **Primary Metaphor:** "Poem Viewer" — the poem's own spatial order (lines/stanzas) is the contextual frame; phonetic and semantic variables are encoded in five spatially separated regions (Rule 1: Spatial Separation): phonetic relations, phonetic features (glyphs), phonetic units & attributes (boxed IPA symbols), word units & attributes (free text), semantic relations.
- **Channel Mappings:**
  - *Spatial X / Y:* Position along X = word/character order in the poem (line breaks as gray vertical bars); Y region = variable group (phonetic vs semantic domain).
  - *Color (Hue / Saturation / Luminance):* Hue classifies vowel vs consonant (orange vs teal/blue); two color intensities encode temporal transition of sound (light = previous position, dark = current).
  - *Size / Area / Width:* Connection-line thickness encodes rhyme frequency (thicker = more frequent).
  - *Shape / Glyph / Texture:* 3×3 glyph grid for vowels (columns = front/central/back tongue position; rows = close/mid/open; circle = rounded, square = unrounded; orange/purple hue); 3×2 grid for consonants (place and manner of articulation; hollow/filled square = voiceless/voiced). Texture under words = grammatical part of speech.
  - *Links / Containment:* Arc/connection lines link rhyming words; line height distinguishes rhyme groups (internal rhymes gray, end rhymes purple); y-offset mechanism d spreads overlapping arc terminators per frequency-ranked grouping.

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy:** Basic latitudinal view gives detail but poor overview; uniform downsampling gives overview but hides characters; Gaussian focus+context (select a rhyme → focal regions stay full-resolution, rest downsampled) gives both. Clicking a word reveals its position in the whole poem (context view).
- **Supported Operators:** Variable-to-channel mapping via reduced-option pull-down menus (rules filter out incompatible channels); auto-generated legends showing suitability rationale; select-and-highlight a word or relation throughout the poem; focus+context zoom on selected rhyme patterns; four switchable layout algorithms.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Collect 5–8 candidate variables per document; run a domain-expert questionnaire to derive observation tasks, then prune to measurable, within-document-varying variables.
  2. Group variables into 2–3 conceptual domains (e.g., form vs meaning) and assign each group a dedicated spatial region (Rule 1).
  3. Score each variable against each candidate channel with four rules: region permission (binary), type compatibility (normalized dot product of requirement vs capability vectors over associative/selective/ordered/quantitative/relational criteria), channel capacity (variable min/max values vs channel's ideal/max distinguishable values), and already-in-use (binary).
  4. Combine the four normalized scores as geometric mean S(v,c); keep (v,c) pairs with S > threshold as legal mappings; expose only those in the UI.
  5. Encode document order on the primary axis; map relation variables to arc diagrams with height = group and thickness = frequency.
  6. Implement layout modes: full-detail sequential, uniform downsample, Gaussian focus+context, and structural layout with side arcs.
  7. Auto-render legends explaining why each mapping was allowed.
- **Scalability & Constraints:** Designed for single long documents (poems); 26 variables max explored; connection lines over symbols cause heavy clutter in organic layout (mitigated by side placement + y-offset); arc-height alone cannot separate dense groups; assumes word-order-preserving text (not bag-of-words corpora).
- **When to Use / When NOT to Use:**
  - *Use when:* Close-reading a single structured document (poem, verse, ordered text) where many variable types must be compared across the document's own timeline; when end users are non-technical and a free mapping panel would overwhelm them.
  - *Avoid when:* Analyzing large corpora (distant reading), when data lacks intrinsic order, or when variables are purely statistical aggregates without per-token values.
