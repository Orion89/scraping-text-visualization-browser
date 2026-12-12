## Visual Analysis of Geolocated Echo Chambers in Social Media

Michael Hundt∗ , Bruno Schneider∗ , Mennatallah El-Assady∗ , Daniel Keim∗ , and Alexandra Diehl∗

∗University of Konstanz, Germany

Figure 1: Main interface of our Visual Analytics tool that assists in the exploration of spatiotemporal echo chambers. This figure shows the analysis of tweets corresponding to the Boston Marathon bombing event that occurred on April 15, 2013.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Hundt2017_artifacts/image_000000_f754f0f2a7ec812dbffe254a8c84cc94884bf9a4fe0132274540ba8a7d307a8f.png)

[Figure Type]: System Architecture / Data Visualization Dashboard

This figure displays a complex, multi-panel software interface designed for real-time social media data analysis and geospatial visualization. The system integrates text mining, network analysis, temporal trend tracking, and geographic mapping into a unified dashboard.

---

**Panel 1 (Top Left): Term Frequency & Tag Analysis**
- **Title/Label**: “get Top X” with input field set to “50”, and “Show” button.
- **Columns**: Field, Term count, R., Freq, Text.
- **Data Rows**:
  - `tags`: 1420221 occurrences; frequency rank 0; text “jobs”
  - `sentim...`: 3 occurrences; rank 1; text “prayforboston”
  - `mention`: 5381109 occurrences; rank 2; text “tweetmyjobs”
  - `isRetw...`: 2 occurrences; rank 3; text “oomf”
  - `hasURL`: 2 occurrences; rank 4; text “np”
  - `has@`: 2 occurrences; rank 5; text “love”
  - `content`: 17317598 occurrences; rank 6; text “boston”
  - `category`: 12 occurrences; rank 7; text “bostonsm...”
  - Additional rows include “instagood”, “omspikanya”, “endomondo”, “bostonstrong”, “nowplaying”, “lol”, “weather”, “happy”, “qna”, “food”, “photooftheday”, etc.
- **Interpretation**: This panel lists top terms extracted from social media posts, ranked by frequency or relevance. High counts for “jobs”, “boston”, “tweetmyjobs” suggest event-driven or location-specific discourse.

---

**Panel 2 (Top Center): Geospatial Map Visualization**
- **Title**: “Select a TileFactory” → currently displaying “Stamen B/W” (black-and-white base map).
- **Content**: A grayscale map of Boston, Massachusetts, overlaid with colored markers:
  - Red, green, yellow dots distributed across neighborhoods.
  - Labels visible: “Cambridge Street”, “Fort Point Channel”, “Charles River”, “Seaport District”, “Financial District”, “Back Bay”, “South End”, “Dorchester”, “Roxbury”, “Jamaica Plain”, “Mattapan”, “Hyde Park”, “West Roxbury”, “Newton”, “Waltham”, “Cambridge”, “Somerville”, “Brookline”, “Allston”, “Brighton”, “Fenway”, “Kenmore”, “Mission Hill”, “South Boston”, “East Boston”, “Charlestown”, “Winthrop”, “Revere”, “Chelsea”, “Everett”, “Medford”, “Stoneham”, “Melrose”, “Somerville”, “Cambridge”, “Lexington”, “Arlington”, “Waltham”, “Newton”, “Needham”, “Dedham”, “Hingham”, “Milton”, “Weymouth”, “Quincy”, “Braintree”, “Rockland”, “Hull”, “Malden”, “Everett”, “Revere”, “Chelsea”, “Everett”, “Medford”, “Stoneham”, “Melrose”, “Somerville”, “Cambridge”, “Lexington”, “Arlington”, “Waltham”, “Newton”, “Needham”, “Dedham”, “Hingham”, “Milton”, “Weymouth”, “Quincy”, “Braintree”, “Rockland”, “Hull”, “Malden”.
- **Markers**: Likely represent sentiment (red=negative, green=positive, yellow=neutral) or category-based clustering of social media posts.
- **Technical Relevance**: Enables spatial correlation of social media activity with geographic regions — useful for urban analytics, crisis response, or marketing targeting.

---

**Panel 3 (Top Right): Network Graphs (Two Views)**
- **Top Sub-panel**: Sparse network graph with many small nodes and edges — possibly representing user interactions or hashtag co-occurrence.
- **Bottom Sub-panel**: Dense network graph with labeled nodes:
  - Nodes: “infapopular”, “infapopular”, “TheCommentator”, “promusicalphar”, “themselves”, “infapopular”, “infapopular”, “infapopular”, “infapopular”, “infapopular”, “infapopular”, “infapopular”, “infapopular”, “infapopular”, “infapopular”, “infapopular”, “infapopular”, “infap

## Abstract

In news media, echo chambers refer to situations in which information is amplified or reinforced by communication and repetition. The characteristic of an echo chamber is, therefore, the absence of controversial discussions and a narrow set of opinions about a topic. We propose the use of Visual Analytics to describe spatiotemporal distributions of echo chambers using Twitter data, for specific geolocated events, such as concerts, strikes, demonstrations, etc. We analyze the echo chambers for Boston Marathon Bombing that took place on April 15, 2013. The social groups are displayed by a matrix view containing all connected components of the tweet mention graphs. To identify similar opinions, as well as, the diversity of topics in a discussion, we apply text classification and sentiment analysis. Lastly, we present initial findings based on real-world data.

## 1. Introduction

Nowadays, there is a growing mistrust towards our traditional news media. News consumers are flooded with opinionated information while reporting from particular news agencies is influenced by preset agendas [McC01,WGL04]. In the context of social media as an information source, the factual accuracy and truthfulness for journalism represent a major challenge (see [Whi08] first principle).

We aim to capture the reputation and topic affinity of users [KMZL13] in social media and extract their geospatial context in order to understand how news about local event groups spread geographically and temporally. Humans tend to read and share information that supports their own opinions and ideas [MSLC01]. The phenomena, that an input within a defined system gets repeated, confirmed, and amplified, is known as an echo chamber. Previous work states that social media, such as Twitter, can increase the effects of echo chambers [DG17].

We propose the design of a Visual Analytics tool to explore the geographic distribution of echo chambers, the confirmation biases on given news threads, the positive feedback spirals, and the cit-

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Hundt2017_artifacts/image_000001_261c7da3de15e5d7129c9ceb4227cc2eafe1e0fd2bb32a180aeac921b8bc5414.png)

[Figure Type]: System Architecture / Interactive Map Interface Demonstration

This figure presents three sequential screenshots of an interactive map-based system interface, likely used for geospatial data fusion, query processing, or anomaly detection (e.g., bomb threat mapping). The interface includes toggle controls (“ADD”, “FUSE”), a query input field, and a base map layer overlaid with colored polygonal regions representing detected or fused data clusters.

---

**Panel 1 (Left):**
- **Interface State**: “ADD” checkbox is checked; “FUSE” is unchecked. Query field is empty (“Enter query”).
- **Map Display**: Base map shows Boston area streets including Charles River Esplanade, Storrow Drive, Beacon Street, Commonwealth Avenue, Boylston Street, Huntington Avenue, and Columbus Avenue.
- **Overlay**: A single large rectangular region in the upper center is filled with a mosaic of red, green, and yellow polygons — indicating multiple overlapping or adjacent data clusters. A separate teal-colored rectangular region appears in the lower left, possibly representing a different dataset or unprocessed area.
- **Technical Relevance**: Demonstrates initial state where data is being added but not yet fused. The presence of two distinct colored regions suggests multi-source or multi-layer data ingestion.

---

**Panel 2 (Center):**
- **Interface State**: Identical to Panel 1 — “ADD” checked, “FUSE” unchecked, query field still empty.
- **Map Display**: Same base map.
- **Overlay**: Now two separate rectangular regions are visible — one in the upper center (same as Panel 1), and a new one in the lower center. Both contain the same red/green/yellow mosaic pattern.
- **Technical Relevance**: Indicates that additional data has been added to the system (perhaps from a new query or sensor input), resulting in a second cluster being rendered. The unchanged “FUSE” status implies these clusters remain independent and unfused.

---

**Panel 3 (Right):**
- **Interface State**: “ADD” is now unchecked; “FUSE” is checked. Query field contains the text “bomb”.
- **Map Display**: Same base map.
- **Overlay**: The previous large mosaic regions have disappeared. Instead, numerous small, scattered polygonal markers (red, green, yellow) appear distributed across the map, particularly along Commonwealth Avenue, Boylston Street, and Huntington Avenue. Some markers are clustered near intersections or specific points.
- **Technical Relevance**: This panel demonstrates the effect of activating the “FUSE” function after entering a query (“bomb”). The system appears to perform spatial fusion or aggregation based on the query, collapsing previously large, diffuse clusters into discrete, localized detections. The color coding may represent confidence levels, threat severity, or source attribution (e.g., red = high confidence, green = low confidence, yellow = uncertain). The disappearance of large blocks suggests that fusion operationally refines or re-partitions the data according to the query context.

---

**Key Takeaways:**
- The system supports dynamic data layering (“ADD”) and spatial fusion (“FUSE”) operations.
- Query input (“bomb”) triggers a transformation in how data is visually represented — from broad, overlapping clusters to precise, point-like detections.
- Color-coded polygons likely encode metadata such as detection confidence, category, or origin.
- The interface enables iterative exploration: users can add raw data, then fuse it under specific conditions to reveal refined insights.
- Technical relevance lies in demonstrating a workflow for geospatial intelligence systems — particularly those involving threat detection, sensor fusion, or real-time situational awareness.

No numerical values, axes, or legends are explicitly labeled beyond the UI elements and street names. All visual changes are qualitative and operational, reflecting state transitions in a software system rather than quantitative measurement.

(a) Adding a dataset by geo-filter

(b) The resulting dataset from (a)

(c) Result after a fused search for "bomb"

Figure 2: The subfigures show the consecutive, interactive creation of a search space.

izens' appealing to a given topic depending on demographic and local news exposure.

## 2. User Credibility Scoring

We aim to analyze first-hand information from key eye-witnesses for a given event. This can include their spatial proximity to the event, the overall topic structure, as well as, temporal dynamics. Using geotagged tweets, we measure the average spatial proximity of a person to an event. This is combined with the tweet timestamp and user's topic affinity to identify credible eye-witnesses. In addition, the users' credibility score incorporates metadata such as retweet-counts, the number of posts per user, and other content analysis measures. Our credibility metric is aligned to the work of Castillo et al. [CMP11]. This scoring is computed per user and comprises the number of followers, the number of friends, the number of posted tweets, and the creation time of a user (how old is the user's Twitter account).

Future work will include the user's geographic proximity to an event and a topic affinity measure. In addition, the credibility of a tweet will adopt a heuristic that weights the content usefulness based on character repetition, the number of distinct tokens, and whether the tweet references valid URLs. Hereby, the extraction of URLs provides room for future domain link analysis.

## 3. Visual Interface Design

Our Visual Analytics approach is tailored to the analysis of echo chambers based on contextual data coming from tweets. Figure 1 shows a screen-shot of the system. The ranking list allows the users to inspect the most relevant topics. A histogram with the topic distribution shows the average sentiment using a bi-polar colormap from positive to negative. Both views enable users to compare the topic diversity within the analyzed dataset.

The central map panel allows for the analysis of the geographic distribution of the tweets. In order to select and filter tweets, users can query the database using a fulltext search, as well as geo-filtering. The ADD and FUSE functionality enables users to interactively build flexible search spaces, e.g., by selecting particular regions on the map, as shown in Figure. 2.

Moreover, our tool provides a view of the social groups in the graph matrix panel. These are all connected components of the tweet mention graphs, i.e., user-tweet node-link diagrams (see Figure. 3). Users can filter one or more connected components as an echo chamber to be visualized on the map panel. The organization of the graph provides insight into the general structure of the echo chamber and its tweets. Hereby, the credibility score of every user is mapped to the brightness of its corresponding node. The color of an edge represents the sentiment value (negative, neutral, or positive) of the tweet. Using the brushing-and-linking of the coordinated views, users are enabled to explore all potential echo chambers and inspect details of their associated tweets.

Figure 3: Social Groups View. Each node represents a user and the brightness his/her credibility score. The edges represent tweets, while the edge directions indicate are mentions of the other users within the tweet. The colors red, yellow and green indicate its sentiment negative, neutral, or positive, respectively.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Hundt2017_artifacts/image_000002_9cbfeb60bd91ad97fefddd24b723128eb80b883b124e8c710654829d390a4721.png)

## 4. Use Case

We gathered two weeks of twitter data, before and after the Boston Marathon Bombing in 2013. In our use case, we filtered for #bostonmarathon to analyze the social groups. Beside smaller, more local connected-components where users chatter about the marathon sports event, a huge burst emerged when the bombing happened. This outburst was accompanied with a predominantly negative sentiment scoring of the associated tweets, indicating the disappear of users from this criminal act.

## 5. Conclusions

We presented the first prototype of our Visual Analytics system that allows users to analyze geolocated echo chambers using Twitter data. We propose a measure for the credibility of Twitter users. This is used for understanding the uncertainty of connected components in the mention graphs and indicated the overall reliability of the echo chambers. Future work will include the analysis of geospatial- and topic- proximity, and how they impact echo chamber polarization.

## References

- [CMP11] CASTILLO C., MENDOZA M., POBLETE B.: Information Credibility on Twitter. In Proceedings of the 20th International Conference on World Wide Web (New York, NY, USA, 2011), WWW '11, ACM, pp. 675-684. doi:10.1145/1963405.1963500. 2
- [DG17] DU S., GREGORY S.: The Echo Chamber Effect in Twitter: does community polarization increase? Springer International Publishing, Cham, 2017, pp. 373-378. doi:10.1007/ 978-3-319-50901-3\_30. 1
- [KMZL13] KUMAR S., MORSTATTER F., ZAFARANI R., LIU H.: Whom Should I Follow?: Identifying Relevant Users During Crises. In Proceedings of the 24th ACM Conference on Hypertext and Social Media (New York, NY, USA, 2013), HT '13, ACM, pp. 139-147. doi:10.1145/2481492.2481507. 1
- [McC01] MCCOMBS M.: Agenda-setting. In International Encyclopedia of the Social Behavioral Sciences, Smelser N. J., Baltes P. B., (Eds.). Pergamon, Oxford, 2001, pp. 285 - 288. doi:10.1016/ B0-08-043076-7/04310-2. 1
- [MSLC01] MCPHERSON M., SMITH-LOVIN L., COOK J. M.: Birds of a feather: Homophily in social networks. Annual review of sociology 27, 1 (2001), 415-444. 1
- [WGL04] WANTA W., GOLAN G., LEE C.: Agenda setting and international news: Media influence on public perceptions of foreign nations. Journalism And Mass Communication Quarterly 81, 2 (2004), 364-377. doi:10.1177/107769900408100209. 1
- [Whi08] WHITE A.: To tell you the truth: the Ethical Journalism Initiative. Aidan Patrick White, 2008. 1