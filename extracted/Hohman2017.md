---
paper_id: "goth-color-dialogue-video-signature"
title: "A Viz of Ice and Fire: Exploring Entertainment Video Using Color and Dialogue"
authors: ["Fred Hohman", "Sandeep Soni", "Ian Stewart", "John Stasko"]
year: 2017
doi: ""
# IEEE PacificVIZ 2017 (Georgia Tech); no DOI in papers_bibtex.csv.
taxonomy:
  analytic_tasks: [Summarization/Topics, Trend/Pattern, Correlation, Comparison, Anomaly/Outlier]
  visualization_tasks: [Overview, Navigation/Exploration, Comparison, Trend/Pattern Detection, Region of Interest, Lookup/Search]
  domain: [Domain-Agnostic, Editorial Media]
  data_source: [Video, Corpora]
  data_properties: [Time-series, Hierarchical]
  dimensionality: "2D"
  representation: [Pixel/Area/Matrix, Text, Glyph/Icon]
  alignment: [Linear/Parallel]
---

### 1. Core Problem & Generalizable Value
- **Problem Solved:** Feature films/TV are rich cultural data but video resists large-scale analysis — manual annotation is expensive, and most research focuses on content semantics rather than cinematographic elements (color, dialogue); scholars and casual viewers need an interpretable, computationally cheap representation of unlabeled long-form video that reveals both high-level style evolution and low-level plot events.
- **One-Line Takeaway:** Reduce each video to two synchronized signature tracks — per-minute dominant-color palettes (modified median-cut, n=10, sorted by HSV) aggregated hierarchically into episode and season blocks, and per-minute LIWC lexical-category bubble plots from subtitles — stack them on a shared time axis with linked frames/dialogue/metadata detail panels, so scene changes (blue-North → brown-King's-Landing) and plot points (green wildfire explosion + sudden dialogue silence) are visible even at the season overview.

### 2. Data & NLP Transformation Pipeline
- **Input Granularity:** Episode (Game of Thrones, ≥1280×720) → 1 frame/second samples → 60 equal-width time slices per episode (fixed slice count keeps episodes of different lengths visually comparable; slice duration adapts).
- **Text Processing & Features:** Subtitle dialogue (English + translated fictional languages + sound-effect captions) sliced identically to keep audio/visual tracks chronologically synchronized; stopword removal + lowercasing; LIWC psycholinguistic lexicon counts per slice over 10 selected categories (anger, death, family, home, humans, negative, positive, religion, sexual, swear — chosen from 43 for consistent frequencies in this violent/interpersonal show); dictionary method preferred over topic modeling for interpretability.
- **Data Reduction / Layout Math:** Dominant-color extraction via modified median-cut quantization (Heckbert → Kruger → Leptonica implementation; modified version over-weights low-frequency colors so a single pink tree still enters the palette — frequency-based palettes fail: they collapse to near-uniform hues); n=10 colors per palette balances under/over-representation; color sorting by HSV (hue→saturation→value) groups similar hues adjacently (loses light-to-dark monotonicity — accepted trade-off); hierarchical aggregation: episode palette = top-10 dominant colors of all its slice palettes CONCATENATED into one image; season palette = top-10 of concatenated episode palettes (memory/runtime savings, clear level connection).

### 3. Visual Encoding Specification
- **Primary Metaphor:** "Visual signature" stack — color on top, dialogue below, aggregates left, details right; the visualization reads top-to-bottom (modalities) and left-to-right (aggregate→detail).
- **Channel Mappings:**
  - *Spatial X / Y:* Shared horizontal time axis (60 slices/episode) linking the color row and the bubble row (same vertical column = same time slice); color blocks stacked in three rows: season-level blocks (top), episode-level (middle), time-slice level (bottom, selected episode); bubble plot — Y = 10 LIWC categories, X = time slice.
  - *Color (Hue / Saturation / Luminance):* THE data channel for the visual track: each slice rendered as a 10-color dominant palette strip (actual frame colors, not mapped hues); text track = uniform gray bubbles so color stays exclusive to the video modality.
  - *Size / Area / Width:* Bubble radius ∝ count of unique words in that LIWC category spoken in the slice; palette strip width per slice fixed.
  - *Shape / Glyph / Texture:* Transparent circular bubbles = word-category presence/intensity; labeled SxE9 blocks for navigation.
  - *Links / Containment:* Chronological axis alignment between the two rows (slice numbers on the axis); hover sync: hovering a color slice highlights its bubbles (arrow marker above the slice plot) and updates the frames panel; both rows update together on season/episode clicks.
- **Detail panels (right side):** season/episode metadata (air dates, viewers, director, writer, runtime), grid of actual video frames from the hovered slice, raw dialogue text of the slice, top-10 spoken words of the episode (including non-LIWC words like character names).

### 4. Interaction & Exploration Mechanics
- **Overview-to-Detail Strategy (Use Case I — scene changes):** scan episode palette strip for dominant-hue transitions (blue slices 10–28 → brown slices 28–36 → blue again at 46 in S2E6 = Frozen North ↔ King's Landing storyline switch) → confirm with the dialogue plot (brown onset coincides with anger/negative burst followed by positive stream) → hover frames to verify location change; critics can compare whether the same blue→brown change recurs across episodes to trace storyline alternation, or contrast single-location vs multi-location episodes.
- **Use Case II — plot points):** the iconic green wildfire explosion of the Battle of Blackwater (S2E9) is detectable AT THE SEASON LEVEL (a green cell in the season block) → click Season 2 → click E9 → spot bright green dominating slices 28–30 → frames confirm the explosion → dialogue track shows unusual SILENCE in a dialogue-packed episode (characters caught off guard) → generalize: search other episodes for sparse/imbalanced dialogue or striking colors to locate plot points lacking distinctive colors.
- **Supported Operators:** click season block → drill to episode colors + text + metadata; click episode block → time-slice palettes + synchronized bubbles; hover color slice → enlarge + frames panel update + bubble highlight; hover bubble → raw dialogue of the slice; arrow time-slice marker for parallel tracking.

### 5. Reusable Design Patterns & Implementation Blueprint
- **Generalization Recipe:**
  1. Sample video at a fixed rate (1 fps) that preserves scene integrity while dropping redundancy; normalize episode length by dividing into a FIXED number of time slices (60) so cross-episode/cross-season visuals are comparable.
  2. Extract per-slice dominant colors with a MODIFIED median-cut quantizer (low-frequency-color-aware) at n≈10; never use pure frequency (palettes collapse); sort palettes by HSV for perceptual neighbor grouping; keep the actual colors as the rendering (data-as-color, color-as-data).
  3. Aggregate hierarchically by concatenating child palettes into one image and re-extracting the top-10 dominants (episode, then season) — cheap, consistent, and visually connected across levels.
  4. Slice subtitles/dialogue with the SAME time boundaries; count interpretable dictionary categories (LIWC subset chosen for corpus fit) instead of latent topics; render category counts as bubbles sized by unique-word count on a shared time axis directly beneath the color strips.
  5. Synchronize modalities on one axis and make hover propagate in BOTH directions (slice → bubbles + frames; bubble → raw dialogue); add a detail column (metadata, real frames, raw text, top words) so every abstraction is verifiable.
  6. The representation is tuned for two signature-detection tasks: scene changes (palette hue transitions corroborated by dialogue-category bursts) and plot points (rare striking colors + dialogue anomalies like silence); design the overview so both can be spotted at the coarsest (season) level.
  7. Position within "artistic information visualization" (Salavon's Titanic color mosaic lineage): aesthetic appeal is a feature — it attracts casual viewers while remaining an analytical instrument for critics/scholars.
- **Scalability & Constraints:** Surface-level representation — dominant colors + LIWC miss semantics (cannot identify specific characters; face recognition/topic modeling proposed as upgrades); LIWC category choice is show-dependent; subtitle speaker attribution absent; qualitative evaluation only (use-case walkthroughs, no user study; enjoyment/satisfaction evaluation proposed); 1 fps sampling can miss sub-second events; fixed 60-slice normalization distorts absolute minute alignment across unequal episodes.
- **When to Use / When NOT to Use:**
  - *Use when:* Exploratory, annotation-free analysis of narrative video collections (series-wide style evolution, scene segmentation, plot-point detection); digital-humanities preliminary analysis of new media without expensive manual annotation; audience-facing "artistic" visualizations of film color/dialogue aesthetics; any multimodal corpus with a visual stream + transcript that can be time-synchronized.
  - *Avoid when:* You need semantic understanding (characters, objects, actions) rather than style signatures; precise shot-boundary detection (color heuristics approximate); audio/music analysis (silence of dialogue ≠ silence of score); long-form continuous streaming (batch offline extraction assumed); quantitative causal claims (no user evaluation yet).