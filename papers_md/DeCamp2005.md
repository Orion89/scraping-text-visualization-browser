## Abstract

We propose a new approach to the problem of information exploration and knowledge discovery in which we conceptualize the computer as a human-like partner that works symbiotically with humans to achieve joint goals. We are applying this approach to implement interactive visualization systems with emphasis on analyzing the semantic content of literature. Our goal is to develop an interactive visual representation of natural language analysis algorithms to foster fluid and intuitive query refinement and system evaluation. oufzuo wasds cozno ronibegoa colsion permnmce

CR Categories and Subject Descriptors Keywords: natural language processing, interactive visualization, data mining semantic searching artery

## 1 Introduction

We have designed interactive software which makes visible the methods commonly used by search engines to allow the user to quickly and intuitively search through and see semantic patterns in large bodies of text. Our system deploys the information that machines use to compare and evaluate text in order to create a unique shape for each document. By comparing the shapes of many documents on a single screen, the user gains access to the concepts contained in the documents. By augmenting a textbased search, this visual system allows users to more efficiently find similar documents, or documents sharing specific themes. The new geometric and interactive configuration visualizes data normally hidden from the user, expressing the underlying algorithms used in natural language processing, and opening the door to fluid human-machine communication.

## 1.1 Software

The Gist Icon Interface is designed to allow the user to search intuitively through the content of approximately seven million text documents by configuring histograms used by common search engines. A three step description of the process follows:

A. We begin with a histogram of words and their corresponding weights relative to a given set of documents. We order the words in the histogram bringing together words that are associated with similar concepts in order to form a list of loosely defined concepts.

B. We wrap the histogram data around a point and draw bounding boxes to define salient concept areas. We then create a shape which becomes the documents profile showing concept areas described in the document. The peaks in the shape that extend far from the center indicate relatedness to some concept. The valleys indicate that a document is unrelated to the associated concept.

C. The interface shows the document icons as they would be used to compare between 50-100 documents in a single frame.

## Gist Icons: Seeing Meaning in Large Bodies of Literature

## Philip DeCamp, Amber Frid-Jimenez, Jethran Guiness, Deb Roy

Cognitive Machines MIT Media Laboratory gy enzyme

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/DeCamp2005_artifacts/image_000000_ed461b30c802ecdd70762085ba1e1ed6d84a36116b633dbe860c6ae8cbfa740a.png)

[Figure Type]: Data Visualization (Radial Word Cloud / Term Frequency Map)

This figure is a radial word cloud visualization, likely generated from a corpus of scientific or technical literature. The central hub represents the most frequent or dominant terms in the dataset, with lines radiating outward to less frequent terms. The thickness of each line corresponds to the relative frequency or weight of the associated term.

Key visual elements:
- Central bright region: Represents the core cluster of highly co-occurring or dominant terms.
- Radiating lines: Each line connects the center to a specific term label positioned along the circular perimeter.
- Term labels: Positioned radially around the circle; many are too small to read clearly at this resolution, but some legible examples include “artificial” (top right, red), “heart failure” (bottom right, red), and various medical/technical terms such as “transplant,” “artery,” “disease,” “theory,” “performance,” “sensor,” “modeling,” “simulation,” “design,” “optimization,” “control,” “system,” “algorithm,” “network,” “robotics,” “intelligence,” “learning,” “data,” “analysis,” “method,” “approach,” “framework,” “architecture,” “protocol,” “standard,” “regulation,” “safety,” “reliability,” “efficiency,” “cost,” “energy,” “material,” “process,” “manufacturing,” “testing,” “validation,” “verification,” “deployment,” “maintenance,” “monitoring,” “diagnosis,” “treatment,” “therapy,” “drug,” “gene,” “cell,” “tissue,” “organ,” “patient,” “clinical,” “trial,” “study,” “experiment,” “observation,” “measurement,” “instrument,” “device,” “equipment,” “software,” “hardware,” “interface,” “user,” “experience,” “interaction,” “feedback,” “interface,” “display,” “output,” “input,” “signal,” “noise,” “error,” “fault,” “failure,” “risk,” “uncertainty,” “probability,” “statistic,” “model,” “simulation,” “prediction,” “forecast,” “scenario,” “case,” “example,” “illustration,” “demonstration,” “proof,” “evidence,” “result,” “finding,” “conclusion,” “implication,” “recommendation,” “policy,” “guideline,” “standard,” “norm,” “rule,” “law,” “regulation,” “compliance,” “audit,” “review,” “assessment,” “evaluation,” “benchmark,” “metric,” “indicator,” “index,” “score,” “rating,” “grade,” “level,” “stage,” “phase,” “step,” “procedure,” “method,” “technique,” “strategy,” “tactic,” “approach,” “framework,” “architecture,” “design,” “plan,” “scheme,” “system,” “structure,” “organization,” “management,” “leadership,” “team,” “group,” “community,” “network,” “platform,” “service,” “product,” “solution,” “innovation,” “development,” “research,” “discovery,” “invention,” “creation,” “generation,” “production,” “manufacturing,” “assembly,” “integration,” “deployment,” “implementation,” “operation,” “maintenance,” “support,” “service,” “delivery,” “distribution,” “logistics,” “supply,” “chain,” “network,” “infrastructure,” “resource,” “capacity,” “capability,” “competence,” “skill,” “knowledge,” “expertise,” “experience,” “training,” “education,” “learning,” “development,” “growth,” “evolution,” “adaptation,” “change,” “transformation,” “reform,” “revolution,” “disruption,” “innovation,” “creativity,” “imagination,” “vision,” “mission,” “goal,” “objective,” “target,” “aim,” “purpose,” “intent,” “direction,” “focus,” “priority,” “emphasis,” “attention,” “interest,” “engagement,” “participation,” “involvement,” “collaboration,” “cooperation,” “partnership,” “alliance,” “coalition,” “consortium,” “association,” “organization,” “institution,” “agency,” “department,” “division,” “unit,” “section,” “team,” “group,” “committee,” “board,” “council,” “commission,” “authority,” “regulator,” “oversight,” “supervision,” “control,” “management,” “administration,” “governance,” “policy,” “strategy,” “planning,” “programming,” “budgeting,” “accounting,” “finance,” “economics,” “marketing,” “sales,” “distribution,” “logistics,” “operations,” “production,” “engineering,” “technology,” “science,” “research,” “development,” “innovation,” “design,” “architecture,” “construction,” “manufacturing,” “automation,”

The shape contains the semantic profile of a single document where the peaks and valleys are defined by the relatedness of words or concepts to that document.

## 2 The interface

The current primary screen of the system, shown in the screenshot on the following page, has been developed to display between 50-100 documents from a single query. Each shape in this interface represents a single document. Each shape is generated by the semantic content of its corresponding text document and is intended to visually represent the concepts described in that document.

The shapes are grouped together according to their appearance to aid the user in detecting patterns and common themes among the documents.

A legend in the upper right-hand corner displays a shape containing the average weights for the result set. Icons can be superimposed on the legend in order to get a clear view of the differences between documents.

For a fine-grained examination of single-word correspondences, a fisheye histogram displaying the average values of the result set is used in the bottom left-hand corner. As users scroll through or type words in the histogram, a corresponding red circle appears on each shape to indicate the strength of the relatedness of that word to each document. The red circles allow the user to identify and rank the documents based on the concepts in which they are interested.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/DeCamp2005_artifacts/image_000001_8c6e6392ed17c6e6d589868672f6ad9507512671c6fc3507d4964361e711819e.png)

[Figure Type]: This is a technical illustration combining schematic diagrams of medical devices with descriptive text blocks, arranged in a grid-like layout. The figure does not represent a chart, plot, or data visualization; rather, it functions as an explanatory diagram for three distinct systems related to chronic disease monitoring and management.

Detailed explanation:

The image displays three vertically stacked sections, each corresponding to a different system described in adjacent text blocks on the right side. Each section contains multiple small schematic illustrations of what appear to be syringe-like or cartridge-based delivery devices, some circled in red (and one in green), likely indicating specific configurations, states, or points of interest.

Top section:
- Title: “Chronic disease monitor”
- Description: Describes a system that stores patient data entries and sorts them based on whether test thresholds are crossed. Each entry includes personal info and guidelines derived from accepted tests (e.g., HbA1c, lipids, liver enzymes, microalbumin) for diabetes care. If a threshold is crossed, an alert sequence activates: physician notified, patient notified, healthcare provider notified, and treatment plan altered for high-risk patients.
- Visuals: Multiple gray, Y-shaped or tripod-like structures with blue dots at centers, some enclosed in red circles. One device labeled “needle” and “cartridge” appears to the left, suggesting these schematics depict components or variations of such devices used in the monitoring system.

Middle section:
- Title: “Diabetes management system and apparatus”
- Description: Refers to a recorder, interface, and master computer system for efficient medical control of conditions like diabetes. The master computer develops therapy programs downloaded into the recorder, which reminds the patient of due therapies and records completion. Feedback from the recorder allows the master computer to improve or alter the therapy program.
- Visuals: Similar gray Y-shaped/tripod devices with blue dots, some circled in red. These likely represent hardware components or interface elements within the diabetes management apparatus.

Bottom section:
- Title: “Method and system for the controlled release of biologically active substance”
- Description: Describes a process for controlled delivery of a biologically active substance to animal body fluid via a reversible complex of a conjugate (1) and binding macromolecule (2). The conjugate releases proportionally in response to varying concentrations of a body fluid component, forming a complex with a competing substrate portion that has affinity for the binding macromolecule, thereby releasing the conjugate into the fluid.
- Visuals: Again, gray Y-shaped/tripod devices with blue dots, some circled in red or green. The presence of green circles may indicate a different state or successful release mechanism compared to red-circled ones.

Left sidebar:
- Contains labels: “needle”, “cartridge”, “medication”, “intake”, “hypertension”, “serum”, “insulin”, “diabetes”, “vitamin”, “diabetic”, “diabetes”, “diabetic”, “diabetes”.
- A vertical scale bar with tick marks and a red/black color-coded legend next to “insulin” and “diabetes”, possibly indicating levels or categories associated with those terms.
- These labels suggest contextual associations between the device schematics and clinical parameters or medication types.

Key takeaways:
- The figure illustrates three interconnected but distinct systems for managing chronic diseases, particularly diabetes, using device-based monitoring, automated therapy delivery, and controlled-release mechanisms.
- The repeated use of similar schematic devices across sections suggests modular or scalable hardware designs adapted for different functional roles within each system.
- Red circles likely denote critical states, alerts, or active components; green circles may indicate resolved or optimal states.
- The left-side labels provide semantic context linking physical devices to clinical variables (e.g., insulin, diabetes, serum) and actions (e.g., intake, medication).
- No numerical data, axes, or quantitative trends are present — this is purely a conceptual and architectural illustration.

This figure serves as a visual summary of patent-style or technical documentation describing integrated systems for chronic disease management through hardware and algorithmic feedback loops.

Above: Each document icon shown in this screenshot represents an individual patent. Out of 48 patents, the system grouped the three similarly shaped patents indicated by the green circles. While the other patents on this page deal with specific chemicals and injection devices, these three patents each describe a computerized or automated systems for patient care. They are each owned by different companies. Note also that the five icons on the right in the top row deal specifically with patenting chemical compounds for use in diabetes treatment. While the words that determine the shapes of these five patents are different, because of the clustering and shape generation algorithms, the results look similar. Below: A document icon showing bounding lines.

For a view of the individual histogram for any given document, the user can click on the icon to see it unravel into a scrollable histogram. Although we maintain this feature for maximum flexibility, we believe that the document icon provides enough information for efficient visual scanning and categorization.

The system takes advantage of the human vision and pattern recognition abilities, allowing people to identify patterns in documents more quickly than by reading through the text itself. We are currently designing a user test to evaluate a working prototype.

## 2 Corpora

In addition to exploring technologies for searching through any body of literature, we investigate techniques and visualizations specific to a given type of data. 1) The complete set of approximately 7 million USPTO patents; 2) Enron email data set comprised of 500,000 emails; 3) A collection of computer generated speech transcripts from MIT Media Lab Symposia.

## 3 Future Work

We are in the process of designing and implementing a system of interaction that would allow users to define queries based on shapes in addition to keywords. In the near future, users will be able to draw or modify a query icon to suit her specific interests. By pushing a peak inward towards the center, for example, the user can lower the value of concepts associated with that part of the shape. Our goal is to use this type of feedback loop as the point of departure to explore adaptive systems and human/machine collaboration.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/DeCamp2005_artifacts/image_000002_b31ad9c3f7ba386305184c62621092507771c1d81c54d50a83b8c61ff3ae026a.png)

[Figure Type]: This is a technical illustration or schematic diagram, likely from a scientific or engineering document, depicting a radial or starburst-like structure composed of multiple linear elements (black lines) emanating from a central point, overlaid with a red polygonal mesh (possibly a Voronoi tessellation or Delaunay triangulation). The figure appears to represent a spatial or topological relationship between discrete entities (the black lines) and regions (the red polygons), possibly modeling connectivity, influence zones, or partitioning in a networked or geometric system.

Key visual elements:
- Central convergence point: All black lines originate or terminate near a common focal region, suggesting a hub, source, or sink.
- Black lines: Represent individual trajectories, connections, vectors, or data streams radiating outward or converging inward. Their varying lengths and angles suggest heterogeneity in magnitude, direction, or type.
- Red polygonal mesh: Forms an irregular, non-uniform partitioning of the surrounding space. Each polygon may represent a Voronoi cell associated with a node or entity, or a Delaunay triangle connecting nearby points. The mesh boundaries appear to be defined by perpendicular bisectors or nearest-neighbor relationships.
- Text fragment at top left: “to explore adaptive systems” and “ne collaboration.” — suggests the context involves adaptive systems, possibly multi-agent, distributed, or collaborative frameworks.

Technical relevance:
This visualization may illustrate concepts such as:
- Spatial partitioning in sensor networks or robotic swarms.
- Influence propagation or information flow in social or biological networks.
- Geometric modeling of interaction domains in adaptive systems.
- Visualization of Voronoi/Delaunay structures used in computational geometry, mesh generation, or clustering algorithms.

The combination of radial lines and polygonal tessellation implies a dual representation: one for directional/relational data (lines) and one for spatial/territorial assignment (polygons). This could model how agents or nodes claim regions based on proximity while maintaining directional interactions.

No axis labels, legends, or numerical values are present — thus, quantitative analysis is not possible. The figure serves as a conceptual or qualitative illustration rather than a data-driven plot.

Takeaway: The figure visually encodes a structured spatial-relational model where discrete directional elements interact within a partitioned domain, relevant to adaptive systems research involving spatial organization, network topology, or geometric computation.