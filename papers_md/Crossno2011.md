![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000000_5871fc545aa9b39e1096f9fd16d2d0e95c47f6ffee8ae65825b99bfb0bb9b457.png)

[Figure Type]: Illustration

The image displays a stylized, abstract graphic composed of overlapping geometric shapes with a patriotic color scheme—red, white, and blue. The central elements include:

- A large white five-pointed star positioned diagonally across the frame.
- A smaller gray five-pointed star in the lower-left foreground, partially obscuring the white star.
- Behind the stars are angular, ribbon-like shapes in red and blue, suggesting motion or layered depth.
- Soft drop shadows beneath each element create a sense of three-dimensionality and separation from the background.
- The composition is set against a plain white background, emphasizing the symbolic forms.

Technical relevance: This figure appears to be a decorative or emblematic illustration rather than a data visualization, system diagram, or scientific photograph. Its design evokes themes of national identity, excellence, or achievement (commonly associated with stars and flag-inspired motifs). It may serve as a header, logo component, or thematic visual in a document related to American institutions, awards, or civic programs. No quantitative data, operational flows, or empirical observations are present; thus, it does not conform to chart, plot, architecture, or microscopy categories.

Key takeaways:
- Symbolic use of stars and flag colors suggests patriotic or institutional branding.
- Layering and shadowing indicate intentional design for visual hierarchy and depth.
- Absence of text, axes, legends, or measurable quantities precludes interpretation as a technical diagram or data representation.
- Likely intended for aesthetic or motivational purposes within a broader document context.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000001_e41674ea179797aef661c255c21daa354057522023381e99faf60cb1fb572cc9.png)

NNSA

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000002_07a214c8fc6019201f9cfae9cb2cfec039e127167d861434a0df95c6594558ef.png)

## TopicView: Visually Comparing Topic Models of Text Collections

November 7, 2011

Patricia Crossno, Andrew Wilson, Timothy Shead, Daniel Dunlavy Sandia National Laboratories

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000003_710b3d79f456db30cd33989498eaa1433f2b72f4af10a584f5d8a1a9cc19a5a1.png)

## Modeling Text Data

- Latent Semantic Analysis (LSA) vs Latent Dirichlet Allocation (LDA)
- Similarities
- Bag-of-words modeling
- Transform text to term-document frequency matrices
- User-defined # of dimensions
- Produce weighted term lists for each concept/topic
- Produce concept/topic weights for each documents
- Results used to compute document relationship measures
- Differences
- LSA: truncated singular value decomposition (SVD) -&gt; correlations (-1 to 1)
- LDA: Bayesian model -&gt; probabilities (0 to 1)
- Output quantities have different ranges and meanings
- Direct numeric comparison not meaningful

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000004_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000005_8a1da8314e71c69cdb89fd161b7e7c23c9d0aee51ef2f2480f137fc3e4d95427.png)

[Figure Type]: Illustration

The image displays a stylized, abstract graphic composed of overlapping geometric shapes with a sense of depth and motion. Key visual elements include:

- A prominent white five-pointed star positioned centrally, appearing to emerge from or be layered over other forms.
- Behind the star, there are angular, ribbon-like shapes in muted tones: one in pale pink/red extending diagonally toward the upper right, and another in light blue/purple visible at the upper left.
- A gray, five-pointed star is partially visible beneath the white star, offset slightly to the lower left, suggesting layering or perspective.
- The background is plain white, emphasizing the foreground elements.
- There are no textual labels, axes, legends, numerical data, or functional annotations present.

Technical relevance: This figure does not convey quantitative data, system architecture, or scientific measurement. It appears to be a decorative or symbolic illustration—possibly used as a logo, emblem, or thematic graphic element in a document. Its design evokes themes of excellence, achievement, or national identity (given the star motif and red/white/blue color palette), but without accompanying text or context, its specific technical or scientific function cannot be determined.

Key takeaways:
- No measurable data or analytical content is present.
- Visual composition suggests symbolic intent rather than informational or procedural representation.
- Cannot be classified as a chart, plot, diagram, or photograph based on current visual evidence.

## Comparing LSA and LDA

- Focus on how models used in applications
- Conceptual content
- Topic models
- Labels
- Document relationships
- Scatter plots
- Graphs
- Landscapes
- TopicView application
- Visually compare and interactively explore models
- Tabbed panels (Conceptual Content &amp; Document Relationships)
- Linked views
- Built using Titan Informatics Toolkit

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000006_8b024c579de48e7c39b305d5fa54950c8c22a7ed5ce8a7963751ba646a25178b.png)

[Figure Type]: Data Visualization (Correlation Matrix with Network Overlay)

This figure displays a correlation matrix of textual terms, overlaid with a network visualization showing inter-term relationships. The matrix is divided into two color-coded regions: a blue region on the left and a pink region on the right, likely indicating different clusters or categories of terms. Each cell in the matrix contains a term (e.g., "attack," "defense," "policy," "military"), suggesting semantic or contextual associations between them.

On the left side of the figure, a vertical list of numbered nodes (1–20) connects via red lines to corresponding rows/columns in the matrix, forming a bipartite graph structure. These connections indicate which terms are linked to specific node identifiers — possibly representing entities, events, or concepts from an external dataset or ontology.

The bottom-left corner includes a legend labeled “Correlation Threshold” with a slider set at 0.5, implying that only correlations above this threshold are visualized. This suggests the matrix may represent cosine similarity, pointwise mutual information, or another measure of term co-occurrence or semantic proximity.

Key takeaways:
- The visualization maps semantic relationships among terms using both a dense matrix and a sparse network overlay.
- Color coding (blue vs. pink) likely reflects clustering results from dimensionality reduction or community detection algorithms.
- The threshold slider allows interactive filtering of weak correlations, enhancing interpretability.
- The numbered nodes on the left suggest integration with an external knowledge base or event log, enabling traceability of term associations to real-world instances.

No numerical values, confidence intervals, or axis units are explicitly shown beyond the threshold indicator. The primary quantitative trend is the density and strength of connections between terms, visually encoded by line thickness and presence/absence based on the threshold.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000007_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000008_87bbeca7da537d19237538d4bc282030b35fd2c37a6dd73707134021d928952e.png)

[Figure Type]: Illustration

This figure is a stylized, abstract illustration featuring two overlapping five-pointed stars rendered in grayscale with soft drop shadows, set against a background composed of diagonal bands in muted red, white, and blue tones. The composition suggests motion or layering, with the stars appearing to emerge from or interact with the colored bands.

Technical relevance:
- The use of stars may symbolize excellence, achievement, or national identity (given the red, white, and blue color scheme reminiscent of the U.S. flag).
- The layered, semi-transparent rendering implies depth and spatial relationship, possibly used to represent hierarchy, priority, or superposition in a conceptual model.
- The absence of text, axes, or quantitative data rules out its classification as a chart, plot, or diagram; it functions purely as a symbolic or decorative graphic element.
- In technical or scientific contexts, such imagery might be employed in presentations or reports to visually reinforce themes of innovation, leadership, or patriotic alignment without conveying empirical data.

Key takeaways:
- No measurable quantities, variables, or operational flows are depicted.
- The figure serves a representational or thematic purpose rather than an analytical one.
- Its design prioritizes visual metaphor over informational density.

High-level Conceptual Similarity

## Bipartite Graph

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000009_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000010_320ea8908ce9b188f76eefb73e2de0b04f916c78ec5ca95ea18389e591f01aea.png)

[Figure Type]: Data Visualization (Conceptual Content View of a Topic Modeling Interface)

This figure displays a screenshot of a software interface titled “TopicView: DUC03-2_mc5_mv-0.9_rank-285_corpu”, which appears to be part of a topic modeling or document analysis system. The view is labeled “Conceptual Content” and shows a matrix-like layout with two main panels:

Left Panel (Pink Boxed Area):
- A vertical list of numbered items from 0 to 29, each associated with a colored bar (blue for even numbers, red for odd numbers).
- These numbers likely represent document IDs or topic clusters.
- Thin lines connect these numbered items to corresponding entries in the right panel, indicating associations or co-occurrences between documents/topics and terms.

Right Panel:
- A grid of text terms arranged in columns labeled 24 through 34 (top row), suggesting these are topic numbers or document indices.
- Each cell contains one or more words (e.g., “meteor”, “satellites”, “netanyahu”, “turkey”, “brazil”, etc.), representing key terms associated with that topic or document.
- The background color alternates between light blue and light pink, possibly indicating different categories or clusters.
- Some rows contain multiple terms per cell, implying multi-word phrases or ranked term lists.

Additional UI Elements:
- Top menu bar: File, Views, Docs.
- Tabs: “Conceptual Content” (active) and “Document Relationships”.
- Bottom-left controls:
  - “LSA Degree 1” toggle (off)
  - “Degree Threshold” slider (set to 0)
  - “LDA Degree 1” toggle (on)
  - “Edge Weight Threshold” slider (range Min: -1.0000, Max: 1.0000)
- Scrollbars indicate the content extends beyond the visible area.

Key Observations:
- The visualization maps relationships between documents/topics (left panel) and their associated lexical content (right panel).
- The connecting lines suggest weighted associations — perhaps based on LDA topic proportions or LSA similarity scores.
- The presence of both “LSA Degree 1” and “LDA Degree 1” toggles suggests the system supports multiple topic modeling algorithms.
- Terms like “netanyahu”, “turkey”, “brazil”, “satellites”, “explosion”, “attack”, “bombing”, “military”, “yugoslav”, “saudi”, “arabia”, “scientists”, “condemned”, “opponent”, “according”, “real”, “democrats”, “trade”, “abdallah”, “relative”, “relative”, “process”, “control”, “expected”, “bomber”, “including”, “saturday”, “national”, “04”, “congress”, “bank”, “silva”, “ciller”, “rebel”, “damascus”, “polls”, “officials”, “story”, “week”, “united”, “pkk”, “cut”, “ministe”, “west”, “paulo”, “da”, “militant”, “iraq”, “reforms”, “states”, “secular”, “virtue”, “fighting”, “de”, “passage”, “car”, “rio”, “market”, “tax”, “budget”, “prime”, “vote”, “israelis”, “netanyal”, “sunday”, “italy”, “minister”, “rebel”, “financial”, “air”, “cabinet”, “accord”, “jerusalem”, “international”, “political”, “parliament”, “crisis”, “election”, “party”, “imf”, “government”, “security”, “attack”, “country”, “military”, “leader”, “trailer”, “docno”, “slug”, “header”, “headline”, “doctype”, “text”, “bc”, “doc”, “story”, “service”, “politics”, “economy”, “agreement”, “measures”, “fund”, “explosio”, “re”, “authorit”, “plane”, “plane”, “fighting”, “de”, “passage”, “car”, “rio”, “market”, “tax”, “budget”, “prime”, “vote”, “israelis”, “netanyal”, “sunday”, “italy”, “minister”, “rebel”, “financial”, “air”, “cabinet”, “accord”, “jerusalem”, “international”, “political”, “parliament”, “crisis”, “election”, “party”, “imf”, “government”, “security”, “attack”, “country”, “military”, “leader”, “trailer”, “docno”, “slug”, “header”, “headline”, “doctype”, “text”, “bc

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000011_87bbeca7da537d19237538d4bc282030b35fd2c37a6dd73707134021d928952e.png)

[Figure Type]: Illustration

The image displays a stylized, abstract graphic composed of overlapping geometric shapes with a patriotic color scheme—primarily red, white, and blue. The central elements include:

- A large, white five-pointed star positioned diagonally across the frame.
- A smaller, gray five-pointed star layered in front of the white one, offset toward the lower-left.
- Behind the stars are angular, ribbon-like shapes in red and blue, suggesting motion or dynamic flow.
- Soft drop shadows beneath the stars and ribbons create a sense of depth and layering.
- The background is plain white, emphasizing the foreground elements.

Technical relevance: This figure appears to be a decorative or symbolic illustration rather than a data visualization, system diagram, or scientific photograph. It may serve as a header, logo element, or thematic accent in a document related to American institutions, military, or civic themes (e.g., NASA, Department of Defense, or educational materials). The use of stars and flag colors suggests an association with national identity or official U.S. government branding. No quantitative data, mathematical operations, or labeled components are present; thus, it does not conform to chart, plot, architecture, or microscopy categories.

Key takeaways:
- Non-data, non-functional diagram; purely illustrative.
- Symbolic use of American iconography (stars, red/white/blue).
- Designed for visual impact, not analytical interpretation.
- Likely intended for contextual or aesthetic purposes within a broader document.

Detailed Conceptual Similarity

## Term Topic Table

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000012_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000013_8531cfbba1d02409e44d93be8e0ba84bfc8a3f9d2c68614ece671bbf29ee21c5.png)

[Figure Type]: System Architecture / Data Visualization (Conceptual Content Map with Document Relationships)

This figure is a conceptual content visualization from the software interface “TopicView DUC03-2_mc-5_mv-0.9_rank-285_corpu”, likely part of a topic modeling or document clustering system (possibly based on Latent Semantic Analysis or LDA). It displays two main panels:

1. **Left Panel: Conceptual Content Nodes (Labeled 0–29)**  
   - These are numbered nodes (0 to 29), each representing a conceptual cluster or topic derived from document analysis.
   - Each node is connected via lines (edges) to corresponding document IDs in the right panel, indicating which documents contain or relate to that concept.
   - The connections are weighted or thresholded, as indicated by the “LSA Degree 1” and “Degree Threshold” sliders at the bottom left, suggesting filtering based on semantic similarity strength.
   - A pink arrow highlights the connection between node “11” and document “35”, possibly indicating a selected or emphasized relationship for inspection.

2. **Right Panel: Document Content Matrix (Documents 24–34)**  
   - This panel lists 11 documents (numbered 24 through 34) in columns.
   - Each cell contains one or more keywords or terms extracted from the respective document, arranged in rows.
   - The terms appear to be stemmed or normalized (e.g., “meteor”, “satellites”, “netanyahu”, “turkey”, “brazil”, “palestin”, etc.), suggesting preprocessing for semantic analysis.
   - The layout implies a term-document matrix where rows represent terms and columns represent documents — a standard structure in NLP and topic modeling.

3. **Interface Elements and Controls**  
   - Tabs labeled “Conceptual Content” and “Document Relationships” indicate this view can switch between conceptual clustering and direct document-linking views.
   - Sliders at the bottom allow adjustment of “LSA Degree 1” and “Degree Threshold”, implying the visualization filters edges based on semantic proximity thresholds.
   - The “Edge Weight Threshold” slider suggests further filtering of connection strength.
   - The window title includes “DUC03-2”, referencing the 2003 Text REtrieval Conference dataset, commonly used in information retrieval research.

4. **Visual Encoding and Relationships**  
   - Lines connect conceptual nodes (left) to document columns (right), showing which documents are associated with which concepts.
   - The density and directionality of lines suggest varying degrees of association — some concepts link to many documents, others to few.
   - The pink border around the right panel may highlight the active or selected set of documents being analyzed.

Key Takeaways:
- This is not a chart or plot but an interactive conceptual map linking abstract topics (nodes 0–29) to concrete textual content (documents 24–34).
- The system enables exploration of how high-level concepts map to specific documents via keyword co-occurrence or semantic similarity.
- The interface supports thresholding and filtering, allowing users to refine the visualization based on relevance or confidence levels.
- The highlighted connection (node 11 → doc 35) may represent a focal point for user investigation — perhaps a surprising or significant association in the dataset.

Language: English (as all labels and text in the image are in English).

LSA Concepts LDA Topics

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000014_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000015_3acdc15d5df951d6df61a196d7e95b26299c36655188c228cfa0a5aed2b9dc0e.png)

[Figure Type]: System Architecture / Data Visualization (Topic Modeling Interface)

This figure displays a screenshot of the TopicView software interface, specifically showing the "Document Relationships" tab for a corpus labeled "DUC03-2_mc-5_mv-0.9_rank-285_corpu". The visualization maps relationships between topics (represented by numbered nodes) and documents (represented by text lists).

1.  **Interface Structure:**
    *   **Left Column (Blue Box):** Represents a set of topics, identified by numerical labels ranging from 0 to 29. These are connected via lines to the right column.
    *   **Right Column (Orange Box):** Represents another set of topics, identified by numerical labels ranging from 32 to 55. These are connected via lines to the left column.
    *   **Center Area:** Contains a dense network of connecting lines (edges) between the left and right topic columns, indicating co-occurrence or similarity relationships.
    *   **Right Panel:** Displays a table with three columns labeled "2", "3", and "38". Each column lists words associated with specific topics. The background colors (light blue, light orange) likely indicate different topic clusters or categories.
    *   **Bottom Controls:** Includes sliders for "LSA Degree 1" and "LDA Degree 1", and radio buttons for "Degree Threshold" and "Edge Weight Threshold". The sliders are set to Min -1.0000 and Max 1.0000.

2.  **Key Visual Elements:**
    *   **Blue Arrow:** Points to the left column of topics (specifically around topic 14).
    *   **Orange Arrow:** Points to the right column of topics (specifically around topic 39).
    *   **Green Lines:** Two distinct green lines connect topics 2 and 3 on the left to topics 38 and 39 on the right, respectively. These stand out from the predominantly brown/reddish lines.
    *   **Word Lists:** The right panel shows word lists such as "croatia", "turkey", "pope", "stepinac", "cardinal", "john", "kurdish", "ocalan", "serbs", "brazil", "vatican", "yugoslavia", "turkish", "jews", "cardoso", "yilmaz", "catholics", "beatification", "elections", "orthodox", "iran", "vatican", "serbs", "catholic", "parliament", "jews", "assembly", "vote", "results", "election", "ankara", "party", etc. These words are associated with the topics listed in columns 2, 3, and 38.

3.  **Quantitative Trends:**
    *   The number of connections between topics is high, indicating a complex network of relationships.
    *   The green lines suggest a specific focus or highlight on the relationship between topics 2-3 and 38-39.
    *   The word lists provide context for the topics, revealing themes related to politics, religion, and international relations (e.g., Croatia, Turkey, Pope, Yugoslavia, Jews, Catholics).

4.  **Technical Relevance:**
    *   This visualization is used in topic modeling to explore the relationships between different topics in a document corpus.
    *   The LSA (Latent Semantic Analysis) and LDA (Latent Dirichlet Allocation) degree sliders allow users to adjust the granularity of the topic modeling.
    *   The word lists help users understand the content of each topic.
    *   The arrows and colored lines are likely user annotations or highlights to draw attention to specific topics or relationships of interest.

In summary, this figure is a technical visualization from a topic modeling tool, showing the relationships between topics and their associated words, with specific highlights on certain topic pairs.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000016_14774ae8ac9e17e0dcad9b61b6812139823e140fcff56449f31f259e8dbfd86b.png)

[Figure Type]: Illustration

The image displays a stylized, three-dimensional graphic featuring two prominent stars — one white and one gray — set against a background with diagonal bands of red, white, and blue. The composition suggests a patriotic or nationalistic theme, likely referencing the United States flag through its color scheme and star motifs. The stars are rendered with shading and perspective to create depth, and they appear to be layered over the colored stripes.

In the bottom-right corner, there is a small inset showing a portion of a computer interface window, including a visible “File” menu item and part of an icon that resembles a document or folder. This suggests the illustration may be embedded within a software application or digital document, possibly indicating its use in a technical, educational, or governmental context where visual symbolism is combined with functional UI elements.

Technical relevance: While not a chart, diagram, or photograph, this illustration serves as a symbolic or decorative element, potentially used to convey themes of national identity, authority, or institutional branding within a digital environment. Its integration with a UI component implies it may be part of a larger system’s visual language or user experience design.

Key takeaways:
- The figure combines symbolic imagery (stars and stripes) with functional UI elements.
- No quantitative data, mathematical operations, or directional flows are present.
- The visual style is illustrative rather than analytical or descriptive of physical phenomena.
- The presence of the “File” menu indicates a software context, suggesting the image may be a screenshot or composite from a desktop application.

## Color-coded Edge Weights

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000017_5fe6dbf5cd7df44e1229f810dcb2400f9a97b92ba91eaa40a58d12840ff08e46.png)

[Figure Type]: Data Visualization (Network Graph with Document Similarity Weights)

This figure displays a network graph visualizing document relationships based on similarity weights, extracted from a software interface titled “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpu”. The visualization maps connections between two sets of documents (labeled numerically 0–29 on the left and 32–59 on the right), with edge colors indicating the strength of similarity.

**Legend Categories:**
- **Red edges**: High similarity weight (as indicated by the red arrow pointing to an edge connecting document 15 to document 39).
- **Gray/Reddish-brown edges**: Medium similarity weight (as indicated by the brown arrow pointing to an edge connecting document 26 to document 53).
- **Green edges**: Low or negligible similarity weight (visible as thin green lines connecting documents 0, 1, 2, and 3 to document 38).

**Axes and Labels:**
- Left vertical axis: Documents labeled 0 through 29 (blue boxes with white numbers).
- Right vertical axis: Documents labeled 32 through 59 (orange boxes with white numbers).
- Bottom control panel includes:
  - “LSA Degree 1” slider (set near minimum, value -1.0000).
  - “Degree Threshold” radio button selected.
  - “LDA Degree 1” slider (set near maximum, value 1.0000).
  - “Edge Weight Threshold” slider (not actively adjusted; range Min -1.0000 to Max 1.0000).

**Quantitative Trends and Observations:**
- The highest density of red (high-weight) edges originates from document 0, connecting to multiple documents on the right (e.g., 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59), suggesting document 0 is highly similar to many others in the corpus.
- Document 15 connects strongly (red edge) to document 39.
- Document 26 connects with medium-weight (grayish-red) edges to documents 53, 59, 48, 30, 57, 58, 50, 45, 46, 49, 43, 39, 47, 52, 41, 35, 40, 44, 56, 51, 36, 37, 34, 31, 38, 33, 32 — indicating broad but moderate similarity.
- Green edges (low weight) are sparse and connect only documents 0, 1, 2, 3 to document 38, implying minimal semantic overlap.
- The right-side panel lists top terms associated with columns 2, 3, and 38 (likely representing different document clusters or topics). For example, column 2 includes “croatia”, “pope”, “stepinac”, “paul”, “ii”, “cardinal”, “john”, “kurdish”, “beatification”, “ocalan”, “croatian”, “serbs”, “brazil”, “vatican”, “cardinal”, “yugoslavia”, “turkish”, “jews”, “cardoso”, “ylmaz”, “catholics”, “beatification”, “communism”, “elections”, “catholic”, “john”, “orthodox”, “croatian”, “zagreb”, “iran”, “croats”, “vatican”, “sainthood”, “serbs”, “faith”, “candidates”, “divisions”, “catholic”, “memory”, “parliament”, “balkans”, “jews”, “bistrica”, “assembly”, “maria”, “vote”, “communist”, “results”, “nazis”, “election”, “regime”, “catholics”, “controversial”, “liners”, “atrocities”, “ankara”, “party”, “desire”. Column 38 includes “croatia”, “pope”, “war”, “stepinac”, “paul”, “ii”, “cardinal”, “beatification”, “ser

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000018_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000019_03f701d74b409a1aad258ff70cd700e862b070af8e30974b966f5ed116e42c95.png)

[Figure Type]: Illustration

The image displays a stylized, three-dimensional graphic featuring two prominent stars — one white and one gray — set against a background with diagonal stripes in red, white, and blue. The composition suggests a patriotic or nationalistic theme, commonly associated with the United States flag. The stars are rendered with shading and perspective to give depth, and they appear to be layered over the striped background.

In the bottom-right corner, there is a partial view of a computer interface element — specifically, a window or dialog box with visible text including “File” and part of another word starting with “To,” likely “Tools” or “Topic.” This indicates that the illustration is embedded within a software application or digital document environment.

Technical relevance: This figure appears to serve as a decorative or symbolic header, watermark, or branding element rather than conveying scientific data or technical architecture. Its presence in a technical or scientific document may indicate institutional affiliation (e.g., U.S.-based organization), thematic alignment (e.g., national standards, defense, or public policy), or simply aesthetic design choice. No quantitative data, mathematical operations, or functional system components are depicted.

Key takeaways:
- The visual elements (stars, stripes) strongly evoke American national symbolism.
- The inclusion of a UI fragment suggests this is a screenshot or embedded graphic from a software interface.
- No measurable data, axes, legends, or architectural flows are present — it is purely illustrative.
- The figure’s purpose is likely contextual or branding-related, not analytical or procedural.

## Linked Selection

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000020_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000021_f4e816f7575a81970d053cdacecf5e92b0a16defbc456452209d7626d85d5a16.png)

[Figure Type]: System Architecture / Data Visualization Interface

This figure displays a screenshot of a software interface titled “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpu”, which appears to be a topic modeling or document relationship visualization tool, likely used in natural language processing (NLP) or information retrieval research. The interface is divided into three main vertical panels and includes interactive elements for selecting concepts, topics, and edges.

---

**Panel 1: Left — “Selected Concepts”**
- Displays a vertical list of numbered nodes (0–29), representing document IDs or concept identifiers.
- Nodes 2 and 3 are highlighted with blue boxes and labeled as “Selected Concepts” via a blue arrow.
- These correspond to specific documents or topics being analyzed in the context of the visualization.
- A green arrow points from node 2 to node 38, indicating a selected edge (relationship) between these two entities.

**Panel 2: Center — “Document Relationships” Tab Active**
- Shows a bipartite graph connecting left-side nodes (concepts/documents) to right-side nodes (topics).
- Left column: numbered nodes (0–29) — same as Panel 1.
- Right column: numbered nodes (32–59) — representing topics or document clusters.
- Edges (lines) connect left and right nodes, colored in shades of red/brown, indicating relationships or co-occurrence weights.
- Some edges are highlighted in green (e.g., between node 2 and node 38), corresponding to “Selected Edges” per the legend.
- The graph visually maps how selected concepts relate to various topics across the corpus.

**Panel 3: Right — “Selected Topics”**
- Contains three sub-columns labeled “2”, “3”, and “38”, each listing keywords associated with those topics.
  - Topic 2: croatia, pope, stepinac, paul, ii, cardinal, john, beatification, croatian, serbs, vatican, yugoslavia, jews, war, catholics, communis, catholic, orthodox, zagreb, croats, sainthood, faith, divisions, memory, balkans, biestrica, marja, communist, nazis, regime, controversial, atrocities, desire
  - Topic 3: turkey, croatia, pope, stepinac, syria, paul, kurdish, ocalan, ii, brazil, cardinal, turkish, jews, card, imaz, beatification, elections, john, croatian, iran, vatican, serbs, candidates, catholic, parliament, jews, assembly, vote, results, election, catholics, ankara, party
  - Topic 38: croatia, pope, war, stepinac, paul, john, ii, cardinal, beatification, serbs, croatian, jews, vatican, catholic, 03, vatican, church, country, communist, regime, thousands, led, step, croats, orthodox, zagreb, communism, saturday, atrocities, roman, visit, catholics, hero
- An orange arrow labeled “Selected Topics” points to column 38, indicating it is currently selected for analysis.
- The content suggests these topics are derived from a corpus related to Yugoslav Wars, Catholic Church figures (Pope John Paul II, Cardinal Stepinac), ethnic conflicts (Serbs, Croats, Jews), and geopolitical actors (Turkey, Iran, Brazil).

**Interactive Controls at Bottom:**
- Sliders labeled “LSA Degree 1” and “LDA Degree 1” suggest the use of Latent Semantic Analysis (LSA) and Latent Dirichlet Allocation (LDA) for topic modeling.
- Threshold controls: “Degree Threshold” and “Edge Weight Threshold” allow filtering of connections based on strength or connectivity.
- Min/Max values set to -1.0000 and 1.0000 respectively, possibly indicating normalized weights or correlation coefficients.

**Legend Annotations (Overlaid on Image):**
- Blue box + arrow: “Selected Concepts” → points to nodes 2 and 3.
- Green arrow: “Green = Selected Edges” → highlights connection between node 2 and node 38.
- Orange box + arrow: “Selected Topics” → points to topic column 38.

---

**Key Takeaways:**
- This is an interactive visualization tool for exploring relationships between documents/concepts and topics in a text corpus.
- Users can select specific concepts (documents) and topics to examine their interconnections.
- The selected edge (green) indicates a direct relationship between concept 2 and topic 38, which may represent a strong thematic link (e.g., both relate

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000022_f8b713a646e68fd39ece0ac4f17188fc68d50d6a3fe87183f1eba18ab43ca990.png)

[Figure Type]: Illustration

This figure is a stylized, abstract illustration featuring two overlapping five-pointed stars rendered in grayscale with soft drop shadows, set against a background composed of diagonal bands in muted red, white, and blue tones. The composition suggests motion or layering, with the foreground star appearing slightly offset and rotated relative to the background star. No text, labels, axes, legends, or quantitative data are present. The visual style is consistent with symbolic or decorative graphics often used in patriotic-themed designs, branding, or conceptual representations of unity, progress, or national identity. Its technical relevance lies in its use as a graphical element rather than a data-driven or functional diagram; it does not convey measurable information, system architecture, or scientific observation.

LSA Document Similarity Graph

## Document Relationship Graphs

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000023_d8788230c98276f106f415e4da3944a157b9f989e11e95311bb92939fcd7a68e.png)

[Figure Type]: Data Visualization (TopicView Interface with Latent Semantic Analysis and Latent Dirichlet Allocation)

This figure displays a screenshot of the TopicView software interface, which performs topic modeling on a corpus of documents. The interface is divided into three main sections:

1. **Latent Semantic Analysis (LSA) Visualization (Left Panel, Blue Border):**
   - This panel shows a 2D scatter plot representing documents as points in a latent semantic space derived from LSA.
   - Each point corresponds to a document ID (e.g., 167, 168, 169, etc.), labeled numerically.
   - Points are color-coded by cluster or topic group, indicated by small colored squares next to each point.
   - Clusters appear spatially grouped, suggesting semantic similarity among documents within each cluster.
   - A red arrow points from this panel to the right panel, indicating a mapping or correspondence between LSA clusters and LDA topics.

2. **Latent Dirichlet Allocation (LDA) Visualization (Center Panel, Orange Border):**
   - This panel presents another 2D scatter plot, but based on LDA topic modeling.
   - Documents are again represented as points, labeled with IDs (e.g., 170, 169, 171, etc.).
   - Color coding again indicates topic assignment or cluster membership under LDA.
   - The spatial arrangement differs from the LSA plot, reflecting different underlying assumptions (probabilistic topic mixture vs. linear algebraic dimensionality reduction).
   - A red arrow originates from the LSA panel and points to this LDA panel, visually linking the two representations.

3. **Document-Topic Coherence Table (Bottom Left):**
   - A table lists document IDs (167–179) in the first column.
   - Columns labeled “2”, “3”, and “38” represent topic proportions or coherence scores for those topics.
   - Values range from ~0.03 to ~0.724, indicating varying degrees of association between documents and topics.
   - Rows are color-coded: green for higher values, blue for lower, possibly indicating strength of topic relevance.

4. **Document Text Preview (Right Panel):**
   - Displays full text of selected documents (IDs 169 and 170), both news stories dated October 1998 about Pope John Paul II’s beatification of Cardinal Stepinac.
   - Text includes metadata such as source (AP), timestamp, and keywords like “Croatia”, “Pope”, “beatification”, “Zagreb”, “fascism”, “communism”.
   - The text is used as input for the topic modeling algorithms shown in the left and center panels.

**Key Takeaways:**
- The figure demonstrates comparative visualization of two topic modeling techniques: LSA (linear algebra-based) and LDA (probabilistic generative model).
- Spatial proximity in both plots suggests that documents with similar content are grouped together, though the grouping differs slightly between methods.
- The table quantifies topic-document relationships, allowing users to assess which topics dominate which documents.
- The red arrows imply a direct mapping or comparison between LSA clusters and LDA topics, possibly for validation or interpretation purposes.
- All textual content is in English; no other languages are present.

[Figure Type]: Data Visualization (TopicView Interface with Latent Semantic Analysis and Latent Dirichlet Allocation)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000024_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

LDA Document Similarity Graph

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000025_544ea7c2299c779443ed1db48d41a1aa28c8e83fe93b3c61b588d2fee860b441.png)

[Figure Type]: Illustration

This figure is a stylized, abstract illustration featuring two prominent five-pointed stars rendered in grayscale with soft drop shadows, suggesting depth and layering. Behind the stars are broad, diagonal bands of color—primarily red and white—with a small section of blue visible in the upper left corner. The composition evokes patriotic symbolism, likely referencing the American flag, though no explicit textual or graphical elements confirm this interpretation.

The image appears to be a decorative graphic element rather than a technical diagram, chart, or photograph. It lacks any labels, axes, legends, data points, or functional annotations that would classify it as a scientific or engineering visualization. Its design suggests use in branding, editorial design, or as a thematic background for content related to national identity, celebration, or civic themes.

Key takeaways:
- No quantitative data, mathematical operations, or system architecture is depicted.
- Visual elements (stars, red/white/blue colors) imply symbolic or cultural reference, not empirical measurement.
- The presence of a partial window frame in the bottom right corner suggests this image may have been cropped from a larger digital interface or document layout, possibly indicating its use within a software UI or web page context.
- Technical relevance is minimal; the figure serves an aesthetic or symbolic function rather than conveying scientific or engineering information.

## Document Topic Table

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000026_db24129ec09a46d30bab149f9c734f1d2b72291d00bee90bbae689f5bfd5fc26.png)

[Figure Type]: Data Visualization (Document-Topic Weights Table with Associated Visualizations)

This figure presents a multi-panel visualization from a topic modeling system, likely Latent Dirichlet Allocation (LDA), as indicated by the “Latent Dirichlet Allocation” label in the top-right panel. The central focus is a table labeled “Document-Topic Weights,” which quantifies the strength of association between documents and topics. This table is visually linked via a pink arrow to two scatter plots above it — one titled “Latent Semantic Analysis” (LSA) and the other “Latent Dirichlet Allocation” — suggesting that the document-topic weights are derived from or used to interpret these latent space representations.

---

**1. Document-Topic Weights Table (Bottom Left Panel):**

- **Structure**: A tabular grid with four columns:
  - Column 1: “document” — lists document IDs (e.g., 167, 168, ..., 179).
  - Columns 2, 3, 4: Numerical values under headers “2”, “3”, “38” — representing topic indices (topics 2, 3, and 38).
  - Rows correspond to individual documents; each cell contains a weight value (float between 0 and 1, presumably normalized).

- **Exact Numerical Values (Sample Rows)**:
  - Document 167: [0.0301, -0.0526, 0.00316] → Note: negative value (-0.0526) may indicate an anomaly or unnormalized output; typically LDA weights are non-negative.
  - Document 169: [0.714, 0.451, 0.724]
  - Document 170: [0.71, 0.449, 0.719]
  - Document 171: [0.717, 0.457, 0.715]
  - Document 172: [0.713, 0.454, 0.717]
  - Document 173: [0.52, 0.341, 0.454]
  - Document 174: [0.463, 0.296, 0.533]
  - Document 175: [0.461, 0.294, 0.505]
  - Document 176: [0.508, 0.295, 0.676]
  - Document 177: [0.505, 0.299, 0.687]
  - Document 178: [0.404, 0.234, 0.499]
  - Document 179: [-0.149, 0.159, 0.0118] → Another negative value; possibly indicates error or raw unnormalized output.
  - Document 180: [-0.178, 0.191, 0.00715]

- **Trends**:
  - Documents 169–172 show consistently high weights for topics 2 and 3 (~0.71) and topic 38 (~0.72–0.74), indicating strong thematic coherence across these documents.
  - Document 173 shows a drop in topic 2 weight (0.52) and topic 38 (0.454), while topic 3 remains moderate (0.341).
  - Documents 176–177 show increasing weight for topic 38 (0.676, 0.687) relative to topics 2 and 3.
  - Documents 179 and 180 exhibit negative weights for topic 2, which is atypical for standard LDA and may suggest preprocessing artifacts, normalization issues, or use of a different model variant (e.g., supervised or contrastive topic modeling).

- **Color Coding**:
  - Rows are color-coded: green for documents 167–178, blue for 179–180. This may indicate clustering, topic dominance, or anomaly detection (blue rows have negative weights).
  - Cells are shaded light blue or white — no legend provided, but shading may reflect magnitude thresholds or topic assignment confidence.

---

**2. Lat

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000027_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

## Linked Term Table and Document Table

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000028_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000029_b38d311ca002aa5bdc26198129b1519191cdae715878beb054f4b5ff14ec0d9d.png)

[Figure Type]: System Architecture / Data Visualization Dashboard

This figure displays a multi-panel technical dashboard from a topic modeling and semantic analysis system, likely built on tools such as LDAvis, TopicView, or a custom visualization framework for document clustering and concept mapping. The interface is divided into four main panels, each serving a distinct analytical function:

---

**Panel 1 (Top Left): Conceptual Content – Document Relationships**

- **Title**: “Conceptual Content” tab selected; “Document Relationships” tab inactive.
- **Layout**: Two vertical columns of terms (concepts) connected by lines representing co-occurrence or semantic association strength.
- **Left Column (Blue Border)**: Contains 38 terms, including:
  - “croatia”, “turkey”, “pope”, “stepinac”, “paul”, “syria”, “kurdis”, “cardinal”, “john”, “ii”, “beatiﬁcation”, “ocalan”, “croatian”, “ii”, “serbs”, “brazil”, “vatican”, “cardinal”, “yugoslavia”, “turkish”, “jews”, “cardoso”, “war”, “yilmaz”, “catholics”, “beatiﬁcation”, “communism”, “elections”, “catholic”, “john”, “orthodox”, “croatian”, “zagreb”, “iran”, “croatia”, “vatican”, “regime”, “communist”, “serbs”, “thousand”, “faith”, “candidates”, “divisions”, “catholic”, “memory”, “parliament”, “balkans”, “jews”, “bistrica”, “assembly”, “marja”, “vote”, “communist”, “results”, “nazis”, “election”, “regime”, “catholics”, “controversial”, “liners”, “atrocities”, “ankara”, “desire”, “party”, “church”, “communism”, “hero”, “italy”, “suffered”, “pkk”, “03”, “virtue”, “thousands”, “zagreb”.
- **Right Column (Orange Border)**: Contains 38 terms, including:
  - “croatia”, “turkey”, “pope”, “war”, “stepinac”, “paul”, “john”, “ii”, “cardinal”, “john”, “beatiﬁcation”, “catholic”, “croatian”, “serbs”, “jews”, “yugoslavia”, “catholic”, “church”, “communist”, “regime”, “thousand”, “led”, “step”, “croats”, “orthodox”, “zagreb”, “saturday”, “vote”, “suffered”, “hero”, “sainthood”, “controversy”, “hundred”, “nazi”.
- **Connections**: Lines connect terms across columns, indicating semantic or contextual relationships. Some lines are thicker or colored differently (e.g., green line between “2” and “38”), possibly denoting high-weight associations or selected clusters.
- **Legend (Bottom Left)**:
  - “LSA Degree 1” — likely Latent Semantic Analysis degree metric.
  - “Degree Threshold” — adjustable slider (set to 1.0000).
  - “LDA Degree 1” — Latent Dirichlet Allocation degree metric.
  - “Edge Weight Threshold” — adjustable slider (set to 1.0000).
  - Color-coded nodes: Blue = LSA Degree 1, Orange = LDA Degree 1.
- **Purpose**: Visualizes how concepts relate across different topic models (LSA vs. LDA), allowing users to explore semantic proximity and cluster coherence.

---

**Panel 2 (Top Right): Latent Semantic Analysis & Latent Dirichlet Allocation Visualizations**

- **Left Sub-panel: “Latent Semantic Analysis”**
  - Scatter plot with 181 points (documents/topics), each labeled with an ID (e.g., 174, 283, 100, 101, etc.).
  - Points are color-coded: red, blue, green, yellow — likely representing different topic clusters or semantic groups.
  - Axes unlabeled but imply 2D projection of high-dimensional semantic space.
  - Clusters visible: e.g., group around 174/283 (blue), 100/101 (red), 220/221 (green).
- **Right Sub-panel: “Latent Dirichlet Allocation”**
  - Similar scatter plot with 181 points, also color-coded (red, blue, green, yellow).
  - Different spatial arrangement than L

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000030_996b07eec5eea11a632ceed00a080fbd66ce00747229965851bd7a36c1abda9e.png)

[Figure Type]: Illustration

The image displays a stylized, abstract graphic composed of overlapping geometric shapes with soft gradients and shadows. The primary elements include:

- A large white five-pointed star positioned centrally, casting a subtle gray shadow beneath it.
- Behind the star, there are layered diagonal bands in muted red and blue tones, creating a sense of depth and motion.
- The background is predominantly white, with faint color transitions suggesting a light source from the upper left.
- In the bottom-right corner, a small portion of what appears to be a computer window or interface element is visible — possibly a taskbar or application frame — indicating this may be a screenshot or digital graphic embedded within a software environment.

Technical relevance: This figure does not represent empirical data, system architecture, or scientific measurement. Instead, it functions as a decorative or symbolic illustration, likely used to convey themes such as patriotism (given the red, white, and blue palette), progress, innovation, or national identity. Its design suggests it was created for use in presentations, reports, or marketing materials rather than for analytical or technical documentation purposes.

Key takeaways:
- No quantitative data, axes, legends, or measurable variables are present.
- The visual language is metaphorical, relying on color symbolism and spatial layering to evoke meaning.
- The partial UI element in the corner implies the image was captured from a digital workspace, reinforcing its context as a graphical asset rather than a standalone scientific figure.

## Document Full Text Reader

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000031_19c29d111c94afb7b7168dcb31ede4daa96e594a61f7ea5f01393371888b594a.png)

[Software Interface Screenshot]: The image displays a software application window titled "TopicView: DC03-2_mc-5_mv-9_9_rank-285_corpu", which appears to be a tool for analyzing and visualizing textual data, likely within the context of topic modeling or document clustering. The interface is divided into several sections:

1. **Top Menu Bar**: Contains options such as "File" and "Views".

2. **Tabs**: There are two tabs labeled "Conceptual Content" and "Document Relationships". The "Conceptual Content" tab is currently active.

3. **Main Display Area**:
   - **Left Panel (Latent Semantic Analysis)**: This section shows a scatter plot with numerous points, each representing a document or topic. The points are color-coded and numbered, indicating different clusters or topics. The background is light blue, and the points are distributed across the plot area.
   - **Right Panel (Latent Dirichlet Allocation)**: This section also displays a scatter plot similar to the left panel but with a different distribution of points. The background is light pink, and the points are similarly color-coded and numbered.

4. **Bottom Panel (Document Table)**: This section contains a table with columns labeled "document", "2", "3", and "38". The rows are numbered from 167 to 181, and the cells contain numerical values. Some rows are highlighted in green, while others are in blue, possibly indicating different categories or states.

5. **Right Sidebar (Document Details)**: This section provides detailed information about specific documents. It includes:
   - **ID: 169**: A news story from APW19991003.0170, dated 10/03/1998, discussing the beatification of Croatian World War II cardinal, Alojzije Stepinac. The text includes details about the event, the reactions, and the historical context.
   - **ID: 170**: Another news story from APW19991003.0180, also dated 10/03/1998, with similar content about the beatification of Cardinal Stepinac.

**Key Takeaways**:
- The software is designed for analyzing and visualizing large sets of textual data, likely using techniques like Latent Semantic Analysis (LSA) and Latent Dirichlet Allocation (LDA).
- The scatter plots in the main display area represent the results of these analyses, with each point corresponding to a document or topic.
- The bottom panel provides a tabular view of the documents, with numerical values that could represent various metrics or scores.
- The right sidebar offers detailed content from specific documents, allowing users to explore the underlying text in more depth.

This interface is useful for researchers or analysts working with large corpora of text, enabling them to identify patterns, clusters, and relationships within the data.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000032_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000033_996b07eec5eea11a632ceed00a080fbd66ce00747229965851bd7a36c1abda9e.png)

[Figure Type]: Illustration

This figure is a stylized, abstract illustration featuring two prominent five-pointed stars rendered in grayscale with soft drop shadows, suggesting depth and layering. The background consists of broad, diagonal bands of color—primarily red, white, and blue—arranged in a sweeping, dynamic composition that evokes motion or energy. A small portion of a computer window interface is visible in the bottom-right corner, indicating this image may be part of a digital presentation or software interface.

The stars are not labeled, nor are there any textual annotations, axis labels, legends, or quantitative data present. The red, white, and blue color scheme strongly suggests an association with the United States flag, though no explicit national symbol or text confirms this. The overall aesthetic is graphic and symbolic rather than technical or empirical.

Technical relevance: This illustration appears to serve a decorative or thematic purpose, possibly used to convey patriotism, national identity, or institutional affiliation within a document or interface. Its lack of measurable data or structured information precludes interpretation as a chart, plot, or system diagram. The presence of the computer window fragment implies it may be embedded in a user interface, potentially for branding or contextual framing.

Key takeaways:
- No quantitative data, axes, or legends are present.
- Visual elements (stars, red/white/blue bands) suggest symbolic or patriotic intent.
- Not suitable for scientific analysis or technical documentation requiring precision.
- Likely intended for aesthetic or branding purposes within a digital environment.

## Linked Selection

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000034_76105bf462bd90a12b55be4b9a950c3a4db15057ceede6a3dcca0d859f7c6d9b.png)

[Figure Type]: Data Visualization (TopicView Interface with Latent Semantic Analysis and Document Selection)

This figure displays a screenshot of the TopicView software interface, specifically showing a “Conceptual Content” view that integrates latent semantic analysis (LSA) visualization with document selection and metadata. The interface is designed for exploring thematic clusters in a corpus of documents.

---

**1. Title and Subtitle:**
- Main window title: “TopicView: DUC03-2_mc-5_mv-09_rank-285_corpus”
- Tab labels: “Conceptual Content” (active) and “Document Relationships”
- Panel titles:
  - Left panel: “Latent Semantic Analysis”
  - Right panel: “Latent Dirichlet Allocation”

---

**2. Legend Categories and Axis Labels:**
- No explicit legend categories are shown; however, the LSA plot uses color-coded clusters (blue, red, green, etc.) to represent thematic groups.
- The table at bottom left has columns labeled: “document”, “2”, “3”, “38” — these likely correspond to topic IDs or cluster identifiers from the LSA model.
- Numerical values in the table range from ~0.03 to ~0.724, representing similarity scores or topic weights for selected documents.

---

**3. Exact Numerical Values and Trends:**
Selected documents (highlighted in green in the table) and their corresponding topic weights:

| Document | Topic 2   | Topic 3   | Topic 38  |
|----------|-----------|-----------|-----------|
| 169      | 0.714     | 0.451     | 0.724     |
| 170      | 0.71      | 0.449     | 0.719     |
| 171      | 0.717     | 0.457     | 0.715     |
| 172      | 0.713     | 0.454     | 0.717     |
| 173      | 0.52      | 0.341     | 0.454     |
| 174      | 0.463     | 0.296     | 0.533     |
| 175      | 0.461     | 0.294     | 0.505     |
| 176      | 0.508     | 0.295     | 0.676     |
| 177      | 0.505     | 0.299     | 0.687     |
| 178      | 0.404     | 0.234     | 0.499     |

Trend: Documents 169–172 show high similarity across all three topics (especially Topic 2 and 38), while documents 173–178 show decreasing weights in Topic 2 and increasing in Topic 38, suggesting a gradient in thematic relevance.

---

**4. Visual Elements and Annotations:**
- Red boxes highlight:
  - Document ID 169 in the LSA plot (top-left cluster, blue nodes).
  - Document ID 170 in the LDA plot (central cluster, blue nodes).
  - Document ID 169 in the right-side text pane (metadata and snippet).
  - Document ID 170 in the bottom-right text pane (metadata and snippet).
  - The entire row of selected documents (169–178) in the table.
- Arrows connect the highlighted elements to the label “Selected Documents”, indicating that these are the documents currently selected for inspection.
- Text snippets for documents 169 and 170 include keywords such as “Croatia”, “Pope John Paul II”, “beatiﬁcation”, “Stepinac”, “World War II”, “fascism”, “communist”, “Yugoslavia”, etc., indicating the thematic content relates to post-Yugoslav history, religious figures, and political transitions.

---

**5. System Architecture / Data Flow:**
- The interface appears to be part of a topic modeling pipeline:
  - Input: Corpus of documents (DUC03-2_mc-5_mv-09_rank-285_corpus)
  - Processing: Two topic models — Latent Semantic Analysis (LSA) and Lat

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000035_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

## Document Full Text Reader

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000036_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000037_64296ee81c17f3a3eef75dac902e7aaace818a8c628a8ed56813dd9c4a55d40e.png)

[Figure Type]: System Architecture / Data Visualization Interface

This figure displays a screenshot of a software application interface—likely a topic modeling or document analysis tool (e.g., TopicView)—showing multiple synchronized views for exploring semantic relationships between terms and documents. The interface is divided into four main panels, with red annotations highlighting key interactions.

---

**Panel 1 (Top Left): Term List with Conceptual Content Tab Active**

- **Title/Label**: “Conceptual Content” tab selected; “Document Relationships” tab available but inactive.
- **Content**: A vertical list of terms (e.g., “croatia”, “turkey”, “pope”, “stepinac”, “paull”, “cardinal”, “john”, “beatification”, “ocalan”, “croatian”, “ii”, “serbs”, “brazil”, “vatican”, “cardinal”, “yugoslavia”, “turkish”, “jews”, “cardoso”, “yugoslavia”, “war”, “ylmaz”, “catholic”, “beatification”, “03”, “communism”, “elections”, “vatican”, “catholic”, “john”, “church”, “orthodox”, “croatian”, “zagreb”, “iran”, “croats”, “vatican”, “regime”, “sainthood”, “serbs”, “thousands”, “faith”, “candidates”, “led”, “divisions”, “catholic”, “step”, “memory”, “parliament”, “croats”, “balkans”, “jews”, “orthodox”, “bistrica”, “assembly”, “zagreb”, “marija”, “vote”, “communism”, “communist”, “results”, “saturday”, “nazis”, “election”, “atrocities”, “regime”, “catholics”, “roman”, “controversial”, “liners”, “visit”, “atrocities”, “ankara”, “catholics”, “desire”, “party”, “hero”, “church”, “communism”, “suffered”, “hero”, “italy”, “sainthood”, “suffered”, “pkk”, “controversial”, “03”, “virtue”, “thousands”, “zagreb”, “nazi”).
- **Annotations**:
  - Red box labeled “2” highlights the term “croatia” at the top of the list.
  - Red arrow points from “croatia” to the right panel, indicating selection.
  - Another red arrow points from the same term to the bottom-left panel, suggesting it triggers visualization updates.
- **Sidebar**: Vertical numbered list (1–38) on the far left, likely representing document IDs or clusters.
- **Bottom Controls**: Sliders for “LSA Degree 1”, “Degree Threshold”, “LDA Degree 1”, “Edge Weight Threshold”, with min/max values (-1.0000 to 1.0000).

---

**Panel 2 (Top Right): Two Semantic Network Visualizations**

- **Left Sub-panel**: “Latent Semantic Analysis”
  - Scatter plot with colored nodes (red, blue, green, purple) connected by lines.
  - Nodes labeled with numbers (e.g., 174, 283, 199, 100, 101, 141, 144, 234, 132, 136, 128, 220, 221, 150, 156, 170, 169, 250, 259, 266, 279, 288, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333,

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000038_0a8e77bc5890990f5dda17689beae7ab3d5c9ea2b69da73ce8266bd59a596243.png)

[Figure Type]: Data Visualization (Sankey-style network diagram with filtering controls)

This figure displays a high-dimensional topic-document relationship visualization from the TopicView software, specifically for the corpus “DUC03-2_mc-5_mv-0.9_rank-285_corpu”. The main panel shows a dense, vertically oriented network of connections (edges) between two sets of nodes:

- Left-side nodes: labeled 0 through 29 (blue background), representing topics or conceptual units.
- Right-side nodes: labeled 32 through 59 (red background), representing documents or document clusters.

The edges connecting these nodes are rendered as colored lines (primarily red and blue, with some white highlights) that converge toward the center, forming a funnel-like structure. White diamond-shaped markers appear along vertical dotted lines in the center, possibly indicating alignment points or significant correlation thresholds.

Below the visualization, a control panel is highlighted with a magenta border and labeled “All Edges”, indicating that currently all possible edges (connections) between topics and documents are being displayed without filtering.

Control parameters visible include:
- “LSA Degree 1” and “LDA Degree 1” — likely referring to Latent Semantic Analysis and Latent Dirichlet Allocation models at degree 1, suggesting multivariate or higher-order relationships are being visualized.
- “Degree Threshold” — an unselected radio button option for filtering edges based on node degree.
- “Edge Weight Threshold” — selected radio button, with a slider ranging from Min = -1.0000 to Max = 1.0000, allowing users to filter edges by their weighted strength (possibly cosine similarity, correlation, or normalized edge weights).

No explicit legend categories or axis labels with units are present beyond the node numbering and control labels. The visualization does not show confidence intervals or statistical extremes but rather a qualitative representation of relational density and connectivity patterns across the topic-document space.

Key takeaways:
- The visualization reveals strong central convergence of topic-document relationships, suggesting a few core topics are highly connected to many documents.
- The use of LSA and LDA Degree 1 implies the underlying model captures both semantic similarity (LSA) and probabilistic topic distribution (LDA) at a single level of abstraction.
- The current view (“All Edges”) includes all connections regardless of weight, which may obscure weaker but potentially meaningful relationships; users can refine this via the Edge Weight Threshold slider.
- The interface suggests interactive exploration capabilities for analyzing topic modeling results in information retrieval or text mining contexts.

This visualization serves as an exploratory tool for understanding the structure and density of relationships between topics and documents in a large corpus, aiding in interpretation of latent semantic structures.

## Edge Weight Slider

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000039_92182f8ecdc68e0423a4e2e8b7067846ea0a1851aae3b5f4189a03fd532d17b6.png)

[Figure Type]: Data Visualization (Network Graph with Filtering Controls)

This figure displays a network graph visualizing relationships between two sets of nodes, labeled numerically from 0 to 59. The left column contains blue-outlined nodes (0–29), and the right column contains red-outlined nodes (32–59). Purple lines (edges) connect specific pairs of nodes across the two columns, indicating associations or correlations. A large pink text overlay reads “Low Weight Edges,” suggesting that only edges with low weights are displayed — likely filtered via controls at the bottom.

At the bottom, within a magenta-bordered control panel, two filtering options are presented:
- “LSA Degree 1” and “LDA Degree 1” — these appear to be toggleable views or metrics for edge weighting, though no radio buttons are selected.
- “Degree Threshold” — an unselected option.
- “Edge Weight Threshold” — selected via a radio button, indicating active filtering based on edge weight values.
- Below this, a horizontal slider bar is shown with a black fill extending from Min = -1.0000 to Max = -0.3385, implying that only edges with weights in this range are currently visible.

The graph shows several connections:
- Node 17 (left) connects to node 49 (right).
- Node 14 connects to node 50.
- Nodes 9, 8, 7, 6 (left) connect to nodes 35, 47, 52, 41 (right) — multiple edges converge on node 47 and 52.
- Nodes 5, 4, 3, 2, 1, 0 (left) connect to nodes 34, 31, 38, 33, 32 (right) — again, multiple edges target lower-numbered right-side nodes.

No axis labels, units, or legends are present beyond the node numbers and control panel text. The visualization appears to represent document-topic or concept-document relationships (as suggested by the window title “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpu”), possibly derived from LSA (Latent Semantic Analysis) or LDA (Latent Dirichlet Allocation) models, where edge weights reflect similarity or association strength.

Key takeaways:
- The graph is filtered to show only “low weight edges” within the range [-1.0000, -0.3385].
- The “Edge Weight Threshold” filter is active; “Degree Threshold” and topic-degree toggles (“LSA Degree 1”, “LDA Degree 1”) are inactive.
- Node connectivity is asymmetric: some right-side nodes (e.g., 47, 52, 34, 32) receive multiple incoming edges, while most left-side nodes have one or zero outgoing edges.
- The visualization likely serves to highlight weak but meaningful associations in a topic modeling or document clustering context, possibly for outlier detection or refinement of model outputs.

Note: The window title suggests this is part of a system analyzing the DUC03 corpus (a standard text retrieval evaluation dataset), using multi-view (mv) and ranked (rank) components, with 285 documents or topics involved.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000040_a2a1c84226fb7ff028a82161a0abe92c0c8f2d2e9bda0cf8827ffa459164a061.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000041_b3d6dff7b22f3d17a448eb96d8734ef14b47cee964f734ea296142cbf29fc5a5.png)

[Figure Type]: Data Visualization (Network Edge Weight Filter Interface)

This figure displays a software interface from a topic modeling or document analysis tool, specifically showing a “Document Relationships” view under the “TopicView” application. The window title indicates it is processing data from “DUC03-2_mc-5_mv-0.9_rank-285_corpu”, suggesting participation in the DUC (Document Understanding Conference) 2003 task with specific parameters: 2 clusters, 5 topics per cluster, 0.9 similarity threshold, rank 285, and corpus-based evaluation.

The main visualization area presents two vertical columns of numbered nodes (0–29 on the left, 32–59 on the right), representing documents or topic-document associations. Horizontal red lines connect pairs of nodes across the columns, indicating relationships — likely co-occurrence, similarity, or semantic linkage — between documents or topics. These connections are labeled as “High Weight Edges” in large pink text overlaid at the bottom, implying that only edges above a certain weight threshold are displayed.

Below the graph, a control panel allows filtering of edge weights:
- Two sliders labeled “LSA Degree 1” and “LDA Degree 1” suggest the use of Latent Semantic Analysis and Latent Dirichlet Allocation models to compute edge weights.
- A horizontal slider bar with a black fill indicates the current “Edge Weight Threshold” setting.
- Numerical input fields show:
  - Min: 0.4325
  - Max: 1.0000
  - The active threshold appears to be set near the maximum (black bar extends fully to the right), meaning only the strongest edges (weights ≥ ~1.0) are shown — though visually, many edges are displayed, suggesting either the threshold is not yet applied or the display shows all edges regardless of filter state.

Key observations:
- Nodes are ordered numerically but not necessarily by weight; some high-numbered nodes (e.g., 59, 58, 57) have no visible connections, while lower-numbered ones (e.g., 2, 3, 4) have multiple or longer edges.
- Edge lengths vary slightly, possibly reflecting different weights or distances, though no scale is provided.
- The interface suggests interactive exploration of document-topic relationships using probabilistic topic models (LDA/LSA).
- The overlay text “High Weight Edges” implies this view is filtered to show only significant relationships, yet the presence of numerous edges contradicts a strict high-threshold interpretation unless the threshold is dynamically adjusted or mislabeled.

Technical relevance:
This visualization supports interpretability of topic models by allowing users to inspect which documents or topics are strongly linked, aiding in validation, debugging, or domain-specific insight extraction. The ability to adjust thresholds enables sensitivity analysis of model outputs.

In summary, this is an interactive network visualization interface for exploring document relationships derived from topic modeling, with configurable edge weight filtering based on LSA and LDA metrics.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000042_ad5b568a8bed91de58ddb0d33e374fa2b077bc2c0182b6f8c1bda2df4d87089a.png)

[Figure Type]: Data Visualization (Network/Relationship Diagram)

This figure displays a bipartite network visualization titled “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpu”, representing document relationships derived from topic modeling or semantic similarity analysis. The diagram consists of two vertical columns of numbered nodes — left column labeled 0–29 (blue background), right column labeled 32–59 (red background) — with edges connecting corresponding documents across the two sets, indicating pairwise relationships.

Key visual elements:

- **Nodes**: 
  - Left side: Documents indexed 0 to 29 (inclusive), displayed in blue rectangular boxes.
  - Right side: Documents indexed 32 to 59 (inclusive), displayed in red rectangular boxes.
  - Total nodes: 30 on left, 28 on right → total 58 unique document identifiers shown.

- **Edges**: 
  - Multiple straight lines connect nodes between the two columns, representing relationships (e.g., co-occurrence, similarity, or linkage based on LDA/LSA models).
  - Edge colors vary: mostly reddish-brown, some darker gray/black, suggesting different weights or types of relationships.
  - Some edges are thickened or overlaid, possibly indicating higher weight or multiple connections.

- **Control Panel (highlighted in pink box)**:
  - Contains sliders and thresholds for filtering relationships:
    - “LSA Degree 1” slider (left)
    - “Degree Threshold” radio button (selected)
    - “LDA Degree 1” slider (right)
  - Below this panel:
    - “Min: 1.000” and “Max: 1.0000” fields, likely representing edge weight range.
    - “Edge Weight Threshold” label, suggesting user-defined filtering of connections based on strength.

- **Tabs at top**:
  - “Conceptual Content” and “Document Relationships” — current view is “Document Relationships”.

- **Overlay text**:
  - Large pink text “Both degree 1” superimposed over the control panel, emphasizing that both LSA and LDA models are set to degree 1 (i.e., first-order neighborhood or direct links only).

Interpretation:

This visualization maps relationships between two sets of documents (possibly from different corpora, time periods, or clustering results) using either Latent Semantic Analysis (LSA) or Latent Dirichlet Allocation (LDA). The “Degree 1” setting implies only direct associations are displayed, excluding higher-order or indirect links. The degree threshold being active suggests users can filter out weak or spurious connections by adjusting the slider. The color variation in edges may reflect varying confidence scores or weights computed during model inference.

Technical relevance:

Such visualizations are used in information retrieval, text mining, and digital humanities to explore semantic proximity or structural connectivity among documents. The dual-model comparison (LSA vs. LDA) allows analysts to assess how different dimensionality reduction techniques capture document similarity. The interface supports interactive exploration via thresholding, enabling focused analysis on strong or significant relationships.

No numerical trends or statistical summaries are presented beyond the UI controls; the primary quantitative data lies in the edge weights (not individually labeled) and node indices. The figure serves as an exploratory tool rather than a result-reporting chart.

Final note: The filename “DUC03-2_mc-5_mv-0.9_rank-285_corpu” suggests this is part of a TREC DUC (Document Understanding Conference) evaluation task, possibly involving multi-view (mv) or multi-corpus (corpu) analysis with ranking (rank-285) and threshold (0.9) parameters.

## Edge Degree Sliders

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000043_3b9081871c36da170ad0e079da60333f059c13c7cced8b536d3210fa8e513c05.png)

[Figure Type]: System Architecture / Diagram

This figure displays a user interface from a software application titled “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpu”, which appears to be part of a topic modeling or document analysis system. The interface is structured into two main tabs: “Conceptual Content” (active) and “Document Relationships”.

The central visualization is a bipartite graph connecting two sets of nodes:
- Left column: Blue-labeled nodes numbered 0 through 29 (inclusive), representing one set of entities (likely documents or topics).
- Right column: Red-labeled nodes numbered 32 through 59 (inclusive), representing another set of entities (possibly related documents, subtopics, or clusters).

Lines (edges) connect specific left-side nodes to right-side nodes, indicating relationships. Notably:
- Node 0 on the left connects to nodes 32, 33, 38, and 31 on the right.
- Nodes 1–29 on the left are connected to various nodes on the right, with dense connections from lower-numbered left nodes (e.g., 0–10) to higher-numbered right nodes (e.g., 32–59).
- Some connections are straight horizontal lines (e.g., 28→53, 27→59, 26→48), while others are diagonal (e.g., 0→32, 0→33, 0→38, 0→31), suggesting different types or weights of relationships.

Below the graph, there is a control panel highlighted by a pink rectangle containing:
- A slider labeled “LSA Degree 0” on the left.
- A radio button labeled “Degree Threshold” in the center.
- A slider labeled “LDA Degree 1” on the right.
- Below this, additional controls include “Edge Weight Threshold” with Min/Max fields set to -1.0000 and 1000 respectively.

Overlay text at the bottom (not part of the original UI) reads:
- “LSA = 0” in blue
- “LDA = 1” in orange
- “= 1” in orange below LDA

These overlays likely indicate that the current configuration uses LSA (Latent Semantic Analysis) at degree 0 and LDA (Latent Dirichlet Allocation) at degree 1, possibly for filtering or weighting edges in the relationship graph.

Technical relevance:
This diagram illustrates how a topic modeling tool visualizes inter-document or inter-topic relationships using a network graph. The sliders allow users to adjust thresholds for semantic similarity (LSA) and probabilistic topic distribution (LDA), enabling exploration of document co-occurrence or thematic linkage patterns. The “Degree Threshold” option suggests filtering based on connection strength or path length. The overlay annotations imply experimental or comparative settings between LSA and LDA methods within the same framework.

Key takeaways:
- The system supports dual-method analysis (LSA and LDA) with adjustable degrees.
- Visual connections represent inferred relationships between document/topic entities.
- User controls enable dynamic filtering of relationship strength via degree and weight thresholds.
- The interface is designed for exploratory analysis of large document corpora (as suggested by “DUC03-2”, likely referring to the 2003 Text REtrieval Conference corpus).

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000044_e3fb230455be99fa2266661f3478daae0d90b4d344fb8631faf93994b00f7cc1.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000045_47acc2e8eafb3ad91ce240c602e8ac338baa9621748012c38dea7b43ec3c3659.png)

[Figure Type]: System Interface Screenshot with Overlay Annotations

This image is a screenshot of a software interface titled “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpu”, likely part of a topic modeling or document analysis tool. The main view displays a bipartite graph under the tab “Conceptual Content”, showing relationships between two sets of nodes labeled numerically from 0 to 29 (left column, blue boxes) and 32 to 59 (right column, orange boxes). Lines connect corresponding nodes across the two columns, indicating associations — possibly topic-document mappings or concept-entity links.

At the bottom of the interface, there is a control panel with sliders and thresholds:
- A slider labeled “LSA Degree 1” on the left and “LDA Degree 0” on the right, with a central knob labeled “Degree Threshold”.
- Below that, a checkbox labeled “Edge Weight Threshold” with a value field set to “1.000”.

Overlaid on the lower portion of the image are large, hand-drawn-style annotations in blue and orange:
- “LSA = 1” in blue text, positioned near the left side of the overlay.
- “LDA” in orange text, positioned near the right side.
- “= 0” in orange text, placed below “LDA”.

These overlays appear to be user-added annotations highlighting parameter settings: LSA (Latent Semantic Analysis) degree is set to 1, while LDA (Latent Dirichlet Allocation) degree is set to 0. This suggests the user is configuring or comparing two different topic modeling algorithms within the same visualization environment.

Key takeaways:
- The interface visualizes conceptual content via a network graph connecting two ranked sets of entities.
- Parameters for LSA and LDA are explicitly adjustable via degree thresholds.
- The overlay emphasizes that LSA is configured at degree 1 and LDA at degree 0, which may reflect algorithmic tuning for specific analytical goals (e.g., sparsity vs. density in topic representation).
- The title indicates this is from the DUC03 corpus (Document Understanding Conference 2003), suggesting use in information retrieval or text mining research.

No numerical trends, confidence intervals, or mathematical operations beyond the displayed thresholds are present. The figure serves as an annotated system state rather than a data plot or architectural diagram.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000046_fc04c3d3099314311fceb4acb2555640f2eb235e2f172a45a9b4b284157f1307.png)

[Figure Type]: Illustration

This figure is a stylized, abstract illustration featuring two five-pointed stars rendered in grayscale with soft drop shadows, positioned diagonally across the frame. The background consists of broad, sweeping bands of color—primarily pink and white—with a small triangular region of blue visible in the upper-left corner. No text, labels, axes, legends, or numerical data are present.

The composition suggests motion or progression, possibly symbolizing advancement, achievement, or transition. The overlapping stars may imply hierarchy, comparison, or sequential stages. The use of shadowing adds depth and dimensionality, enhancing the perception of spatial relationship between the elements.

Technical relevance: This image does not convey quantitative or structural information typical of scientific diagrams or charts. It functions as a decorative or symbolic graphic, likely intended to evoke themes such as excellence, innovation, or forward momentum within a document context. Its design prioritizes visual impact over informational density.

Key takeaways:
- No measurable data or labeled components are present.
- Visual metaphor dominates; interpretation relies on symbolic association rather than empirical content.
- Suitable for use as a header, section divider, or thematic accent in non-technical or semi-formal documents.

## Case Studies

- Alphabet Data (synthetic)
- 26 clusters, 10 documents each
- Each document contains only words starting with a single letter
- Each algorithm given concept/topic count of 26
- Document Understanding Conference (DUC) Data (real world)
- 30 clusters, ~10 documents each
- Human categorized around particular topic/event
- Associated Press articles
- New York Times articles
- Each algorithm given concept/topic count of 30

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000047_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

## Alphabet Data

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000048_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000049_b9413ee5a893d610a41b40e9038c1bd4a184e45c902cf395829238577b13bac1.png)

[Figure Type]: Data Visualization (Topic Modeling Comparison)

This figure presents a side-by-side comparison of two topic modeling techniques—Latent Semantic Analysis (LSA) on the left and Latent Dirichlet Allocation (LDA) on the right—applied to a corpus labeled “Isa_lda_data_t0p05_nd_10_corpu” (likely indicating a 10-topic LDA model with 5% noise or threshold, though exact meaning is context-dependent). The visualization is rendered in the TopicView software interface, as indicated by the window title.

---

**Left Panel: Latent Semantic Analysis**

- **Title**: “Latent Semantic Analysis”
- **Visual Structure**: A scatter plot where each cluster represents a topic. Topics are identified by numerical labels (e.g., 57, 55, 134, 131, etc.), with some topics appearing as merged or overlapping clusters (e.g., “242 243”, “219 213”, “171 170”).
- **Cluster Representation**: Each topic is visualized as a group of colored squares (likely representing documents or terms associated with that topic), arranged spatially to reflect semantic similarity. Clusters are color-coded (purple, brown, green, blue, red, cyan, magenta) to distinguish different topics.
- **Spatial Distribution**: Topics are relatively well-separated, suggesting distinct thematic groupings. Some topics appear isolated (e.g., topic 96 at bottom center), while others form dense groups (e.g., topics 242/243 near top center).
- **Quantitative Observations**:
  - Total visible topic labels: ~30–40 unique topic IDs (many are paired or tripled, e.g., “221 220”, “182 183”, “190 191”).
  - No axis labels or scale indicators; positioning is likely based on cosine similarity or multidimensional scaling (MDS) of term vectors.
  - No legend or key provided for colors or shapes.

---

**Right Panel: Latent Dirichlet Allocation**

- **Title**: “Latent Dirichlet Allocation”
- **Visual Structure**: A network graph (force-directed layout) where nodes represent topics (labeled numerically, e.g., 97, 25, 6, 95, 162, etc.) and edges represent co-occurrence or similarity between topics.
- **Node Representation**: Each topic is a small colored square (same color palette as LSA panel?), with a numeric label. Nodes vary slightly in size or position, possibly reflecting topic coherence or document count (though not explicitly stated).
- **Edge Representation**: Red lines connect topics, indicating relationships (e.g., shared documents, semantic proximity, or correlation). The density of connections suggests high inter-topic overlap or ambiguity in topic separation.
- **Spatial Distribution**: Topics are densely interconnected, forming a complex web. Some topics are peripheral (e.g., 83, 47, 19), while others are central hubs (e.g., 162, 153, 55).
- **Quantitative Observations**:
  - Visible topic labels: ~60–80 unique topic IDs (many are single-digit or double-digit, e.g., 1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18, 19, 22, 23, 24, 25, 27, 28, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84,

## Alphabet Data

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000050_4cd6d4234d1e5b76c79ef44fcc6a7c3c26da1702e6680ae66ffae6598891e4ad.png)

[Figure Type]: Data Visualization (TopicView Interface for LSA/LDA Analysis)

This figure displays the graphical user interface of a software tool named “TopicView,” specifically analyzing a corpus labeled “lsa_lda_data_t0p05_nd_10_corpu.” The interface is divided into two main panels: “Conceptual Content” on the left and “Document Relationships” on the right. The left panel visualizes document-topic associations using a bipartite graph, while the right panel presents tabular content from selected topics.

---

**Left Panel: Conceptual Content (Bipartite Graph)**

- **Structure**: A bipartite graph with two sets of nodes — blue squares on the left (labeled 0–25) and red/orange/green squares on the right (labeled 0–49). Lines connect documents (left) to topics (right), indicating membership or relevance.
  
- **Color Coding**:
  - Blue nodes (0–25): Likely represent documents.
  - Red/Orange nodes (e.g., 26, 29, 33): Represent topics.
  - Green nodes (e.g., 2, 33): Highlighted as selected or active; green lines indicate strong associations between these documents and topics.

- **Legend at Bottom**:
  - “LSA Degree 1” (gray box)
  - “Degree Threshold” (selected radio button)
  - “LDA Degree 1” (gray box)
  - Slider bar labeled “Min -1.0000” to “Max 1.0000”, with “Edge Weight Threshold” option available but not selected.

- **Visual Trends**:
  - Strongest connections (green lines) link documents 0, 2, and 33 to topic 33.
  - Document 2 connects to topics 26, 29, and 33.
  - Document 33 connects only to topic 33.
  - Many documents connect to multiple topics, suggesting overlapping thematic content.

---

**Right Panel: Document Relationships (Tabular View)**

- **Columns**: Labeled with topic IDs: 0, 1, 2, 26, 29, 33.
- **Rows**: Each row contains a list of terms associated with that topic, sorted by frequency or relevance (descending order implied).
- **Highlighted Topics**:
  - Topic 0: Terms include “oarkin”, “oacquired”, “oaced”, “oantiquity”, “oadoption”, “oamplifier”, “oamidon”, “oaoess”, “oabwc”, “oabatecola”, “oasig”, “oaggreko”, “oasborman”, “oaneufeld”, “oaizu”, “oaresty”, “oarundle”, “oalt”, “oassert”, “oattbbs”, “oaddison”, “oautomotive”, “oalec”, “oaguirre”, “oairn”.
    - Common prefix “o-” suggests these may be truncated or stemmed forms of words starting with “o”.
  - Topic 1: Terms include “varmlegal”, “vath”, “vapplications”, “vautomatic”, “vdfetch”, “valamb”, “vasglaw”, “vandorphrase”, “vadv”, “varchaeology”, “vabarnett”, “vadama”, “vakwilliams”, “vana”, “vabatecoj”, “varslanian”, “varsenic”, “varistocrats”, “vabs”, “vameorl”, “vatmosphere”, “vawmlaw”, “vattysmiimi”, “vattybrms”, “vappliance”.
    - Prefix “va-” or “var-” suggests legal, administrative, or governmental themes.
  - Topic 2: Terms include “eabesadalaw”, “ealejandro”, “eangelia”, “eagarcia”, “eastanley”, “eaccept”, “eahuvia”, “eaggressor”, “eavislaw”, “eaboutinternet”, “ealtos”, “eagas”, “eawansbor”, “eajkriegerlaw”, “earchambault”, “eaylstock”, “eafricas”, “eapalenzuela”, “eann”, “eahinds”, “ealtogether”, “eanti”, “eatlanta”, “eaglata”, “eadvanstar”.
    - Mix of names, legal terms, and geographic references; possibly related to international law or policy.
  - Topic 26: Terms include “eann”, “ragainst”, “aenlle”,

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000051_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

## Alphabet Data

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000052_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000053_6fdf5f4c80ee7f8dcfc11a8e71e1efbf37e1112a4a63d27ff0a90a4f86729d65.png)

[Figure Type]: System Architecture / Data Visualization Interface

This figure displays a software interface titled “TopicView: Isa_Ida_data_t0p05_nd_10_corpu”, which appears to be a topic modeling visualization tool for analyzing a corpus of text documents. The interface is structured into three main panels:

1. **Top Left Panel – Latent Semantic Analysis (LSA)**  
   - Displays a 2D scatter plot of document-topic clusters, where each colored square represents a document or topic cluster.
   - Numbers such as 134, 242, 158, 160, etc., are overlaid on the plot, likely indicating document IDs or cluster identifiers.
   - The spatial arrangement suggests semantic proximity: documents/topics that are closer together share more similar latent semantic structures.
   - No explicit axis labels or units are shown; the plot is qualitative and exploratory.

2. **Top Right Panel – Latent Dirichlet Allocation (LDA)**  
   - Shows another 2D scatter plot, this time representing topic distributions derived from LDA.
   - Similar to LSA, it uses colored squares with overlaid numbers (e.g., 97, 95, 25, 83, 106) to denote document or topic IDs.
   - The clustering pattern differs from LSA, reflecting the probabilistic nature of LDA in modeling documents as mixtures of topics.
   - Again, no axis labels or units are provided; the visualization serves to reveal topical groupings.

3. **Bottom Left Panel – Document-Topic Coherence Table**  
   - A tabular view showing document IDs (rows: 139–150) and their coherence scores across selected topics (columns: 0, 1, 2, 26, 29, 33).
   - Values are presented in scientific notation (e.g., 5.56e-15) or decimal form (e.g., 0.412, 0.147).
   - Topic 26 and 29 have higher coherence values (e.g., 0.042, 0.0551), while topics 0, 1, and 2 show very low values (near zero), suggesting these topics are less coherent or sparsely represented in these documents.
   - Document 140 has notably high coherence for topic 33 (0.147), indicating strong association.
   - The table allows users to inspect which topics dominate specific documents.

4. **Right Panel – Document Preview with Topic Highlighting**  
   - Displays excerpts from individual documents (ID: 140, 141, 142) with highlighted terms corresponding to active topics.
   - For example, in ID: 140, the word “oarkin” is highlighted in red, matching the topic label “Group: 14”.
   - In ID: 141, “oarkin” is again highlighted, suggesting it is a key term associated with that topic.
   - The text is tokenized and lowercased (e.g., “oannapolis oaronkson oapplies”), indicating preprocessing for topic modeling.
   - This panel enables users to validate topic relevance by inspecting actual content.

**Key Takeaways:**
- The system integrates multiple topic modeling techniques (LSA and LDA) for comparative analysis.
- It provides both global (scatter plots) and local (table + text preview) views of document-topic relationships.
- Coherence scores allow quantitative assessment of topic quality per document.
- Highlighted terms in document previews enable human-in-the-loop validation of topic assignments.
- The interface supports exploratory data analysis in natural language processing, particularly for large corpora like the one referenced (“Isa_Ida_data...”).

No mathematical operations or directional flows are depicted beyond the implicit computation of topic coherence and clustering. The figure is primarily a visualization dashboard for interpreting unsupervised topic models.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000054_19187135cea251e4a2e5f680683b2a7c24bbb80a17aef58b1dd699747de0cf9f.png)

[Figure Type]: Illustration

The image displays a stylized, abstract graphic composed of overlapping geometric shapes with a patriotic color scheme. The primary elements include:

- A large white five-pointed star positioned centrally and slightly to the right.
- A smaller gray five-pointed star located in the lower-left quadrant, partially overlapping the white star.
- Behind the stars are broad diagonal bands: one pinkish-red band extending from the upper-right toward the center, and another pale blue or lavender band visible in the upper-left corner.
- Subtle drop shadows beneath the stars suggest depth and layering, giving the composition a three-dimensional appearance despite its flat design.
- The background is predominantly white, with no visible text, labels, axes, legends, or numerical data.

Technical relevance: This figure does not represent a chart, plot, system architecture, or scientific diagram. It appears to be a decorative or symbolic illustration—possibly used as a header, watermark, or thematic element in a document related to American patriotism, national identity, or civic themes. Its lack of quantitative or structural information precludes analysis under technical/scientific visualization standards. No measurable values, directional flows, or operational modules are present.

Key takeaways:
- The figure is non-functional for data interpretation or system modeling.
- Visual language suggests symbolic representation rather than informational content.
- No textual or numerical annotations are available for rigorous analysis.

## Alphabet Data

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000055_f557c581bb23c71e074d0421bb75f3346b4bc925158f32391a20e1fc9c7fb5a4.png)

[Figure Type]: System Architecture / Data Visualization (Document Relationship Mapping)

This figure displays two side-by-side windowed interfaces from a software application titled “TopicView,” likely part of a text mining or topic modeling tool (e.g., LDA-based analysis). Each window visualizes document relationships within a corpus, specifically labeled as “Isa_Ida_data_t0p05_nd_10_corpu” and “Isa_Ida_data_t0p05_nd_10_corpu” — suggesting identical or near-identical datasets, possibly under different processing conditions or views.

Each window contains:
- A toolbar with “File”, “Views”, and icons for folder, power (reset?), and “Docs”.
- Two tabs: “Conceptual Content” (selected) and “Document Relationships”.
- A bipartite graph layout showing connections between two sets of nodes:
  - Left column: Blue rectangular nodes labeled 0 to 25 (26 total).
  - Right column: Orange rectangular nodes labeled 33 to 49 (17 total).
- Lines (edges) connect left nodes to right nodes, representing relationships — likely co-occurrence, similarity, or association strength between documents or topics.

In the left window (“Isa_Ida_data_t0p05_nd_10_corpu”), the graph is sparse: only a few edges are drawn, connecting specific pairs such as:
- Node 25 → 49
- Node 24 → 30
- Node 23 → 39
- Node 22 → 42
- Node 21 → 45
- Node 20 → 36
- Node 19 → 41
- Node 18 → 27
- Node 17 → 51
- Node 16 → 37
- Node 15 → 29
- Node 14 → 31
- Node 13 → 34
- Node 12 → 44
- Node 11 → 40
- Node 10 → 28
- Node 9 → 50
- Node 8 → 35
- Node 7 → 43
- Node 6 → 47
- Node 5 → 48
- Node 4 → 32
- Node 3 → 38
- Node 2 → 26
- Node 1 → 46
- Node 0 → 33

In the right window (same title), the same node labels appear, but the graph is dense: nearly every left node connects to multiple right nodes, forming a complex web of interconnections. This suggests either:
- A different threshold for edge inclusion (e.g., lower similarity cutoff),
- A different algorithmic output (e.g., probabilistic vs. binary),
- Or a different view mode (e.g., showing all possible associations rather than significant ones).

No axis labels, units, legends, or numerical values beyond node IDs are present. The visualization does not quantify relationship strength — it only indicates presence/absence of connections.

Key takeaways:
- The system maps document-level or topic-level associations using a bipartite graph.
- The left view shows a filtered or thresholded set of relationships; the right view shows a more comprehensive or unfiltered set.
- Node numbering may represent document IDs, topic IDs, or cluster assignments — context is missing.
- The software interface suggests interactive exploration of textual data structures, possibly for validation or interpretation of topic models.

No speculation beyond visual evidence: no mathematical operations, directional flows, or quantitative metrics are depicted. The figure serves as a qualitative comparison of relationship density under two conditions within the same dataset.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000056_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000057_626f56c8a92f239539a3c2bea6d5631c94fd18088be032694ff572149e9a0b05.png)

[Figure Type]: Illustration

The image displays a stylized, abstract graphic composed of overlapping geometric shapes with soft gradients and shadows. The primary elements include:

- A large white five-pointed star positioned centrally, casting a subtle gray shadow beneath it.
- Behind the star, there are layered diagonal bands in muted red, pink, and blue tones, creating a sense of depth and motion.
- In the bottom-right corner, a small portion of a user interface element is visible — specifically, a window or panel with a light gray border, containing an icon (resembling a document or folder) and partial text reading “Fil” (likely truncated from “File” or similar).

Technical relevance: This appears to be a decorative or branding illustration, possibly used as a background or header in a technical or scientific document. The use of patriotic colors (red, white, blue) and stars may suggest themes of national identity, innovation, or institutional affiliation. The UI fragment indicates this image was captured from a digital interface, likely during document editing or viewing.

Key takeaways:
- No quantitative data, axes, legends, or measurable values are present.
- The figure serves a visual or symbolic function rather than conveying empirical information.
- The presence of a UI element suggests the image is a screenshot or cropped view from software, not a standalone scientific diagram.

No speculation beyond visual evidence is provided.

## DUC Data

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000058_401eb1bafcc6fa0268bc121405171e2d229f75e0c16577567c88b4c83b1dc864.png)

[Figure Type]: Data Visualization (TopicView Interface with Conceptual Content Network Graphs)

This figure displays two side-by-side screenshots of the TopicView software interface, specifically showing the “Conceptual Content” tab. Both windows are titled “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpu”, indicating they represent the same corpus or dataset under identical configuration parameters, but likely different visualization states or filtering conditions.

Each window presents a bipartite network graph connecting two sets of nodes:
- Left column: Blue-labeled nodes numbered 0 to 29 (representing concepts or topics).
- Right column: Orange-labeled nodes numbered 32 to 55 (also representing concepts or topics, possibly from a different semantic space or clustering).

Edges (lines) connect nodes between the left and right columns, representing relationships or associations between concepts. The density and thickness of edges vary significantly between the two panels.

Key quantitative controls visible at the bottom of each panel:
- Sliders labeled “LSA Degree 1” and “LDA Degree 1”, suggesting latent semantic analysis and latent Dirichlet allocation models are being used to compute concept relationships.
- A toggle for “Degree Threshold” and “Edge Weight Threshold”.
- In the right panel, the “Edge Weight Threshold” slider is set to Min = 0.1760, while in the left panel it appears unset or at default (Min = -1.0000). This explains the difference in edge density: the right panel filters out weaker connections, yet still shows a highly interconnected structure, especially among lower-numbered nodes (0–15 on left, 32–47 on right).

Primary visual trends:
- Left panel: Sparse connections; most edges originate from nodes 0–15 on the left and terminate in nodes 32–47 on the right. Nodes 16–29 on the left have very few or no outgoing edges.
- Right panel: Much denser network, particularly concentrated in the lower half of both columns. Nodes 0–15 on the left show extensive connections to nodes 32–55 on the right, forming a dense subgraph. Upper nodes (16–29) remain sparsely connected.

Technical relevance:
The visualization illustrates how concept-to-concept relationships evolve under different weighting thresholds in a topic modeling framework. The shift from sparse (left) to dense (right) connectivity suggests that lowering the edge weight threshold reveals latent semantic associations that were previously filtered out. The asymmetry in connection patterns may reflect directional or asymmetric similarity measures inherent in LSA/LDA-based co-occurrence or correlation matrices.

No units are provided for edge weights or degrees, as these are likely normalized or dimensionless scores derived from the underlying vector space models.

In summary, this figure demonstrates the sensitivity of conceptual network visualization to thresholding parameters in topic modeling tools, revealing how filtering affects perceived semantic structure within a document corpus.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000059_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000060_c3552f1e3ec3f634cbab78063536fc07a99a85e9b6d83d6c97d1bafb868a399a.png)

[Figure Type]: Illustration

The image displays a stylized, abstract graphic composed of overlapping geometric shapes with soft gradients and shadows. The primary elements include:

- A large white five-pointed star positioned centrally, casting a subtle gray shadow beneath it.
- Behind the star, there are angular, ribbon-like forms in pastel tones: light pink (occupying the upper right), pale lavender/blue (upper left), and muted red/pink (lower center).
- The shapes appear layered, with the white star in the foreground and the colored ribbons receding into the background, creating a sense of depth through shading and overlap.
- No text, labels, axes, legends, or numerical data are present.
- The composition is non-representational and lacks functional diagrammatic structure (e.g., no modules, flows, or operations).

Technical relevance: This figure does not convey scientific, technical, or quantitative information. It appears to be a decorative or branding element—possibly part of a logo, cover design, or visual identity system—rather than an analytical or explanatory illustration. Its use in a technical or scientific document would likely serve aesthetic or thematic purposes (e.g., representing innovation, dynamism, or national symbolism) rather than conveying data or system logic.

Key takeaways:
- No measurable quantities, trends, or system components are depicted.
- Visual language relies on color, form, and layering for symbolic or emotional impact.
- Absence of textual or structural annotations precludes interpretation as a chart, plot, or diagram.

## DUC Data

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000061_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000062_6e97b77224d7a24c6a48f8efe3c9a1b5d8790e6e9589be1720893b8218d0b930.png)

[Figure Type]: Data Visualization (Three side-by-side network graphs from a TopicView application)

This figure displays three identical software interface windows, each showing a “TopicView” visualization of document relationships within a corpus. Each window is titled “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpus”, indicating it pertains to the 2003 Document Understanding Conference (DUC) evaluation task, specifically using a modified corpus with rank 285.

Each window contains:
- A left panel labeled “Conceptual Content” displaying numbered nodes (0–29) representing topics or concepts, connected by lines to corresponding nodes in the right panel.
- A right panel labeled “Document Relationships” listing terms (e.g., “croatia”, “turkey”, “fire”, “sweden”) associated with those topics, arranged in two columns per window (labeled “2 3 38”, “7 51”, “10 40” respectively — likely indicating topic IDs or clustering groups).
- Red lines connect matching concept-document pairs across panels, indicating co-occurrence or semantic association strength.
- One green line appears in each graph, connecting node 7 to node 51 (left), node 7 to node 51 (middle), and node 10 to node 40 (right) — possibly highlighting a specific high-weight or thresholded relationship.
- At the bottom of each window are sliders for “LSA Degree 1”, “Degree Threshold”, and “LDA Degree 1”, with ranges from -1,000 to 1,000, suggesting adjustable parameters for latent semantic analysis (LSA) and latent Dirichlet allocation (LDA) weighting.
- The legend indicates that red lines represent “Degree Threshold” connections, while blue boxes around node numbers indicate selected or active topics.

Key quantitative observations:
- Left graph: Topics 0–29 mapped to 38 document-related terms; strongest connections appear between topics 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29 and their respective document terms.
- Middle graph: Topics 0–29 mapped to 51 document-related terms; similar connectivity pattern but with additional terms like “chechnya”, “russia”, “kidnapped”, “hostages”, “ransom”, “breakaway”, “zealand”, “maskhadov”, “britons”, “village”, “08”, “hickey”, “held”, “brazil”, “granger”, “telecom”, “cardoso”, “palestinian”, “heads”, “abducted”, “missing”, “israel”, “region”, “gunmen”, “darren”, “petschi”, “palestinians”, “found”, “bodyguard”, “ruslan”, “aslan”, “musayev”.
- Right graph: Topics 0–29 mapped to 40 document-related terms; includes terms such as “fire”, “sweden”, “dance”, “hall”, “goteborg”, “teen”, “swissair”, “died”, “crash”, “victims”, “60”, “friday”, “carlsson”, “site”, “immigrants”, “set”, “blaze”, “30”, “floor”, “teen”, “children”, “young”, “dead”, “windows”, “young”, “halloween”, “city”, “candles”, “injured”, “hans”, “scene”, “scene”, “400”, “building”, “friends”, “children”, “floor”, “smoke”, “evening”, “minutes”, “thursday”, “site”, “60”, “expressen”, “officials”, “stairway”, “immigrants”, “agers”, “swedish”, “flowers”, “saw”, “exit”, “blaze”, “lennart”, “winders”, “cockpit”, “minutes”, “saw”, “17”, “capacity”, “immigrant”, “injured”, “newspaper”, “rescue”, “hospital”, “emergency”.

Primary trends:
- All three graphs show dense interconnections between conceptual topics and document terms, suggesting strong semantic overlap or co-occurrence in the underlying corpus.
- The green lines highlight specific high-strength associations (possibly above a degree threshold), which

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000063_87bbeca7da537d19237538d4bc282030b35fd2c37a6dd73707134021d928952e.png)

[Figure Type]: Illustration

The image displays a stylized, abstract graphic composed of overlapping geometric shapes with a patriotic color scheme. The primary elements include:

- A large white five-pointed star positioned centrally and slightly to the right.
- A smaller gray five-pointed star located in the lower-left quadrant, partially overlapping the white star.
- Behind the stars are broad diagonal bands of color: red (top-right), white (middle), and blue (top-left), arranged in a pattern reminiscent of the United States flag’s stripes and canton.
- Subtle drop shadows beneath the stars suggest depth and layering, giving the composition a three-dimensional appearance despite its flat, illustrative style.

Technical relevance: This figure appears to be a decorative or symbolic illustration rather than a technical diagram, chart, or data visualization. It likely serves as a visual motif representing national identity, patriotism, or institutional affiliation (e.g., U.S. government, military, or civic organizations). Its design prioritizes symbolic communication over quantitative or functional information. No labels, axes, legends, or measurable data are present; thus, it does not convey empirical or architectural information.

Key takeaways:
- The figure is non-functional in a technical sense and should not be interpreted as containing analytical or operational data.
- Its aesthetic purpose is symbolic, using iconic American imagery (stars and stripes) to evoke themes of unity, freedom, or national pride.
- Any attempt to extract numerical, structural, or procedural information from this image would be speculative and unsupported by visual evidence.

## DUC Data

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000064_799d8843cac71b1f29b0eadc36aa1ae3e219e2673781fc14d2fc5429b0cf95ab.png)

[Figure Type]: Data Visualization (Topic Modeling Output)

This figure displays a tabular output from a topic modeling software interface, specifically “TopicView,” as indicated by the window title: “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpu.” The interface shows three columns labeled with integers — 9, 11, and 44 — which represent distinct topics identified in a corpus of documents (likely from the DUC 2003 text collection, given the filename). Each column lists the top 10 most representative terms (keywords) associated with that topic, ranked by relevance or frequency within the topic.

Column 9 (light blue background):
- pinochet
- spanish
- chile
- rights
- human
- palestinian
- chilean
- commission
- palestinians
- britain

Column 11 (light blue background):
- pinochet
- fire
- spanish
- chile
- sweden
- timor
- britain
- dance
- chilean
- indonesia

Column 44 (light pink background):
- pinochet
- spanish
- chile
- arrest
- britain
- british
- human
- law
- london
- rights

Key Observations:
- All three topics share “pinochet” and “spanish” as top terms, suggesting a strong thematic overlap centered on Augusto Pinochet, the former Chilean dictator, and his international legal proceedings.
- Topic 9 and Topic 44 both include “chile,” “britain,” “human,” and “rights,” indicating they may relate to human rights abuses, extradition cases, or diplomatic involvement (e.g., UK’s role in Pinochet’s arrest).
- Topic 11 includes more geographically diverse terms (“sweden,” “timor,” “indonesia”) and unrelated terms like “fire” and “dance,” suggesting it may be a broader or noisier topic, possibly capturing global events or less coherent associations.
- The color coding (blue vs. pink) may indicate clustering or grouping of similar topics — for instance, Topics 9 and 11 are grouped under one color scheme, while Topic 44 is visually separated, perhaps reflecting different semantic clusters or confidence levels.
- The interface includes tabs (“Conceptual Content” and “Document Relationships”), implying this view focuses on keyword representation per topic rather than document co-occurrence or similarity metrics.

No numerical values, confidence intervals, or quantitative trends beyond term ranking are presented. The visualization serves to interpret latent topics extracted via probabilistic modeling (likely Latent Dirichlet Allocation or similar), enabling human analysts to understand what each topic represents based on its dominant vocabulary.

Takeaway: This is a qualitative interpretive tool for topic modeling, not a quantitative chart. It reveals thematic structure in a document corpus, highlighting recurring concepts around Pinochet, Chile, Spain, Britain, and human rights — with Topic 11 appearing less coherent or more diffuse than the others.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000065_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000066_87bbeca7da537d19237538d4bc282030b35fd2c37a6dd73707134021d928952e.png)

[Figure Type]: Illustration

This figure is a stylized, abstract illustration featuring two overlapping five-pointed stars rendered in grayscale with soft drop shadows, set against a background composed of diagonal bands in muted red, white, and blue tones. The composition suggests motion or layering, with the stars appearing to emerge from or interact with the colored bands.

Technical relevance:
- The use of stars may symbolize excellence, achievement, or national identity (given the red, white, and blue color scheme reminiscent of the U.S. flag).
- The layered, semi-transparent rendering implies depth and spatial relationship, possibly used to convey hierarchy, progression, or integration of concepts.
- The absence of text, axes, or quantitative elements rules out its classification as a chart, plot, or data visualization.
- As an illustration, it likely serves a decorative or symbolic function within a document—perhaps introducing a section on awards, patriotism, innovation, or strategic goals.

Key takeaways:
- No numerical data, labels, or measurable variables are present.
- Visual metaphor dominates; interpretation depends on contextual usage in the source document.
- Design choices (color palette, shadowing, overlap) suggest intentional aesthetic and symbolic intent rather than informational density.

## DUC Data

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000067_f6159051225f747cbcff225f5bc331bfedb10f20ab7645c2d7599c07aa556034.png)

[Figure Type]: Data Visualization (Topic Modeling Output)

This figure displays a screenshot of a software interface titled “TopicView: DUC03-2_mc-5_mv-0.9_rank-285_corpu”, which presents the output of a topic modeling algorithm applied to a corpus of documents. The interface is structured into two tabs: “Conceptual Content” (active) and “Document Relationships”. The active tab shows three columns labeled with integers — 6, 21, and 36 — representing distinct topics identified by the model. Each column lists keywords associated with that topic, ranked by relevance or frequency within the topic.

Column 6 (light blue background):
Keywords: iran, assembly, liners, tehran, elections, supreme, hard, moderates, bin, results
Interpretation: This topic centers on political events in Iran, including elections, parliamentary bodies (“assembly”, “supreme”), and possibly references to moderate factions or leadership (“moderates”, “bin” — potentially referring to Bin Laden or a similar figure, though contextually ambiguous without further data).

Column 21 (medium blue background):
Keywords: kosovo, tribunal, yugoslav, crimes, arbour, belgrade, yugoslavia, games, serb, war
Interpretation: This topic relates to the Kosovo conflict and Yugoslav wars, including references to international tribunals (likely ICTY), locations (Belgrade, Yugoslavia), actors (Serb), and events (crimes, war). “Arbour” likely refers to Louise Arbour, former UN High Commissioner for Human Rights involved in war crimes tribunals. “Games” may be an outlier or refer to metaphorical usage (e.g., “games of war”), but lacks clear contextual grounding here.

Column 36 (light red/pink background):
Keywords: kosovo, iran, elections, hard, tribunal, assembly, war, candidates, crimes, council
Interpretation: This topic appears to be a hybrid or transitional topic, combining elements from both Column 6 (Iran, elections, assembly) and Column 21 (Kosovo, tribunal, war, crimes). It may represent a document or set of documents discussing multiple geopolitical issues simultaneously, or it may indicate a less coherent topic due to overlapping themes. The presence of “candidates” and “council” suggests electoral or institutional processes, possibly linking Iranian elections with international councils or tribunals.

Technical Context:
- The filename suggests this is from the DUC (Disaster Understanding Challenge) 2003 dataset, processed using a topic modeling system (possibly LDA or similar) with parameters mc=5 (number of clusters?), mv=0.9 (minimum variance threshold?), rank=285 (number of documents ranked?), and corpu (corpus identifier).
- The visualization ranks topics by some metric (possibly coherence, frequency, or relevance score), though no explicit axis labels or units are provided beyond the topic IDs (6, 21, 36).
- The color-coding (blue vs. pink) may indicate topic similarity, clustering, or confidence levels — darker shades may denote more coherent or dominant topics.

Key Takeaways:
- Topic 6 is strongly associated with Iranian politics.
- Topic 21 is strongly associated with the Kosovo/Yugoslav conflict and international justice mechanisms.
- Topic 36 exhibits thematic overlap between Iran and Kosovo, suggesting either multi-topic documents or a less distinct topic boundary.
- The interface allows users to explore conceptual content and document relationships, indicating its use in information retrieval, text mining, or digital humanities research.

No quantitative trends, confidence intervals, or mathematical operations are visually presented beyond the topic IDs and keyword lists. The figure serves as a qualitative exploration tool for interpreting latent semantic structures in textual corpora.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000068_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

## DUC Data

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000069_80b19fad748e48035485b8404ffa49f4267b522a19a1228c5791038558c21e8d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000070_2688a37a91de900f706ec80375fa9e3259a01ae052428c06006e7c86aceab14f.png)

[Figure Type]: Data Visualization (Topic Modeling Comparison)

This figure presents a side-by-side comparison of two topic modeling techniques—Latent Semantic Analysis (LSA) on the left and Latent Dirichlet Allocation (LDA) on the right—applied to a corpus labeled “DUC03-2_mc-5_mv-0.9_rank-285_corpu” as shown in the window title. The visualization is rendered within a software interface titled “TopicView,” with menu options for “File” and “Views,” and tabs for “Conceptual Content” and “Document Relationships.”

Left Panel: Latent Semantic Analysis
- Title: “Latent Semantic Analysis”
- Visual Structure: A scatter plot of document-topic clusters represented by colored squares (each square likely corresponds to a document or topic instance), grouped into spatially proximate clusters.
- Clusters are labeled with numerical identifiers (e.g., 262, 50, 159, 100, 101, 143, 288, 234, 44, 132, 150, 221). These numbers likely represent document IDs or topic indices.
- Color coding appears to group related documents/topics (e.g., green squares clustered near 262; purple/red clusters around 50, 159; blue/purple near 234).
- No explicit axes, units, or legend are provided. The layout suggests a 2D embedding space derived from LSA’s singular value decomposition, where proximity indicates semantic similarity.
- Spatial distribution shows multiple disconnected clusters, indicating distinct topical groupings in the corpus under LSA.

Right Panel: Latent Dirichlet Allocation
- Title: “Latent Dirichlet Allocation”
- Visual Structure: A network graph where nodes (colored squares) represent documents or topics, connected by red lines indicating relationships (possibly co-occurrence, similarity, or topic overlap).
- Nodes are also labeled with numbers (e.g., 170, 169, 250, 251, 252, 253, 254, 255, 256, 257, 138, 130, 135, 132, 217, 211, 209, 41, 44, 46, 73, 111, 119, 79, 50, 54, 55, 52, 56, 288, 291, 292, 294, 295, 284, 283, 282, 279, 274, 272, 231, 201, 264, 265, 266, 267, 268, 269, 270, 271, 273, 275, 276, 277, 278, 280, 281, 285, 286, 287, 289, 290, 293, 296, 297, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 336, 337, 338, 339, 340, 341, 342, 343, 344, 345, 346, 347, 348, 349, 350, 351, 35

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000071_5b041b5bf883d50a4469980bc3489f8e0d462d384afa232e634ac7d12b0f8520.png)

[Figure Type]: Illustration

This figure is a stylized, abstract illustration featuring two overlapping five-pointed stars rendered in grayscale with soft drop shadows, set against a background composed of diagonal bands in muted red, white, and blue tones. The composition suggests motion or layering, with the stars appearing to emerge from or interact with the colored planes.

Technical relevance:
- The use of layered geometric shapes (stars) over a tricolor band may symbolize national identity, achievement, or institutional branding — commonly seen in logos for government agencies, patriotic campaigns, or educational institutions.
- The grayscale rendering of the stars contrasts with the saturated background, drawing visual focus to the symbolic elements while maintaining a clean, modern aesthetic.
- The diagonal orientation of the background bands imparts a sense of dynamism or forward momentum, often used in design to convey progress, innovation, or action.
- No text, labels, axes, or quantitative data are present; therefore, this is not a chart, plot, or diagram but rather a graphic element likely intended for decorative or emblematic purposes within a document layout.

Key takeaways:
- Symbolic imagery rather than informational content.
- Designed for visual impact and thematic reinforcement, not data representation.
- Likely part of a header, footer, or section divider in a technical or scientific publication where national or institutional affiliation is being subtly communicated.

## Conclusions

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Crossno2011_artifacts/image_000072_2e9c42ffe1c8a285ac488aa205765e69fe72b79bfe13949691eeec6f0b1ef244.png)

- LSA concepts provide good summarizations over broad document groups
- LDA topics are focused on smaller groups
- LDA's limited groups and probabilistic mechanism provides better labeling
- LSA's document relationships do not include extraneous connections between disparate topics