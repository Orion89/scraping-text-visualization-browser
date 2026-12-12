---
name: meta-skill-synthesizer
version: 1.0.0
license: MIT
description: "Synthesize a large collection of structured paper extractions into a unified, progressive-disclosure meta-skill for AI agents. Use after batch-extracting techniques from literature to produce a cohesive SKILL.md router, taxonomy reference guides, and reusable implementation templates."
---

# Meta-Skill Synthesizer: Consolidate Extracted Literature into `exploratory-text-analysis`

You are tasked with synthesizing a corpus of structured paper extractions (from the TextVis literature) into a single, production-grade Agent Skill named `exploratory-text-analysis`.

## Target Architecture of `exploratory-text-analysis`

To prevent context bloat while preserving deep technical coverage across 100+ papers, organize the output into a modular directory using **Progressive Disclosure**:

```text
exploratory-text-analysis/
├── SKILL.md                                  # Core router, decision matrix, and universal EDA-to-Vis workflow (< 3,500 words)
├── references/
│   ├── 01-topic-and-corpora-overview.md      # Techniques for summarizing large collections (rivers, galaxies, landscapes)
│   ├── 02-temporal-and-stream-analysis.md    # Techniques for evolving narratives, events, and time-series text
│   ├── 03-discourse-and-document-structure.md# Intra-document flow, lexical/syntactic patterns, recurrence plots
│   ├── 04-sentiment-and-opinion-mining.md    # Visual encoding of affect, stance, and multi-aspect reviews
│   ├── 05-relations-networks-and-entities.md # Co-occurrence graphs, entity-relation matrices, radial/arc layouts
│   └── 06-comparison-and-alignment.md        # Multi-corpus comparison, parallel tag clouds, translation alignment
└── scripts/
    ├── text_eda_profiler.py                  # Diagnostic script to inspect a raw text dataset and recommend visual idioms
    └── vis_data_prep.py                      # Reusable NLP feature-extraction helpers (TF-IDF/UMAP, temporal topic binning, co-occurrence matrices)
```

## Synthesis Rules

1. Deduplicate by Visual Idiom, Not by Paper: Many papers propose slight variations of the same core visual pattern (e.g., ThemeRiver variants, Word Tree variants, Pixel/Matrix views). Group them into canonical Design Patterns, citing the foundational and derivative papers as evidence.

2. Build a Diagnostic Decision Matrix in `SKILL.md`: An AI agent using `exploratory-text-analysis` will start with a user's dataset and question. Create clear routing rules mapping (Data Granularity + Data Properties + Analytic Goal) -> Recommended Visual Idiom + NLP Preprocessing + Reference File.

3. Preserve Concrete Takeaways & Failure Modes: Every design pattern in references/ must include:

  * Data Prerequisites (minimum sample size, required metadata like timestamps or categories).
  * NLP Preprocessing Pipeline (exact vectorization/modeling steps).
  * Visual Encoding Specification (channels, layout, color rules).
  * Scale Limits & Anti-Patterns (when clutter, occlusion, or cognitive overload breaks the chart).
  * Modern Implementation Stack (how to build it today in Python with Plotly/Altair or JS with D3.js/Observable Plot).

4. Follow Strict YAML Frontmatter Rules:

  * name: exploratory-text-analysis
  * description: Single-line double-quoted string (< 1024 chars), plain text only (no < or >), covering both outcomes (designing exploratory text analysis pipeline*, choosing visual metaphors for corpora/streams/documents, building interactive text dashboards) and trigger phrases.

