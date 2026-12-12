## Organic Visualization of Document Evolution

Ignacio Perez-Messina

Computer Science Dept. Universidad de Chile Santiago, Chile iperez@dcc.uchile.cl

## ABSTRACT

Recent availability of data of writing processes at keystrokegranularity has enabled research on the evolution of document writing. A natural step is to develop systems that can actually show this data and make it understandable. Here we propose a data structure that captures a document's fine-grained history and an organic visualization that serves as an interface to it. We evaluate a proof-of-concept implementation of the system through a pilot study with documents written by students at a public university. Our results are promising and reveal facets such as general strategies adopted, local edition density and hierarchical structure of the final text.

## ACM Classification Keywords

H.5.m. Information Interfaces and Presentation (e.g. HCI): Miscellaneous

## Author Keywords

Text Production; Writing Process; Information Visualization.

## INTRODUCTION

Writing is an old and relevant human skill whose standard product is text. Due to the widespread use of information technologies, most text available today is stored in digital platforms, such as the Web. Although static in their final form, documents -collaborative ones in particular- are worksin-progress, meaning they are still subject to their writing process. Currently, we do not fully understand this everyday phenomenon, even though the way we write is tied to how we learn and structure our knowledge [2]. This may be in part because, as stated by Gr´esillon and Perrin in the Handbook of Writing and Text Production, "The written (the product) aims at overcoming the writing (the process)" [6], which means that the better the quality of a text, the more work was spent obscuring and deleting the traces of its own development.

This lack of understanding, and of research on this topic, can be explained by the fact that data was not easily available until recently. But today, Web services such as Google Drive keep records of document changes at keystroke-level, so as data has become widely available, new avenues of research open.

This is a pre-print version. The final version will be available in the Proceedings of the 23rd ACM Conference on Intelligent User Interfaces.

Claudio Gutierrez Computer Science Dept. Universidad de Chile Santiago, Chile cgutierr@dcc.uchile.cl Eduardo Graells-Garrido

Data Science Institute Universidad del Desarrollo Santiago, Chile egraells@udd.cl

However, to the extent of our knowledge, this data has not yet been used to better understand the process of writing, in order, for example, to make writing easier and more effective, to help teaching, etc. In this paper we show that visualizing this data could be an important step towards understanding it.

There is a vast work on text visualization available [10]. There are two main research directions: on the one hand, visualizations to analyze text are available, but they focus on the finished product; on the other hand, the systems that aim at the evolution of documents do so at coarse versioned text. These latter works focus on collaboration (e.g., Wikipedia content) and are not suited for research on individual writing.

In this paper we propose an interactive visualization method in the largely unexplored field of fine-grained text production data. Built upon organic information design guidelines, the proposed visualization shows the whole fine-grained history of a document in one image and displays its development in time with animation. It also can provide access to its textual content interactively, through which a naturally occurring segmentation of the text can be produced. By allowing complex behavior of the production of the text to visually emerge, it fosters exploration of its structure and evolution through time.

We evaluated our interactive visualization through a pilot study, where we visualized and analyzed documents written by engineering students. The results show different characteristics of the writing process that emerged from the visualization: general strategies adopted, local edition density, and in some cases, hierarchical structure of the final text. These results evoke interesting applications for our proposed system in fields including reviewing, writing teaching, assessing the depth of knowledge, among other areas. We conclude that the study and visualization of fine-grained text data enables a deep understanding of text, as it permits to augment the final product with the trace of the decisions performed during its production.

## BACKGROUND

Currently most user interfaces for text visualization focus on finished text, i.e., the final product of the writing process of an agent, or a corpus of such products (visual text summarization [7], topic modeling [14], mapping content structure [17], recommender systems [5], among others (see a survey [15]).

There is little work on visualization of the process itself that generates a document, particularly in the case of the human writing process [6]. The challenge here is to understand the structure and evolution of text according to several updates, each of which may add new content and/or delete prior content. Currently, there are two prominent sources for this kind of visual interaction: collaborative user-generated content and individual research-generated.

Regarding collaborative content, the most common data source is Wikipedia, with tools like History Flow [18], that visualizes the revision history of Wikipedia articles, and the Notabilia project, which visualizes collective deliberation [16]. DocuViz [19] applied the History Flow approach to collaborative documents in Google Docs and Kim et al. [8] proposed using only document deltas in this same line of visualization.

There are studies that focus on individual writing process [11]. Perrin and Wildi developed a statistical method to infer writing phases using cursor movement data [13]. Caporossi and Leblay [1] showed a graph-based visualization of the writing of a paragraph with data from ScriptLog (a keystroke logging program), where nodes represent operations; and edges their topological and temporal relations.

Evolution of single documents has thus been researched either from a collaborative, large scale perspective using coarse data, or from an individual, fine-grained one but only at very small scale. To the best of our knowledge, there is no visualization in between that encompasses these dimensions as a whole, therefore uniting writing process research. The system we describe next aims at filling this gap.

## SYSTEM DESIGN

We follow the ecological [20] and organic information design [4] approaches to create a natural-looking structure of interdependent units. We implement our prototype using the Processing language [3], as it's commonly used for organic visualization systems, and using data from Google Docs. Our approach is a departure from the linear, bar chart-style schema found on most of current work and aims at a similar change in the understanding of a document: not as something linear, static, but rather emergent and dynamic, but also irreversible, meaning that nothing is really deleted but submerged.

Here we describe the different stages of the pipeline needed to arrive to such depiction: the definition of text operations; the data structure holding those operations; and then the visual design that depicts the data structure.

## Representation of Document Dynamics

We define a document as a chain of atomic (distinguishable in time) operations (insertions and deletions). As in Perrin's S -notation [12], we group adjacent operations in such a way that no voluntary change in cursor position takes place between any two of them. This results in condensed operations we call (linear keystroke) bursts, which are more coherent and significant than single keystrokes because insertions that were immediately deleted are lost, such as correction of typographical errors (which correspond to low-level information in the writing process [6]). Finally, we reorder bursts spatially rather than temporally, as pieces of a puzzle that join one to another by the structural points we call Places of Insertion (POIs), which are the points between characters and elements in a document where the blinking cursor can be at.

Figure 1. Progression of a document's data structure. Elements: Deletion nodes (black circles), insertion nodes (white circles), edges pointing to a "null" node are free POIs. Edge direction is "upward." (1) Empty document. (2) Insertion of "A." (3) Insertion of "BC" at position 2, resulting in string "ABC." (4) Simultaneous deletion of "AB." (5) Insertion of "D" before "C," resulting in string "DC." (6) Deletion of "C." Final document contains only string "D."

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/PerezMessina2018_artifacts/image_000000_a439334d64d709f3cb36552b6aac8ebe231bac0298e6a72725910a96d8806019.png)

[Figure Type]: System Architecture Diagram (Recursive Tree Structure)

This figure illustrates a hierarchical, recursive tree-like structure composed of six sequential stages (labeled 1 through 6), each representing an incremental expansion of a branching system. The diagram uses standardized graphical elements: solid black circles denote terminal nodes or roots; open white circles represent junctions or branching points; and labeled segments (A, B, C, D) indicate distinct branches or substructures within the hierarchy.

Stage-by-stage breakdown:

- Stage 1: A single vertical line terminating in a solid black circle — represents the base unit or root node with no branching.
- Stage 2: The root splits into two upward branches labeled “A”, converging at an open circle before rejoining into a single upward path — indicates a symmetric bifurcation followed by recombination.
- Stage 3: Adds two new branches labeled “B” and “C” emerging from the upper junction of Stage 2, while retaining the original “A” branch below. This introduces asymmetry and additional complexity.
- Stage 4: Introduces a loop or feedback structure where one of the “A” branches loops back to connect with the upper junction, forming a hexagonal shape. Branches “B” and “C” remain, and a new unlabelled vertical line extends upward from the top junction.
- Stage 5: Adds a new branch labeled “D” emerging from the upper junction, alongside existing “B” and “C”. The looping structure from Stage 4 is preserved, and the overall height increases.
- Stage 6: Further expands the structure by adding another loop on the right side involving branch “C”, creating a more complex interwoven pattern. Branch “D” remains at the top, and the entire structure now includes multiple nested loops and junctions.

Key structural features:
- All stages maintain a single downward-extending root (solid black circle).
- Open circles consistently mark points where branches diverge or converge.
- Labels A–D denote specific sub-branches that persist or evolve across stages.
- Loops and feedback paths appear starting in Stage 4, suggesting iterative or recursive processes.
- The progression from Stage 1 to 6 demonstrates increasing topological complexity, likely modeling growth, evolution, or computation steps in a system.

Technical relevance:
This diagram may represent:
- A computational tree with recursive function calls or state transitions.
- A biological phylogenetic or developmental model showing morphological or genetic branching.
- A network topology evolving over time or under different conditions.
- A symbolic representation of algorithmic recursion or fractal-like expansion.

No numerical values, axes, legends, or quantitative data are present — the figure is purely qualitative and structural.

Takeaway: The figure depicts a stepwise evolution of a branching system with increasing complexity, incorporating loops and new branches, potentially modeling recursive, iterative, or hierarchical processes in science, engineering, or computer science.

## Data Structure for Text Evolution

We store the operations and their spatial relations as a Directed Acyclic Graph, where nodes represent operations, edges are topological relations between operations and their direction follow the arrow of time (see Fig. 1). Each edge points initially to a "null" node, meaning a free POI. An empty document in its original state maps to a root node which contains the time of the file's creation and a single edge which stands for its only POI. At this point, only an insertion can take place (as a deletion needs more than one POI), so the next step is the addition of a new operation node containing the inserted string at the end of the root edge, from which n + 1 edges emerge, where n is the number of characters inserted, creating new POIs from the original one. This process goes on recursively, always maintaining a tree structure, but this changes when we start considering the critical aspect of deletion in the document. A deletion is a node that bundles together m+1 adjacent edges, where m is the number of characters deleted, back into a single place of operation. Note that this radically changes the original insertions-only tree structure, since a deletion may encompass many levels of the hierarchy.

## Visual Representation

We used a glyph-based approach to visualize the aforementioned data structure, where glyphs act as interdependent units and build upon each other. Intuitively, an insertion "opens up" space in the document, by splitting one POI into many, while deletions "close" it, by joining many POIs back into one. The glyph designed to represent insertion nodes is, therefore, a stylized multiplexer. Deletion nodes, on the other hand, do not have their own glyph but retroactively affect insertion glyphs. Figure 2 illustrates this.

Seeing the visualization as a mapping from the data structure to the visual space, the rules that define this mapping are:

1. For each insertion node, there is one glyph that represents it and its first-level out-edges.
2. An edge leading from an insertion node to another, means that the correspondent glyphs are related, precisely the latter is placed on top of the former, at the position corresponding to its relative POI within its parent.
3. And edge leading to a deletion node changes the glyph as shown in Figure 2.

Figure 2. Glyph scheme of two related nodes (left) and cyclic color palette (right). A glyph is composed by an arc (b, f), which is composed by the node's out-edges (making its length proportional to the characters inserted), and a support line (a, e). When a string is deleted, the correspondent part of the arc loses opacity and falls toward the center (c). Children nodes are placed as coming out from the POI they originated from (d). In this example, an insertion of size 15 was followed by a deletion of size 3 at position 10, and then writing was resumed at the end of the document.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/PerezMessina2018_artifacts/image_000001_af73b2de94f5b13bd32ea683438e2673b5e556f054c66a69356a3f7efed12e0f.png)

[Figure Type]: Illustration of a linear sequence with labeled segments and a circular color-coded ring diagram.

The figure consists of two distinct visual components:

1. **Left Component – Linear Sequence Diagram:**
   - A horizontal arrangement of labeled segments (a through f) representing a linear structure, possibly a nucleic acid or protein sequence.
   - Segment 'a' is a black diagonal line on the far left.
   - Segment 'b' is a magenta-colored arc with vertical pink hatching, indicating a region of interest or functional domain.
   - Segment 'c' is a gray rectangular block with vertical gray hatching, likely representing a different type of element (e.g., a spacer, non-coding region, or structural motif).
   - Segment 'd' is a magenta-colored arc with vertical pink hatching, similar to segment 'b', suggesting a homologous or functionally related region.
   - Segment 'e' is a black diagonal line extending upward to the right, continuing the linear path.
   - Segment 'f' is a teal-colored arc with vertical teal hatching, distinct in color from 'b' and 'd', possibly indicating a third functional class or terminal region.
   - The labels (a–f) are positioned adjacent to their respective segments for identification.

2. **Right Component – Circular Color-Coded Ring Diagram:**
   - A circular ring divided into eight colored segments, arranged clockwise.
   - Colors (clockwise from top): light teal, purple, pink, dark blue, medium blue, orange-red, yellow-orange, teal-blue.
   - No numerical values, axis labels, legends, or directional indicators are present.
   - The ring may represent a cyclic structure (e.g., chromosomal map, metabolic pathway, or periodic signal), but without additional context, its specific meaning cannot be determined.

Key Takeaways:
- The left diagram illustrates a linear sequence with heterogeneous regions marked by color and pattern, suggesting functional or structural differentiation.
- The right diagram presents a cyclic partitioning using eight distinct colors, potentially mapping categories, phases, or domains onto a circle.
- No explicit relationship between the linear and circular diagrams is indicated; they may represent complementary views (linear vs. circular) of the same system or separate entities.
- All elements are schematic and lack quantitative data, units, or textual annotations beyond the letter labels and color coding.

This illustration appears to be part of a technical document describing molecular, genetic, or systems-level architecture where both linear and cyclic representations are used to convey structural or functional organization.

Table 1. Description of document case studies.

| Doc   | Description               |   Words |   Operations |
|-------|---------------------------|---------|--------------|
| A     | Two-item summary          |     312 |         1307 |
| B     | Three-question assignment |    1567 |         7136 |
| C     | One-question assignment   |     657 |         3015 |
| D     | Unstructured essay        |    5242 |        15411 |
| E     | Structured assignment     |    1135 |         4350 |

Cosmetics. To avoid spiraling branches, a "phototropism factor" is applied to the growth of the tree, mimicking the plant behavior of growing upwards. Time is represented using a cyclical eight-color categorical palette (see Figure 2, right): nodes are colored according to the session (considered here as a day of writing) in which they were added. The radius of the arc doubles in case its center angle were to surpass π.

Interaction. "Phototropism" as well as arc length-node size ratio can be dynamically manipulated to globally change the shape of the tree and improve visibility. When a glyph is selected, the textual contents of its branch (deleted and active children) are displayed on screen in a notation similar to S-notation [12]. Parts of the tree may also be hidden at will.

## PILOT STUDY

We performed a pilot study, where computer science students from a public university were asked to share their documents written in Google Drive. In total, we obtained 60 documents, of different lengths (from a few paragraphs to full-length articles), and purposes (though they were all course assignments). Most of them were ruled out before visual analysis due to incompletion or not showing enough complexity. We selected five documents to show here due to their complementariness (see Table 1). For each one, we identified the visualization's branching structure, which leads to a hierarchic segmentation of the tree. Then, we inspected each branch's content, and identified which part of the document corresponded to the branch. We also took note of branch length and breadth, and important deletions, which we interpreted in the context of each document.

Figure 3. Analysis of document B. From the raw visualization (a), we identified its branching structure (b; colors were manually added). Inspecting each branch's content produces a correspondent segmentation of the text (c; highlights were manually added to match correspondent colors in b). This shows that the branching structure of the tree is the same as the hierarchic structure of the document: the cover title splits into two, the bibliography and the body, which splits also in three sections. This in turn means that the writing process of this document followed its prescribed structure.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/PerezMessina2018_artifacts/image_000002_e36f94399fce83c727b4a31d1350ae3ff7e4623885858893ee8b93e0a51ba337.png)

[Figure Type]: Illustration with embedded text blocks and symbolic representations.

This figure is not a chart, plot, data visualization, system architecture, diagram, flowchart, photograph, microscopy image, or standard scientific illustration in the conventional sense. Instead, it is a composite visual that combines stylized, abstract biological or morphological forms (labeled a, b, c) with blocks of dense textual content on the right side. The left portion features three distinct, branching, tree-like or coral-like structures rendered in pastel colors (light green, peach, lavender), each marked with small dark dots along their branches. These may represent phylogenetic trees, developmental pathways, neural networks, or conceptual frameworks — but no explicit labels, axes, legends, or quantitative scales are provided to confirm their meaning.

The right side contains multiple columns of tightly packed text in Spanish, including headings such as “Caso de la Pesa Sotelo: Análisis Antropológico y Reflexión Personal” and references to “Hombres,” “Mujeres,” and “Fecha de entrega: 2018.” There are also horizontal bars (yellow and black) that may indicate timelines, gender distributions, or other categorical data, though no units or legends are given. A logo for “ikfm” appears at the top right, suggesting institutional affiliation.

Key takeaways:
- The figure lacks explicit quantitative data, axis labels, or legend categories required for rigorous chart/plot analysis.
- The symbolic structures (a, b, c) are visually suggestive but semantically undefined without accompanying explanatory text.
- The textual component appears to be an excerpt from a personal anthropological reflection or case study, possibly related to gender, time, and identity, but its connection to the graphical elements is not clarified.
- No mathematical operations, directional flows, or module interactions can be enumerated due to absence of structural annotations.
- The overall composition suggests a conceptual or metaphorical representation rather than a technical diagram or empirical data display.

Therefore, this figure cannot be analyzed under the strict criteria for charts, plots, diagrams, or photographs as defined in the output rules. It is best described as a hybrid illustrative-textual artifact whose full meaning depends on external context not present in the image.

Figure 4. Visualization of documents A, C and E. Note that the branching structure of each tree was manually highlighted to account for its corresponding parts on each document. A shows two branches, corresponding to its two paragraphs. C has a richer structure, featuring four main branches, one of which (the faint-looking one) was completely deleted (we say it's "dead") and from which the other branches arise. E is more complex, each color mapping to a section of the text, same as case B. These cases show different writing strategies: almost linear (A), draft and rewrite (C), and hierarchically structured (E).

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/PerezMessina2018_artifacts/image_000003_faabae98f78216e302da7a0cb1a06484b6bf9b61233ba005c13c826f82623978.png)

[Figure Type]: Scientific Illustration of Neuronal Morphology and Connectivity

This figure is a stylized, color-coded illustration depicting multiple neurons with distinct morphological features, likely representing different neuronal subtypes or functional classes. The diagram emphasizes structural diversity in dendritic arborization, axonal projection patterns, and cell body (soma) positioning.

Key visual elements:

- Three labeled neuronal structures are marked with letters: A, C, and E — suggesting these are representative examples from a larger set or experimental condition.
- Each neuron is rendered with semi-transparent overlays of multiple colors (e.g., green, pink, orange, blue, purple, teal), indicating either:
  - Superimposed views of the same neuron under different staining conditions,
  - Multiple neurons of the same type shown for comparison,
  - Or probabilistic/ensemble representations of neuronal morphology (common in connectomics or morphological atlases).
- Dendrites are depicted as branching, tree-like structures with varying degrees of complexity and spatial extent.
- Axons are shown as long, tapering projections extending outward, some terminating in terminal boutons (small swellings at ends).
- Cell bodies (somata) are represented as rounded or ovoid shapes at the base of each neuron, often connected to dendritic trees via short stalks.
- Color coding appears consistent across overlapping layers, implying that each hue corresponds to a specific anatomical feature, subtype, or measurement parameter (e.g., gene expression, synaptic density, projection target).

Technical relevance:

This type of illustration is commonly used in neuroscience to visualize:
- Cellular diversity within a brain region,
- Structural correlates of functional specialization,
- Results from high-throughput morphological profiling (e.g., using automated reconstruction software like Neurolucida or TRENG),
- Or comparative anatomy across species or developmental stages.

The use of transparency and layering suggests an emphasis on superposition — possibly to show variability within a population or to highlight conserved vs. divergent features.

No axis labels, legends, or quantitative scales are present; thus, this is not a data plot but a qualitative schematic intended to convey morphological relationships rather than numerical data.

Takeaway: This figure serves as a visual summary of neuronal architecture, emphasizing heterogeneity in shape, size, and connectivity patterns among neuronal populations, potentially for educational, comparative, or atlas-building purposes in systems neuroscience.

There are three dimensions of document evolution that, according to the analysis, are well captured by our system:

1. The internal organization of the text and its hierarchic structure (Fig. 3). We observed that branches of a tree mostly correspond to hierarchical structure of the text. In Cases A and C, branches match paragraph divisions, as they have no other hierarchical level. Cases B and E have a typical hierarchical organization (cover information, sections, and bibliography) which is perfectly matched by the relations of the correspondent branches. Case D has also no more structure than paragraph-level as can be intuited by its "one big branch" appearance.
2. Some patterns and strategies adopted by users (Fig. 4). The structure of the tree reveals also the strategies used to write the document. Cases B and E, for example, show a well-defined hierarchical structure, meaning its writing bore the final structure in mind from the beginning, something that can be expected in a course assignment. Case B shows a draft that was rewritten and erased, while A was written almost linearly, without important deletions.
3. The amount of work put into the document and its different parts . This dimension emerges from color heterogeneity and glyph density of a branch. Case studies A, B, C and E have branches of only one color, meaning they were introduced during one session with no later rewriting, whereas D (Fig. 5) has branches showing many appendices of different colors, meaning they were reread and edited in posterior sessions. Moreover, the highest edition density is concentrated around the deletion of a large piece of text that was pasted from another document.

Figure 5. Analysis of D. Very long arcs (a) denote copy/pastes. Branches extending from these arcs (b; note that the largest one was almost completely deleted) are their rewriting and have the highest density of changes. Little branches of different colors (c) are later additions.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/PerezMessina2018_artifacts/image_000004_9786b9aabd5d1f8f22d4694e25a56cd7bfc36e6a387ba06f86edfbc25f0a747f.png)

[Figure Type]: Scientific illustration of a molecular or structural assembly process, likely depicting conformational changes or dynamic rearrangements in a biomolecular system (e.g., protein folding, nucleic acid hybridization, or supramolecular assembly).

Detailed explanation:
The image displays a complex, multi-stage structural transformation involving elongated, chain-like molecular assemblies. The structures are rendered as schematic representations with colored segments (pink, blue, orange, gray) indicating different components, domains, or states within the assembly. Arrows labeled ‘a’, ‘b’, and ‘c’ denote directional transitions or mechanistic steps in the process.

- Arrow ‘a’ points from a curved, partially assembled structure at the bottom right toward a more extended, branched configuration in the center-left region. This suggests an initial unfolding, extension, or initiation phase where a compact form transitions into a more open or intermediate state.
  
- Arrow ‘b’ indicates a transition from a densely packed, globular cluster on the right side to a more linear, elongated conformation extending upward and leftward. This may represent disassembly, depolymerization, or conformational relaxation of a compact aggregate into a linear filament.

- Arrow ‘c’ shows a feedback or recycling loop: from the elongated structure back to a smaller, localized cluster near the top-left, possibly indicating fragmentation, recycling of subunits, or formation of a new nucleation site.

The pink arc tracing part of the lower structure may highlight a specific domain undergoing conformational change or serving as a scaffold for assembly. The gray vertical line adjacent to it could represent a reference axis, measurement scale, or a fixed structural element.

Technical relevance:
This figure likely illustrates a dynamic equilibrium or kinetic pathway in a self-assembling system — such as cytoskeletal filaments (actin, microtubules), amyloid fibrils, viral capsid assembly, or synthetic polymer networks. The color-coded segments may represent distinct monomer types, post-translational modifications, or conformational states. The arrows suggest reversible or sequential steps in a non-equilibrium process, potentially driven by energy input (e.g., ATP hydrolysis) or environmental cues (pH, ionic strength).

Key takeaways:
- The system exhibits multiple conformational states connected by defined transition pathways (a, b, c).
- Structural complexity increases along the main axis (from bottom-right to top-left), suggesting progressive assembly or elongation.
- Feedback loops (arrow c) imply regulatory mechanisms or recycling of components.
- The use of color coding and directional arrows emphasizes modularity and dynamics rather than static structure.

No numerical data, axes, legends, or quantitative metrics are present — this is purely a qualitative mechanistic diagram.

In summary, we observed that the system captures important components of the writing process. Next we discuss the implications and future work due to these findings.

## DISCUSSION AND CONCLUSIONS

Our results shed light on the dynamic origins of text and the structures underlying the process of writing. These findings could be useful in education (e.g., evaluation and assessment of learning), work (e.g., matching thinking structure to teams, which could be used in hiring processes), and natural language processing (e.g., by including human-writing processes into automated document generation, or document summarization). A direct application of our system is a real-time writing-aid in document writing tools, which returned to the document its heterogeneity, for example, showing the relative age of parts of text, their need for update and the thread they belong to.

Scope and Future Work. A rightful critique is that, owing to its lack of a different glyph for deletion nodes, the visualization captures only a subset of the data structure, i.e., it is only a spanning tree of the whole graph, which leads to the non-uniqueness of a document's representation: a design fault because it forces a degree of freedom not present in the data [9]. Future work, then, should include the design of deletion nodes so that they play a structural role. Also, branch overlapping is a major problem, which currently makes it impossible to analyze larger documents. A solution for this would be the implementation of glyph space-awareness, and interactive expansion. Finally, the pilot study showed that coloring a tree by its branching structure is a necessary step for analysis, so an interesting intelligent feature would be the automation of this segmentation and highlighting, linking it to the final document.

Conclusions. We have presented a novel visualization design for document evolution which combines an operational view of the document with an organic visual scheme, and have shown that it renders visible some complex behavior in writing. It can be used, for example, to get an overview of the whole of a document's history in a single image, which is enough to give an idea of the amount of work put into it and the general strategy adopted. Examples of such strategies are rewriting from a draft, writing with a structure in mind, one- vs. many-session writing, etc. These features are something that, for a single session or single user document and at this level of granularity, to the best of our knowledge, available systems cannot provide. Also, with its interactive functions, the system can be used to produce a segmentation of a document, which in some cases coincides with its hierarchical structure, but in any case is a naturally occurring segmentation which follows the thread of thought of the user. We present this approach and system to provide an integration of computer-aided writing research by proposing a clear focus on the document as a well-defined temporal object.approach and system Topic segmentation should not be abstracted from a document's history when possible, and this approach proves a fair candidate for segmenting a document through its own writing history.

## REFERENCES

1. Gilles Caporossi and Christophe Leblay. 2011. Online writing data representation: a graph theory approach. In International Symposium on Intelligent Data Analysis. Springer, 80-89.
2. Janet Emig. 1977. Writing as a mode of learning. College composition and communication 28, 2 (1977), 122-128.
3. Ben Fry. 2007. A Processing: Programming Handbook for Visual Designers and Artists. MIT Press.
4. Benjamin Jotham Fry. 2000. Organic information design. Ph.D. Dissertation. Massachusetts Institute of Technology.
5. Eduardo Graells-Garrido, Mounia Lalmas, and Ricardo Baeza-Yates. 2016. Data portraits and intermediary topics: Encouraging exploration of politically diverse profiles. In Proceedings of the 21st International Conference on Intelligent User Interfaces. ACM, 228-240.
6. Almuth Gr´esillon and Daniel Perrin. 2014. Methodology: From speaking about writing to tracking text production.
7. Handbook of writing and text production 10 (2014), 79-111.
7. Enamul Hoque and Giuseppe Carenini. 2015. Convisit: Interactive topic modeling for exploring asynchronous online conversations. In Proceedings of the 20th International Conference on Intelligent User Interfaces. ACM, 169-180.
8. Seungyeon Kim, Joshua V Dillon, and Guy Lebanon. 2012. Cumulative Revision Map. arXiv preprint arXiv:1205.3205 (2012).
9. Gordon Kindlmann and Carlos Scheidegger. 2014. An algebraic process for visualization design. IEEE transactions on visualization and computer graphics 20, 12 (2014), 2181-2190.
10. Kostiantyn Kucher and Andreas Kerren. 2015. Text visualization techniques: Taxonomy, visual survey, and community insights. In Visualization Symposium (PacificVis), 2015 IEEE Pacific. IEEE, 117-121.
11. Muhammad M Abdel Latif. 2008. A state-of-the-art review of the real-time computer-aided study of the writing process. International Journal of English Studies 8, 1 (2008), 29-50.
12. Daniel Perrin. 2003. Progression analysis (PA): Investigating writing strategies at the workplace. Journal of Pragmatics 35, 6 (2003), 907-921.
13. Daniel Perrin and Marc Wildi. 2009. 28 Statistical modeling of writing processes. Traditions of writing research (2009), 378.
14. Carson Sievert and Kenneth E Shirley. 2014. LDAvis: A method for visualizing and interpreting topics. In
16. Proceedings of the workshop on interactive language learning, visualization, and interfaces. 63-70.
15. Artur ˇSili´c and Bojana Dalbelo Baˇsi´c. 2010. Visualization of text streams: A survey. In International Conference on Knowledge-Based and Intelligent Information and Engineering Systems. Springer, 31-43.
16. Dario Taraborelli and Giovanni Luca Ciampaglia. 2010. Beyond notability. Collective deliberation on content inclusion in Wikipedia. In Self-Adaptive and Self-Organizing Systems Workshop (SASOW), 2010 Fourth IEEE International Conference on. IEEE, 122-125.
17. Frank Van Ham, Martin Wattenberg, and Fernanda B Vi´egas. 2009. Mapping text with phrase nets. IEEE transactions on visualization and computer graphics 15, 6 (2009).
18. Fernanda B Vi´egas, Martin Wattenberg, and Kushal Dave. 2004. Studying cooperation and conflict between authors with history flow visualizations. In Proceedings of the SIGCHI conference on Human factors in computing systems. ACM, 575-582.
19. Dakuo Wang, Judith S Olson, Jingwen Zhang, Trung Nguyen, and Gary M Olson. 2015. DocuViz: visualizing collaborative writing. In Proceedings of the 33rd Annual ACM Conference on Human Factors in Computing Systems. ACM, 1865-1874.
20. James A Wise. 1999. The ecological approach to text visualization. Journal of the Association for Information Science and Technology 50, 13 (1999), 1224.