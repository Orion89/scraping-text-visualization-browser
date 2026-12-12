## Visualizing Variation in Classical Text with Force Directed Storylines

Shejuti Silvia, Ronak Etemadpour, June Abbas, Sam Huskey and Chris Weaver

Abstract-The study of literature is changing dramatically by incorporating new opportunities that digital technology presents. Data visualization overturns the dynamic for literary analysis by revealing and displaying connections and patterns between elements in text. Literary scholars compare and analyze textual variations in different versions of a lost original text and work to reconstruct the original text in the form of a critical edition. A critical edition notes textual variations in extensive footnotes, collectively called a critical apparatus. Information in the apparatus is of great interest to scholars who seek to explore complex relationships between text versions. Motivated by application to classical Latin texts, we adapted the storyline technique to visualize a critical apparatus. The visualization facilitates guided discovery of similarities and dissimilarities between prior text versions, which are difficult to detect and reason about with traditional deep reading and spreadsheet-based methods. Storyline visualizations help users understand and analyze the interactions between entities in a story and explore how entity relationships evolve over time. Typical design considerations in existing storyline techniques include minimizing line crossing and line wiggling, which are computationally intense problems. Generating storyline layouts in real time is a substantial challenge to interactive visualization. Existing storyline techniques support limited user interaction due to the high cost of layout. We contribute an initial force directed layout algorithm that dynamically reflows storyline layouts with best effort response to internal and coordinated interactions. We anticipate that the characteristics of our layout algorithm will allow for graceful response to a wide variety of interaction types, speeds, and patterns. We conducted a user study to evaluate the legibility of our storyline layout after convergence. The evaluation results demonstrate that most users can accurately complete a wide variety of visual metaphor interpretation, reading, and pattern recognition tasks within 20 seconds.

Index Terms-Storyline visualization, force directed layout, dynamic queries, textual criticism, collation, critical edition, Latin texts

## 1 INTRODUCTION

Original Latin texts from the classical (Roman) era are mostly lost. Only replications of the original texts survive, in the form of manuscripts, early printed editions, and modern editions. Existing manuscripts and the printed editions of a text usually vary significantly due to alterations and errors introduced by scribal and printing processes. Classics scholars refer to manuscripts and early printed editions as witnesses. Textual differences between witnesses are called variants. Editors collate text for a critical edition by carefully choosing variants from the existing witnesses. The critical apparatus consists of a collection of entries for each lemma: a word or phrase in the critical edition for which the editor chooses to cite variants from witnesses. The apparatus appears as highly abbreviated footnotes on each page, and requires substantial training to read.

This paper describes application of a highly interactive storyline technique to visualize a single critical edition's apparatus. Students, teachers, and novice readers of Latin texts are able to read and comprehend the visualization even without sufficient training to read the apparatus in its canonical form. For scholars, storyline provides an overview of the entire apparatus to help them detect anomalies and observe patterns above the level of individual lemmas. They can use the visualization to view and analyze the apparatus of an entire critical edition at once, as well as examine individual entries like with a printed edition. The storyline layout works especially well for tracing witnesses of the same lineage (their stemma) that have many variants in common throughout the text. The structure of storyline convergence and divergence reveals similarities and dissimilarities between the witnesses. Analyzing the apparatus with storyline might also help

- Shejuti Silvia is with University of Oklahoma. E-mail: shejuti@ou.edu.
- Ronak Etemadpour is with Oklahoma State University. E-mail: etemadp@cs.okstate.edu.
- June Abbas is with University of Oklahoma. E-mail: jmabbas@ou.edu.
- Sam Huskey is with University of Oklahoma. E-mail: huskey@ou.edu.
- Chris Weaver is with University of Oklahoma. E-mail: weaver@cs.ou.edu.

Manuscript received xx xxx. 201x; accepted xx xxx. 201x. Date of Publication xx xxx. 201x; date of current version xx xxx. 201x. For information on obtaining reprints of this article, please send e-mail to: reprints@ieee.org. Digital Object Identifier: xx.xxxx/TVCG.201x.xxxxxxx/

scholars understand the editor's conjectures in the collation behind an existing edition, which plays an essential role in creating new and improved editions.

State-of-the-art storyline techniques compute optimal layout with minimum line crossing and line wiggling. These techniques support limited user interaction due to high computational cost of layout. Instead of generating an optimal layout, we focus on generating a layout that is highly interactively responsive yet also topologically good enough for users to perform key reading and pattern recognition tasks with reasonable speed and accuracy. We use a customized forcedirected layout algorithm to achieve fast convergence to reasonable layouts regardless of earlier layout states or interaction dynamics. We are developing the new storyline technique to be a component in an upcoming desktop app for visualizing critical editions in the Digital Latin Library. One mode of the app will include brushed highlighting and filtering between storyline elements and the elements in a central view of the main text.

Existing storyline techniques employ combinatory optimization methods that are difficult to apply incrementally and hence do not accommodate interaction well. In contrast, our layout algorithm runs smoothly and continuously in response to interaction, and hence also seems faster (while actually being slower) than existing techniques. We argue that these characteristics allow for graceful response to diverse forms of coordinated interaction, such as dynamic filtering. A user evaluation confirmed that our storyline layout is aesthetically pleasing and easy to read for novice readers, who performed several reading and pattern recognition tasks with accuracy and efficiency not significantly affected by layout complexity.

## 2 RELATED WORK AND BACKGROUND

For centuries, textual critics and editors have been comparing texts and their provenance of copying to reconstruct original, lost texts. Many digital humanities projects are currently invested in developing tools to facilitate this process. Juxta (http://www.juxtasoftware. org/) is an online open-source tool widely used by scholars to visualize textual differences in multiple witnesses and collate them to create new critical editions. Variant Graph [14] represents textual variations as separate paths through a directed acyclic graph, with witness labels and variants positioned on the edges. Due to convoluted layout and the difficulty of effective text positioning, variant graphs have generally poor readability and scalability. Dekker [4] proposed CollateX, a modified version of Variant Graph, most commonly used by the scholars for analyzing variants. StemmaWeb [1] is another online application that extends CollateX and provides various methods of analyzing and interpreting textual variants. TRAViz, an interactive implementation of variant graph, aligns sentences from witnesses, based on their similarity in tokens (words or phrases) [8]. TRAViz has proven effective for important application cases like verse-by-verse comparison between Bible editions.

Fig. 1. Storyline visualization of Giarratano's critical edition of the classical Latin poem Calpurnius Siculus [17].

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Silvia2016_artifacts/image_000000_c3e6b6c404fa827d8d51b18da9c78a650763561b42498739e7a8218004d9a188.png)

[Figure Type]: This is a complex, multi-layered network diagram or flowchart representing the interconnections and transformations of textual elements (likely Latin phrases) across multiple stages or nodes. It appears to be a visualization of a linguistic, logical, or computational process involving branching paths, merging points, and labeled nodes.

**Detailed Explanation:**

1.  **Structure and Layout:**
    *   The diagram is organized horizontally from left to right, suggesting a progression or sequence of operations.
    *   It features multiple parallel "lanes" or tracks, each containing a series of small square nodes (some green, some grey). These likely represent individual data points, tokens, or states at each stage.
    *   Curved lines (edges) connect these nodes across different lanes, indicating relationships, transitions, or dependencies between elements. Some lines are straight, others curve significantly, implying different types of connections or weights.
    *   Several large, colored circular or oval regions (A, B, C, D, E, F, G, H) overlay specific sections of the diagram, highlighting clusters of nodes or significant transformation zones.

2.  **Labeled Nodes and Regions:**
    *   **A (Top Left):** Highlights an initial cluster of nodes in the first few columns. Contains labels like "O", "haec", "triviali", "nihil armentale", "resultat", "distinguunt", "lubilia".
    *   **B (Bottom Left):** Highlights a lower set of nodes, primarily connected by brown lines.
    *   **C (Center):** Highlights a central cluster where multiple colored lines converge and diverge. Contains labels like "trbi viti", "hoc".
    *   **D (Top Center):** Highlights another cluster near the top, containing repeated "haec" labels.
    *   **E (Upper Right):** Highlights a section with prominent orange and teal lines.
    *   **F (Right Center):** Highlights a pinkish-red circular node labeled "X", surrounded by converging lines.
    *   **G (Bottom Left):** Highlights a lower-left cluster, connected by brown lines.
    *   **H (Center Left):** Highlights a green circular node labeled "hoc".

3.  **Color-Coded Paths and Connections:**
    *   **Orange/Red Lines:** Represent major pathways, often connecting key nodes like A, C, E, F. They appear to carry significant weight or represent primary flows.
    *   **Teal/Cyan Lines:** Another major pathway, frequently intersecting with orange lines, particularly around nodes D, E, and F.
    *   **Brown Lines:** Connect lower-level nodes (B, G) and form distinct sub-networks.
    *   **Yellow Lines:** Form the densest network, connecting numerous nodes across all lanes, suggesting widespread or secondary interactions.
    *   **Green Nodes:** Appear frequently along the yellow paths, possibly indicating active states, successful transitions, or specific types of data.
    *   **Grey Nodes:** Also present along the paths, potentially representing inactive states, alternative routes, or different data types.

4.  **Textual Content:**
    *   The labels within the circles and near the nodes consist of Latin words or phrases: "haec", "triviali", "nihil armentale", "resultat", "distinguunt", "lubilia", "trbi viti", "hoc", "non", "X".
    *   These suggest the diagram models a process involving Latin text processing, translation, classification, or logical deduction based on these terms.

5.  **Key Takeaways:**
    *   The diagram illustrates a highly interconnected system where information (represented by nodes and paths) flows through various stages.
    *   There are clear distinctions between major pathways (orange, teal) and more distributed networks (yellow).
    *   Specific regions (A-H) highlight areas of interest, convergence, or transformation within the overall process.
    *   The presence of Latin text indicates the domain is likely related to classical studies, logic, or a specific application using Latin as input/output.
    *   The structure suggests a non-linear, possibly probabilistic or rule-based system, given the branching and merging paths.

Each line in a storyline represents an entity. Lines flow from left to right, converging or diverging from each other at various points in time, revealing entity relationships. For storyline to be effective, the groupings of lines need to be coherent over time. The ability to show groupings of lines, and how these groupings change over time depending on the evolution of entity relationships, makes storyline a good fit for our application case. Lines represent witnesses, progressing through text (lemmas) in a critical edition, from left to right in reading order. Lines are grouped together when they share the same variant for a lemma. We are particularly interested in tracing patterns of variations between witnesses and tracking how these patterns change throughout the entire text of a critical edition. For our application case, we hypothesize that there is generally enough consistency between groupings of witnesses throughout a text to produce coherent, traceable line grouping. A critical apparatus usually focuses on witnesses from a few reliable lineages, known as stemma. Witnesses from the same stemma tend to have many variants in common. A storyline of an apparatus shows patterns that can be used to analyze stemma. For instance, lines converged together into a few groups in a section of a critical edition indicates high quality provenance of the text in that section. Similarly, little coherent grouping with tangled lines between groups indicates substantial fragmentation between witnesses. Storyline can also effectively depict anomalies due to contamination, in which a line consistently grouped with one group of witnesses throughout the text suddenly diverges and joins another group, revealing its association with multiple lineages.

There is growing interest in automating the layout of storylines [16, 13]. The methods described by Tanahashi, et al. [16, 15] produce storylines for hundreds of entities and event times but take several minutes to lay out, making them too slow for many user interactions including dynamic queries. Storyflow [12] generates layouts faster, enabling it to support fine-tuned interactions such as manual bundling and straightening of lines. Similar time-oriented techniques-ThemeRiver, TextFlow, History flow, TimeNets, popular stack graphs, and layer graphs-effectively reveals different kinds of temporal structure and dynamics [7, 3, 18, 10, 2, 5, 11].

## 3 DESIGN

Our primary design goal was to provide a visualization of the interaction between witnesses throughout a text. With the storyline representation of the apparatus, we aim to detect certain patterns and anomalies between witnesses providing variants. Figure 1 shows a storyline visualization of the critical apparatus from a classical Latin poem Calpurnius Siculus [17]. We implemented our layout algorithm and visualization by adapting the existing general-purpose graph view in Improvise [19, 9]. The transparent line on top represents text in a critical edition (A). Lemmas are equally spaced on the top line, from left to right, in reading order. Each line (except the top line) represents a witness. Each variant of a lemma is vertically aligned with the lemma, and horizontally positioned on the contributing witness line. Multiple lines are grouped together in a "blob" or "pack" when they have a common variant (C). Green, blue, and red blobs represent three variant categories of same as lemma (D), variant (H), and omission (F), respectively. Lines of the same color represent witnesses from the same stemma. Each line is labeled with their witness name (B). Empty boxes indicate no textual variation (E).

The challenge to effective application of storyline in our case is that grouping of witnesses specifying common variants (C) does not tend to be coherent across consecutive vertical slots, i.e. lemmas in reading order. In contrast, entities in traditional storylines generally interact with each other over relatively long periods of time, causing the lines to remain together across multiple slots along a time line. The lines in our layout also remain throughout the entire text by design, unlike in many storyline applications, in which entities can appear and disappear over time, or even appear in discontinuous line segments. Overall we are mapping more complex data into a storyline layout than in existing narrative storyline tools.

## 4 LAYOUT ALGORITHM

We aim to develop a storyline layout algorithm that dynamically generates decent layouts at interactive speeds, and thereby support common interactions like dynamic filtering. This motivated us to develop a new storyline rendering pipeline built around a force directed layout (FDL) algorithm. We use a modified version of the Fruchterman-Reingold model [6] for our layout. In our force model, a node represents a variant of a lemma at a particular point in the text. Edges are connections between variants for a given witness. Hyperedge 'blobs' are sets of witnesses that have a common variant for a lemma. Application of storylines to critical editions is thus a special case of graph layout. All forces and node movements are vertical only. The variant nodes for each lemma are initially placed in a column, with columns laid out from left to right for each lemma, in text order.

The layout algorithm repeats two major steps: an organic step and a fixed step; see Figure 2. In the organic step, we apply Algorithm 1) for 30 iterations to converge to a minimum-crossing topological layout. The force model used in the organic step is as follows (see Figure 3): Node-node (n-n) forces: Nodes in a column attract and repulse each other using an inverse-squared force with equilibrium distance. This force groups and separates variants in each lemma's column.

Node-edge (n-e) forces: Nodes connected by an edge (along a storyline) attract each other vertically, thus pulling the nodes to align horizontally. This force reduces line crossing and line wiggling.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Silvia2016_artifacts/image_000001_6c993645f2ab6db37dd39699c1645f1c7375acb14683e9e0104987346de6cf95.png)

[Figure Type]: System Architecture Diagram

This diagram illustrates a multi-stage, iterative system architecture for processing and visualizing data through force-directed layout (FDL) algorithms, with user interaction loops and fixed-step refinement phases. The structure is organized into sequential stages and feedback cycles, with clear directional flows indicated by arrows.

**Modules and Layers:**
- **Input Stage:** 
  - XML Data → Relational Data (linear transformation)
- **Core Processing Loop:**
  - FDL organic step (top circular loop)
    - Internal sub-components: Force Model with labeled interaction types: n-n, p-p, n-e, n-p (likely representing node-node, particle-particle, node-edge, node-particle forces)
    - Iteration count: “30 Iterations” explicitly annotated on the loop
  - FDL fixed step (bottom circular loop)
    - Internal sub-components: Force Model with labeled constraints: Symmetry, Alignment
- **User Interaction Layer:**
  - Positioned between the two FDL loops, feeding into the organic step and receiving output from the fixed step
- **Display Outputs:**
  - Two distinct “Display” nodes: one after the organic step, one after the fixed step
  - Both feed back into User Interaction or terminate as final outputs

**Directional Data Flows:**
1. Linear progression: XML Data → Relational Data → FDL organic step
2. Organic loop: FDL organic step → 30 Iterations → Display → User Interaction → back to FDL organic step
3. Fixed loop: User Interaction → FDL fixed step → Display → back to User Interaction (or possibly to FDL organic step, though arrow direction suggests return to user interaction)
4. Cross-loop flow: From FDL fixed step’s Display node, an arrow points toward the FDL organic step’s Display node, suggesting possible reprocessing or comparison

**Key Takeaways:**
- The system supports both organic (iterative, user-guided) and fixed (constraint-based, automated) force-directed layouts.
- User interaction acts as a central hub, enabling dynamic adjustment between layout modes.
- The “30 Iterations” label indicates a predefined convergence limit for the organic phase.
- Force models are differentiated by interaction type (organic) and geometric constraint (fixed), implying distinct algorithmic behaviors.
- Dual display outputs suggest parallel or sequential visualization options for different stages of processing.

No numerical values, confidence intervals, or quantitative trends are present — this is purely a structural and logical flow diagram. All labels are in English.

Fig. 2. Data and interaction flow pipeline for our FDL storyline layout. Fig. 3. Force model used in the FDL organic step of our storyline layout

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Silvia2016_artifacts/image_000002_5a664adec394bd2790bc9bde0758a9e6e69b1db9df54bc9a57c50950a33409ba.png)

[Figure Type]: System Architecture Diagram illustrating four distinct inter-particle force models in a multi-agent system, likely for swarm robotics or particle-based simulation.

**Detailed Explanation:**

The figure presents four vertically aligned schematic diagrams, each representing a different type of interaction force between two agents (labeled 'u' and 'v') based on their relative positions and orientations. Each diagram includes visual representations of the agents (circles), directional arrows indicating velocity or force vectors, dashed reference lines (horizontal and vertical), and mathematical formulas defining the force function.

1.  **n-n repulsive force:**
    *   **Visuals:** Two blue circular agents ('u' above 'v') aligned vertically. Both have downward-pointing black arrows (velocity vectors). A horizontal dashed line separates them. The distance between them is labeled '< D', indicating they are within a repulsion threshold.
    *   **Formula:** `f(u,v)_repulsive ← C₁ + (d_uv² / K²) * u⃗`
    *   **Interpretation:** This model describes a repulsive force when two agents of the same type ('n') are close together (distance < D). The force has a constant component (C₁) and a distance-dependent component inversely proportional to the square of the distance (d_uv²/K²), scaled by the velocity vector of agent 'u'. The green background box suggests this is one of several force components.

2.  **n-p attractive force:**
    *   **Visuals:** Two blue circular agents ('u' above 'v') aligned vertically within a light green rectangular boundary. Agent 'u' has a downward arrow; agent 'v' has an upward arrow, indicating opposing velocities or an attractive pull.
    *   **Formula:** `f(u,v)_attractive ← (d_uv² / K²) * u⃗`
    *   **Interpretation:** This model describes an attractive force between an 'n' type agent and a 'p' type agent (though both are shown as blue circles here, the label implies different types). The force is purely distance-dependent (proportional to d_uv²/K²) and scaled by the velocity vector of agent 'u'. The green background box matches the previous diagram, suggesting these forces may be combined or applied in similar contexts.

3.  **n-e attractive alignment force:**
    *   **Visuals:** Two blue circular agents ('u' top-left, 'v' bottom-right) connected by a thick blue line. Agent 'u' has a downward arrow; agent 'v' has an upward arrow. Dashed lines form a right angle at the intersection point below 'u' and left of 'v', suggesting coordinate alignment or projection.
    *   **Formula:** `f(u,v)_attractive-alignment ← ±( (K_uv² / d_uv²) * u⃗ + (K_uv² / d_uv²) * v⃗ )`
    *   **Interpretation:** This model describes an alignment force between an 'n' type agent and an 'e' type agent (again, both shown as blue circles). The force is proportional to the inverse square of the distance (K_uv²/d_uv²) and is the sum of the velocity vectors of both agents, with a possible sign flip (±). This suggests the force encourages agents to align their velocities.

4.  **p-p repulsive force:**
    *   **Visuals:** Two red circular agents ('u' above 'v') aligned vertically within a pinkish-red rectangular boundary. Both have downward-pointing black arrows. A horizontal dashed line separates them. The distance is not explicitly labeled with '< D' but the context implies proximity.
    *   **Formula:** `f(u,v)_repulsive-centroid ← (K_uv² / d_uv²) * c⃗`
    *   **Interpretation:** This model describes a repulsive force between two 'p' type agents. The force is proportional to the inverse square of the distance (K_uv²/d_uv²) and is scaled by a vector 'c⃗', which likely represents the centroid or center-of-mass direction between the two agents. The pinkish-red background distinguishes it from the green-boxed forces above.

**Key Takeaways:**

*   The figure defines four distinct force functions governing interactions between different agent types ('n', 'p', 'e') in a system.
*   Forces are categorized as repulsive or attractive, and some include alignment components.
*   Force magnitudes depend on inter-agent distance (d_uv) and are often scaled by velocity vectors (u⃗, v⃗) or a centroid vector (c⃗).
*   Distance thresholds (like '< D') and scaling constants (C₁, K) are used to modulate force strength.

Node-pack (n-p) attractive forces: Nodes within each variant pack attract each other. This force helps clustering witnesses (lines) providing the same variant, within each lemma's column.

Pack-pack (p-p) repulsive forces: The packs in a column repulse each other, using an inverse-square force on their centroids. This force separates witnesses (lines) providing different variants within each lemma's column.

## Algorithm 1 FDL Organic Step

```fortran
&frac{1} {1}  &FDL  Organic Step
      &frac{1} { 1}  for every vertical slot s do
         2:        for every pair of nodes u, v on s do
         3:          if Euclidean dist. between u, v < min dist.  threshold D then
         4:            apply n-n repulsive force on u, v
         5:            else if u, v is in a pack p then
         6:            apply n-p attractive force on u, v
         7:            end if
         8:            if a non pack member node u overlaps with a pack p then
         9:                apply p-p repulsive force on u
         10:                end if
         11:            end for
         12:            for every pair of nodes u, v on vertical slots s, s+1 do
         13:              if u, v connected by an edge then
         14:                apply n-e attractive alignment force on u, v
         15:              end if
         16:            end for
         17:  end for
         &frac{1} { 1}
*
*     At the end of 30 iterations of the organic step, we apply strong
*     five choice
```

At the end of 30 iterations of the organic step, we apply strong local symmetry and alignment forces for one more iteration to improve the aesthetics of the storyline layout. We apply the steps and their forces iteratively and continuously. In each iteration, we combine the forces to achieve a good balance in convergence to reasonable layouts regardless of the previous layout state. This approach allows for a graceful response to a wide variety of interaction types, speeds, and patterns. This interactive behavior will in turn greatly facilitate the flexible design of coordinated multiple view visualizations that include the new storyline. The number of iterations in the organic step and all constants used in our force functions were chosen empirically

In generating a storyline graph, each organic step computes in O(L∗ W 2 ) time, which dominates the overall time complexity of iteration in the algorithm. It takes under 2 seconds to converge the storyline graph in Figure 1 (not entirely visible), with 494 nodes and 962 edges, using a MacBook Pro with an Intel Core i7 processor. Most of this time is due to rerendering the graph after each iteration, rather than waiting until convergence to render once.

## 5 EVALUATION

We conducted a user study to evaluate the legibility and aesthetics of our storyline technique. We tested the following hypotheses:

H1 Our storyline visualization is easily readable to novice readers.

H2 Our storyline visualization demonstrates clear separation and groupings of entities based on entity relationships. H3 Our storyline algorithm generates topologically good layout.

H4 The density and complexity of our layout affects readability.

## 5.1 Procedure

Nineteen students from a variety of majors participated in this study. To recruit participants, we sent word-of-mouth invitation and email announcements through a campus mailing list. We conducted a separate study session for each participant. The study lasted for an hour and consisted of two sessions with a five-minute break in between. During the first session, participants performed various reading tasks using the storyline layout. In the second session, participants answered a set of qualitative questions regarding the legibility and aesthetics of the layout. The study began with the participant signing the consent form and completing a background survey. After that, we provided a brief introduction to our visualization and demonstrated various reading tasks using our layout. To minimize the influence of learning, we asked participants to perform several training tasks similar to the ones they would be performing in the study. Once the participant was familiar with our visualization, we provided a questionnaire with 18 quantitative tasks. We used two different storyline layouts in this study. One of the layouts was denser (with 50 variants and 13 lines) than the other (with 25 variants and 7 lines). Each participant was presented with either of the layouts. The study was conducted in an isolated room with the participant seated in front of an Apple MacBook Pro with a 15" screen displaying a storyline layout. Participants used typical interaction techniques like pan and scroll with mouse and keyboard. After completing the first session, participants took a five minute break. During this second session the participant provided feedback to 7 qualitative questions. All questions required choosing an answer from multiple choices or supplying a brief numeric or text response. Given ground truth, we computed the error in a participant's answer to each quantitative question as zero or one. Participants also provided their confidence level in performing each of the tasks on a 5-step Likert scale. We used a stopwatch to measure participant response time and recorded responses using textual transcription and audio recording.

## 5.2 Task and Data Analysis

Three analyses were of primary interest: first, whether the visual metaphors used in storyline to represent various entities were intuitive; second, whether the various entity relationships were easily readable using the layout; and finally, whether it was possible to find patterns or similarities between entities using the storyline layout. Correspondingly, we divided the quantitative tasks into three categories: visual metaphor interpretation, reading, and pattern recognition tasks.

Visual metaphor interpretation (category 1) tasks required participants to identify lines and nodes representing witnesses and lemmas. Participants demonstrated very high mean accuracy (Figure 4(Left)), confidence, and speed in performing these tasks, with both the dense and sparse layout. Figure 4(Right) shows most participants completed these tasks within 20 seconds with 100% accuracy. We found strong positive correlation between accuracy and confidence, and moderate negative correlation between speed and confidence, for these tasks.

Fig. 4. Left: Mean accuracy for 3 categories of quantitative tasks with the dense and sparse storyline layouts. Right: User accuracy versus time taken to perform visual metaphor interpretation (category 1), reading (category 2), and pattern recognition (category 3) tasks.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Silvia2016_artifacts/image_000003_735ee87e816e2ee411c7df46c88a4655a4ba3c604f4a01e34a280d7e73ab7759.png)

[Figure Type]: Data Visualization (Bar Chart and Scatter Plots)

The figure consists of two distinct visualizations: a horizontal bar chart on the left and three stacked scatter plots on the right, all related to performance metrics across different categories and tasks.

**Left Panel: Mean Accuracy (%) Bar Chart**
- **Title**: "Mean Accuracy (%)"
- **Y-axis Categories**: 
  - Category 1
  - Category 2
  - Category 3
- **X-axis Label**: "Mean Accuracy (%)" with numerical values ranging from 80 to 102.5.
- **Legend**:
  - Blue bars represent "Dense" data.
  - Green bars represent "Sparse" data.
- **Data Points**:
  - **Category 1**: 
    - Dense: Approximately 98% accuracy with a confidence interval extending slightly above 100%.
    - Sparse: Approximately 97% accuracy with a confidence interval also extending slightly above 100%.
  - **Category 2**: 
    - Dense: Approximately 95% accuracy with a confidence interval extending slightly above 95%.
    - Sparse: Approximately 87.5% accuracy with a confidence interval extending slightly above 87.5%.
  - **Category 3**: 
    - Dense: Approximately 87.5% accuracy with a confidence interval extending slightly above 87.5%.
    - Sparse: Approximately 85% accuracy with a confidence interval extending slightly above 85%.

**Right Panel: Scatter Plots by Category**
- **Category 1**:
  - **Y-axis**: Accuracy (%) ranging from 0 to 100.
  - **X-axis**: Task number ranging from 0 to 45.
  - **Legend**:
    - Task 1 (Blue diamond)
    - Task 2 (Red square)
    - Task 3 (Green triangle)
    - Task 4 (Purple diamond)
  - **Data Points**: Most tasks show high accuracy (near 100%), with some tasks (e.g., Task 2, Task 3) showing lower accuracy (around 50-70%).

- **Category 2**:
  - **Y-axis**: Accuracy (%) ranging from 0 to 100.
  - **X-axis**: Task number ranging from 0 to 45.
  - **Legend**:
    - Task 5 (Blue diamond)
    - Task 6 (Red square)
    - Task 7 (Green triangle)
    - Task 8 (Purple X)
    - Task 9 (Cyan diamond)
    - Task 17 (Orange circle)
  - **Data Points**: Most tasks show high accuracy (near 100%), with some tasks (e.g., Task 6, Task 8) showing lower accuracy (around 50-70%).

- **Category 3**:
  - **Y-axis**: Accuracy (%) ranging from 0 to 100.
  - **X-axis**: Task number ranging from 0 to 80.
  - **Legend**:
    - Task 10 (Blue diamond)
    - Task 11 (Red circle)
    - Task 12 (Green triangle)
    - Task 13 (Purple X)
    - Task 14 (Cyan X)
    - Task 15 (Orange circle)
    - Task 16 (Plus sign)
    - Task 18 (Red dash)
  - **Data Points**: Most tasks show high accuracy (near 100%), with some tasks (e.g., Task 11, Task 13) showing lower accuracy (around 50-70%).

**Key Takeaways**:
- The bar chart indicates that "Dense" data generally achieves higher mean accuracy compared to "Sparse" data across all categories.
- The scatter plots reveal that while most tasks within each category achieve high accuracy, there are specific tasks that perform significantly worse, indicating variability in task performance within each category.
- The confidence intervals in the bar chart suggest that the differences in mean accuracy between "Dense" and "Sparse" data are statistically significant, especially in Category 1 and Category 2.

Reading (category 2) tasks required participants to identify variants for lemmas, categories of variants, and witnesses contributing those variants. Participants showed moderately high mean accuracy (Figure 4(Left)), confidence, and speed in performing these tasks, with both the dense and sparse layout. Figure 4(Right) shows most participants completed these tasks within 20 seconds with 100% accuracy. A few participants demonstrated poor accuracy and confidence reading variants with similar spelling due to small font size. We found strong negative correlation between speed and confidence for these tasks.

Pattern recognition (category 3) tasks required finding groupings of lines in blobs, indicating common variants between witnesses. Participants demonstrated good mean accuracy (Figure 4(Left)), confidence, and speed performing these tasks with both the dense and sparse layouts. As shown in Figure 4(Right), most of the tasks were completed within 20 seconds. Task 18 required participants to trace a set of lines converging at various points through the layout, indicating their similarity in providing variants. Due to the higher complexity of the task, participants took more time completing this task. We found strong to moderate negative correlation between speed and accuracy, and between speed and confidence, and moderate positive correlation between accuracy and confidence for these tasks.

We performed a Wilcoxon Rank-Sum test on two unpaired samples of performance, on the dense and sparse layouts, for each of the three categories of quantitative tasks. All test results showed p values much larger than 0.05, indicating accuracy, confidence, and speed distribution is identical for both of these layouts.

To analyze the responses to the qualitative questions, we divided the questions into two categories-category 1 questions were related to the aesthetics, spacing, density, and complexity of the storyline layout. All participants agreed that the storyline layout was appealing to them with an average rank of 4.2 (1=least appealing, 5=most appealing). Participants provided feedback such as: they really liked how lines were grouped; the lemmas and the variants were nicely spaced; and overall the layout was clear and easy to read. A few participants who used the dense layout observed that some parts of the layout had more line crossings, which made it difficult to read the line labels. Overall, participants gave an average rating of 3.7 for the spacing, density, and complexity of the layout (1=low, 5=high). Category 2 qualitative questions asked participants to identify the quantitative tasks that were relatively easy or difficult to perform using the storyline layout. Many participants stated that identifying the text line (transparent) and omission for a lemma (red blobs) were the easiest. Many participants found that tracing groups of lines throughout the layout was relatively difficult, especially in places with many line crossings and line wiggles.

## 5.3 Findings

In this section we relate both quantitative and qualitative findings of the study to our hypotheses and draw conclusions.

Quantitative analysis shows high mean performance for reading and visual metaphor interpretation tasks. Most participants completed these tasks within 20 seconds with very high accuracy and confidence. A few participants had difficulty reading due to the smaller font size displaying the text. None of the participants had prior experience with Latin. Therefore, we accept H1 and conclude that our storyline representation of the critical apparatus is easily readable to novice readers.

The pattern recognition tasks were designed to evaluate H2. Quantitative analysis shows good mean performance for these tasks. A

few participants reported line crossing caused difficulty tracing lines throughout the layout. Most of these tasks were completed within 20 seconds with very high accuracy and confidence, which is consistent with all 3 categories of tasks. However, participants took a longer time to accurately perform tasks of higher complexity. Therefore, we claim H2 holds true and conclude that our storyline visualization demonstrates clear separation and groupings of entities based on entity relationships.

Instead of generating an optimal layout with minimal line crossing and line wiggling, which is computationally expensive, our FDL algorithm produces a topologically good enough layout, which allows users to perform various tasks with reasonable speed and accuracy. Our quantitative analysis indicates participants were able to perform reading and pattern recognition tasks with high mean accuracy, confidence, and speed. Our qualitative analysis demonstrates participants found the storyline layout to be aesthetically pleasing and nicely spaced with moderate density and complexity. Therefore, we can accept H3 and conclude that even though our layout does not meet the standard of an optimized layout, it is a sufficient layout for readability.

To evaluate H4, we ran a Wilcoxon Rank-Sum test on performance data drawn from two samples (dense and sparse) for each of the three categories of quantitative tasks. The results indicate no significant difference in accuracy, confidence, or speed for tasks performed with either the dense or sparse layout. Therefore, we reject H4 and claim that density and complexity of the layout does not affect the readability of our storyline visualization.

The results from our user study demonstrates that our storyline visualization was easy to use for novice readers, who performed various reading and pattern recognition tasks with accuracy and efficiency that was not significantly affected by the complexity of the layout.

## 6 CONCLUSION

This paper presents outcomes of an initial phase of ongoing research on highly interactive storyline visualization. Before moving to the next phase, we set out to investigate the legibility and effectiveness of the current storyline layout. The next phase of the research includes implementation of user interactions to dynamically generate inputs to the storyline layout in real time, followed by an extensive usability evaluation of how interaction affects the usability of the layout. Representing the text of a critical edition as the top line within the same view as the witness lines causes the text line to disappear during vertical scrolling, affecting scalability. In the future, we plan to use a separate view for the top line to improve the scalability of our storyline layout. We anticipate that the dynamic querying capability of our storyline visualization will help users browse and dissect detailed relational structures in data like that of a critical apparatus. Highly dynamic querying calls for layout techniques that dynamically generate sufficiently good layouts at interactive speeds. Current storyline techniques do not produce layouts quickly enough to accommodate more than limited interaction capabilities. The work described here represents a step toward a general-purpose storyline technique that allows visualization designers and users to interact with appealing layouts in more complex and integrated multiview visualization designs.

## ACKNOWLEDGMENTS

This work was supported as a part of the Digital Latin Library project by a grant from the Andrew W. Mellon Foundation.

## REFERENCES

- [1] T. L. Andrews and C. Mac´e. Beyond the tree of texts: Building an empirical model of scribal variation through graph analysis of texts and stemmata. In Literary and Linguistic Computing, volume 28, pages 504-521, December 2013.
- [2] L. Byron and M. Wattenberg. Stacked Graphs - Geometry &amp; Aesthetics. In IEEE Transactions on Visualization and Computer Graphics, pages 14(6), 1245-1252, 2008.
- [3] W. Cui, S. Liu, L. Tan, C. Shi, Y. Song, Z. Gao, H. Qu, and X. Tong. TextFlow: Towards Better Understanding of Evolving Topics in Text. In IEEE Transactions on Visualization and Computer Graphics, pages 17(12):2412-2421, 2011.
- [4] R. H. Dekker and G. Middell. Computer-Supported Collation with CollateX: Managing Textual Variance in an Environment with Varying Requirements. In Supporting Digital Humanities, pages 17-18. University of Copenhagen, Denmark, 2011.
- [5] M. Dork, D. Gruen, C. Williamson, and S. Carpendale. A visual backchannel for large-scale events. In IEEE Transactions on Visualization and Computer Graphics, pages 16(6):1129-1138, 2010.
- [6] T. M. J. Fruchterman and E. M. Reingold. Graph drawing by forcedirected placement. In Software- Practice and Experience, volume 21, pages 1129-1164, November 1991.
- [7] S. Havre, B.Hetzler, and L. Nowell. ThemeRiver: In Search of Trends, Patterns, and Relationships. In IEEE Transactions on Visualization and Computer Graphics, pages 8(1):9-20, 2002.
- [8] S. Janicke, A. Geßner, M. Buchler, and G. Scheuermann. Visualizations for Text Re-use. In International Conference on Information Visualization Theory and Applications (IVAPP). 59-70, June 2014.
- [9] T. Jankun-Kelly, T. Dwyer, D. Holten, C. Hurter, M. N¨ollenburg, C. Weaver, and K. Xu. Scalability Considerations for Multivariate Graph Visualization. In A. Kerren, H. C. Purchase, and M. O. Ward, editors, Multivariate Network Visualization, volume 8380 of Lecture Notes in Computer Science, chapter Scalability Considerations for Multivariate Graph Visualization, pages 207-235. Springer, 2014.
- [10] N. W. Kim, S. K. Card, and J. Heer. Tracing genealogical data with timenets. In Proceedings of the International Conference on Advanced Visual Interfaces, pages 241-248, 2010.
- [11] J. Leskovec, L. Backstrom, , and J. Kleinberg. Meme-tracking and the dynamics of the news cycle. In Proceedings of the 15th ACM SIGKDD international conference on Knowledge discovery and data mining, KDD '09, pages 497-506, New York, NY, USA, 2009. ACM.
- [12] S. Liu, Y. Wu, E. Wei, M. Liu, and Y. Liu. StoryFlow: Tracking the Evolution of Stories. In IEEE Transactions on Visualization and Computer Graphics, volume 19, pages 2436-2445, December 2013.
- [13] M. Ogawa and K.-L. Ma. Software evolution storylines. In Proceedings of the 5th international symposium on Software visualization, pages 35-42. ACM, 2010.
- [14] D. Schmidt and R. Colomb. A data structure for representing multiversion texts online. In International Journal of Human-Computer Studies, 67(6), pages 497-514, 2009.
- [15] Y. Tanahashi, C.-H. Hsueh, and K.-L. Ma. An Efficient Framework for Generating Storyline Visualizations from Streaming Data. In IEEE Transactions on Visualization and Computer Graphics, volume 21, pages 730-742, 2015.
- [16] Y. Tanahashi and K.-L. Ma. Design Considerations for Optimizing Storyline Visualizations. In IEEE Transactions on Visualization and Computer Graphics, volume 18, pages 2679-2688, December 2012.
- [17] Titus Calpurnius Siculus and Caesar Giarratano. Calpurnii Et Nemesiani Bucolica. 1910.
- [18] F. Viegas, M. Wattenberg, and K. Dave. Studying Cooperation and Conflict between Authors with history flow Visualizations. In CHI,Vienna, Austria,, 2004.
- [19] C. Weaver. A User Interface for Interactive Construction of HighlyCoordinated Visualizations. In University of Wisconsin-Madison, June 2006.