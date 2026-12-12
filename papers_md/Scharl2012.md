## Extraction and Interactive Exploration of Knowledge from Aggregated News and Social Media Content

Arno Scharl, 1 Alexander Hubmann-Haidvogel, 1 Albert Weichselbraun, 2 Gerhard Wohlgenannt, 3 Heinz-Peter Lang, 1 Marta Sabou 1

1 MODUL University

Vienna, Department of New Media Technology Am Kahlenberg 1 1190 Vienna, Austria +43 1 3203555 301 {scharl, hubmann-haidvogel, lang, sabou}@modul.ac.at

2 University of Applied Sciences Chur, Faculty of Information Science Pulvermuehlestrasse 57 7004 Chur, Switzerland +41 812863 727 albert.weichselbraun@ htwchur.ch

3 Vienna University of Economics and Business, Institute for Information Business, Augasse 2-6 1090 Vienna, Austria +43 1 31336 5228 gerhard.wohlgenannt@ wu.ac.at

## ABSTRACT

The webLyzard media monitoring and Web intelligence platform (www.webLyzard.com) presented in this paper is a flexible tool for assessing the positioning of an organization and the effectiveness of its communications. The platform aggregates large archives of digital content from multiple stakeholders. Each week it processes millions of documents and user comments from news media, blogs, Web 2.0 platforms such as Facebook, Twitter and YouTube, and the Web sites of companies and NGOs. An interactive dashboard with trend charts and complex map projections shows how often and where information is published. It also provides a real-time account of topics that stakeholders associate with an organization. Positive or negative sentiment is computed automatically, which reflects the impact of public relations and marketing campaigns.

## Author Keywords

Interactive exploration of information spaces; social media monitoring tools; Web intelligence; visual analytics.

## ACM Classification Keywords

H.5.2 [Information Interfaces and Presentation]: User Interfaces - Interaction styles.

## INTRODUCTION

Interactive computing systems have been designed for analyzing social media streams across various domains including sports (Marcus et al., 2011), politics (Diakopoulos et al., 2010; Shamma et al., 2010) and climate change (Hubmann-Haidvogel et al., 2009), focusing on specific aspects like (sub-)event detection (Adams et al., 2011),

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee.

EICS'12, June 25-26, 2012, Copenhagen, Denmark.

Copyright 2012 ACM 978-1-4503-1168-7/12/06...$10.00.

classification (Hubmann-Haidvogel et al., 2009), and the analysis of video broadcasts (Diakopoulos et al., 2010). Such media monitoring tools shed light on stakeholder perceptions, reveal flows of relevant information, and provide timely feedback for marketing and public outreach activities. Developers of such tools draw upon expertise from several disciplines including human-computer interaction, information visualization, natural language processing, and semantic systems in order to address two major challenges: (i) collect, analyze and structure very large document collections originating from sources that are heterogeneous in terms of their authorship, formatting, style (e.g., news article versus tweets), and update frequency (weekly, daily or minute-based); (ii) provide an interactive interface not only to select a relevant subset of the information space, but also to analyze and manipulate the extracted data.

The context-sensitive environment presented in this paper allows to analyze and manipulate the extracted knowledge, and to navigate the information space along multiple dimensions. Such an environment, in line with the challenges described above, requires scalable information extraction algorithms, and a rapid synchronization of multiple coordinated views. The webLyzard platform provides accurate annotation services to enrich documents with geospatial, semantic and temporal tags. Such annotations describe complex relations, which are best understood in graphical form. For this purpose, the system synchronizes geographic maps, tag clouds, keyword graphs as well as two- and three-dimensional information landscapes. These visualizations help users to understand the context of the extracted knowledge - e.g. processing search queries and showing the most relevant documents in a regional context, or comparing the online coverage by different stakeholders.

The remainder of this paper is structured into three parts: (i) the introduction of Media Watch on Climate Change, a public Web portal that aggregates environmental information from a variety of online sources including news media, blogs and other social media such as Twitter, YouTube and Facebook (www.ecoresearch.net/climate); (ii) a generic overview of the user interface design including the main interface elements and the synchronization mechanism employed to continuously update them; and (iii) a detailed description of the portal features including topic management, visualizations, and data services.

## ENVIRONMENTAL USE CASE

Acquiring, managing and applying knowledge are crucial steps in addressing environmental issues effectively, and ensuring that change is conceived and implemented on both regional and society-wide scales (Bowman, 2008). Climate change is a good example, characterized by diverse opinions of stakeholders with different backgrounds and expertise. Understanding the reach of topics discussed and the opinions voiced by various parties is a complex task that requires knowledge on how topics and stakeholders relate to each other. The Media Watch on Climate Change (www.ecoresearch.net/climate; Figure 1 addresses this task. It provides analytical and visual methods to support different types of information seeking behavior such as browsing, search, trend monitoring and visual analytics.

The platform detects and tracks the evolution of topics that are frequently mentioned in a given data sample (typically, a collection of Web documents crawled from relevant sources). The advanced data mining techniques underlying the platform extract a variety of contextual features from the document space. A portfolio of synchronized visualizations allows both an overall insight into the evolution of the data set along the dimensions defined by these contextual features (temporal, geographic, semantic, and attitudinal), and subsequent drill-down functionalities to analyze details of the data itself. A key strength of the interface is that it relies on the multiple coordinated views metaphor, also known as linked or tightly coupled views in the literature (Hubmann-Haidvogel et al., 2009), where a change in one of the views triggers an immediate update of the others (e.g., when a new document is viewed, the maps pan and zoom to the most relevant areas for this document).

The Media Watch on Climate Change currently harvests data from a range of relevant sources including 150 AngloAmerican news media sites, blogs, Web 2.0 platforms (Twitter, Youtube, Facebook), scientific outlets, and the Web sites of environmental organizations and Fortune 1000 companies. At any given time, only a subset of the vast document space is displayed, depending on the selected source, time interval and affective value (e.g., positive news media articles published in the first quarter of 2012).

The system automatically extracts the dominant issues that are discussed in conjunction with a selected topic - e.g. COP17 in Durban as shown in Figure 1 - and displays them through a set of charts that show the frequency and sentiment of a topic, as well as the observable level of disagreement among stakeholders.

Figure 1. Screenshot of the Media Watch on Climate Change (News Media, Nov 2011 - Jan 2012)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Scharl2012_artifacts/image_000000_dc2d32444158a230d99fde86ab4a4638dc93b8de9aff128cd383145c4b4b1077.png)

[Dashboard Interface]: The image displays a complex, multi-panel dashboard from the “ECResearch.net” platform, specifically its “Climate Change Media Watch” module. It is not a chart, plot, or diagram in the traditional sense, but rather an interactive data visualization system designed for real-time monitoring of climate change discourse across media sources.

The interface is structured into several functional zones:

1. **Top Navigation Bar**:
   - Date range selector: “01 Nov 2011” to “31 Jan 2012”
   - Filter options: “News Media”, “Unfiltered”, “About”, “Help”
   - Search bar with query: “Durban('COP(-) )?17” — indicating a search for documents related to COP17 (Durban Climate Conference)
   - User profile icon and system status indicators

2. **Left Sidebar — TOPICS & ASSOCIATIONS**:
   - **TOPICS** section lists categorized keywords with associated document counts:
     - General: Climate Change (6867), Climate Sciences (327), Climate Policy (258), Mitigation (384), Adaptation (509)
     - World Summits: Qatar (COP18) (96), Durban (COP17) (2732), Cancun (COP16) (392), Copenhagen (COP15) (897)
     - Own Topics: Carbon Emissions (1891), Mashabane (246)
   - **ASSOCIATIONS** section under “Durban (COP17)” shows co-occurring terms with frequency counts:
     - kent (405), legal instrument (175), africa’s foreign minister (64), minister jayanthi natarajan (98), durban platform (149), huddled (15), durban deal (107), aosos (76), binding cuts (62), figueres (285), agnieszka flak (57), xie (135), legal outcome (52), excluded under kyoto (31), combet (313)

3. **Central Panel — Sentiment Analysis Graph**:
   - Title: “Frequency | Sentiment | Disagreement” (tabs selected: “Sentiment”)
   - Y-axis: “Sentiment (+/-)” ranging from -20 to +20
   - X-axis: Time period from “Nov” to “Jan” (likely November–January 2011–2012)
   - Multiple colored lines represent different sentiment trajectories over time
   - A tooltip highlights a specific event: “Durban (COP17) soil erosion kent figueres” with values F: 650, S: -4.24 (σ 10.4), dated Nov 27 – Dec 03
   - Below the graph: “Document Summary” and “Extended Quote” tabs; currently showing a quote from Times LIVE article titled “Mashabane hopeful on COP 17 talks - Times LIVE”, published Dec 9, 2011, referencing Busi Ndlovu of Oxfam protesting coal-based energy use at Durban’s beachfront

4. **Right Panel — Semantic Map & Tag Cloud**:
   - **Semantic Map**: Interactive geographic visualization showing clusters of topics around Durban, South Africa. Labels include “legal outcome”, “carbon emissions targets”, “santorum”, “mercury”, “palm oil”. Zoom controls and layer toggles are present.
   - **Tag Cloud**: Word cloud displaying frequently occurring terms such as “carbon”, “energy”, “emission”, “climate”, “conference”, “country”, “delegation”, “negotiation”, etc., with font size proportional to frequency.

5. **Bottom Panel — Search Results & Keyword Graph**:
   - Tabs: “Similar Documents”, “Nearby Locations”, “Search Results”, “Keyword Graph” (selected: “Search Results”)
   - Results list: 100 out of 2732 documents matching the query
   - Each result includes date, snippet, and average sentiment score (e.g., “+12”, “-17”, “+25”)
   - Example entries:
     - “Mber, 2011 08:08. Protesters at cop 17...”
     - “Grosser - National Statement to 11 SpeechNational Statement to...”
     - “States in peril rebel at cop 17...”
     - “UNFCCC join hands to help green...”
   - Average Sentiment: -0.2
   - Geographic Map (

The search results are also mapped on geographic and semantic maps to show the geographic distribution of the coverage (e.g., which places are the most talked about?), as well as its semantic content (e.g., how many documents talk about a specific issue?).

While the Media Watch on Climate Change focuses on environmental issues, the same technology is currently being used for other domains as well, including Web intelligence platforms for NOAA, the National Oceanic and Atmospheric Administration (www.noaa.gov) and the Vienna Chamber of Commerce (www.wkw.at).

In the next sections, we detail the generic aspects of our technology that support the development of interactive computing applications in various subject domains.

## USER INTERFACE DESIGN

Following an evolutionary systems development approach (Scharl, 2000), rapid feedback cycles and agile software development (Dönmez and Grote, 2011) have been instrumental in the conceptualization and implementation of the Media Watch on Climate Change. For this purpose, ongoing usability inspections have been conducted to analyze and assess the system. This low-overhead, heuristic approach asks a team of experts to investigate the interface design against recognized usability principles. The evaluation has been performed periodically during the design and implementation phases, and improvements were integrated into the prototype early in the development cycle. A summative usability evaluation will be conducted in the third quarter of 2012 (see "Summary and Conclusion" section).

The webLyzard information exploration and retrieval interface (="dashboard") helps users to interactively identify, track and analyze topics across stakeholders and sources. It builds upon a comprehensive content repository structured along geospatial, semantic and temporal dimensions. The dashboard is divided into six main content areas, shown in Figure 2 and described in the following.

## Overview of the webLyzard Dashboard

1. Sources and Settings: Drop-down elements in the upper menu let users choose the relevant constraints that are relevant for their exploration, including (i) time interval, (ii) document source, and (iii) global sentiment filter (unfiltered, positive, negative). In conjunction with full-text search capabilities and the resulting keyword graph (showing a network of co-occurring terms extracted in real time from the selected data source), the global sentiment filter is an effective means to investigate stakeholders' associations with a topic of interest.
2. Topics: The upper left window of the dashboard contains the topic management and content navigation. On mouse-over, users have the following options: (a) click on a term to trigger the full-text search; (b) use topic markers (= small rectangles) to select the topics to be shown in the charts; (c) compute related
3. terms to update the associations window ('arrow down' symbol); (d) add/modify topics and email alerts with the topic editor ('settings' symbol).
3. Trend Charts: Interactive charts show the frequency of selected topics in the specified time interval (default: two months), as well as the observed sentiment and disagreement regarding these topics.
4. Content View: The content view below shows the active document including keywords, publication date, place of publication (source geography), and primary location that is being referenced (target geography).
5. Search Results: The lower third of the dashboard displays the list of terms associated with a selected topic, as well as search results ranked by similar topic or nearby location (on either the document or sentence level).
6. Visualizations: To reveal complex and often hidden relations within the document repository, webLyzard integrates geographic maps, ontology graphs, tag clouds, and information landscapes to visualize semantic context. Maps are re-sized automatically and can be repositioned using drag-and-drop operations (see below for a detailed description of the synchronization mechanism).

Figure 2. Main elements of the webLyzard dashboard

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Scharl2012_artifacts/image_000001_77719ca388e207a3d887c5020d87edb7ddadfa45d02f03f24e47a42688bc7c1c.png)

[Figure Type]: System Architecture / Dashboard Interface

This figure displays a comprehensive web-based dashboard interface titled “Sources and Settings” from the platform “webLyzard,” specifically configured for “ECOresearch.net” with a focus on “Climate Change.” The layout is organized into six distinct functional panels, each representing a different analytical or visualization module within the system.

Panel 1 (Top Left): “Topics”
- Displays categorized topic tags under “General” and “World” sections.
- Topics include: Climate Change (4112), Climate Sciences (207), Climate Policy (66), Situation (146), Qatar (COP18) (57), Durban (COP17) (394), Cancun (COP16) (73), Copenhagen (COP15) (225).
- Also includes an “Own Topics” section with user-defined tags.
- Purpose: Topic classification and filtering based on relevance and frequency.

Panel 2 (Top Center): “Trend Charts”
- Line chart showing temporal trends over dates from Jan 27 to Mar 17.
- Three lines labeled: “Durban (COP17)” (green), “Cancun (COP16)” (red), “Copenhagen (COP15)” (blue).
- Y-axis labeled “Frequency of occurrence,” ranging from 0 to 100.
- Shows peaks around Feb 10–12 for Durban, with Cancun and Copenhagen showing lower but fluctuating frequencies.
- Purpose: Visualize temporal evolution of topic mentions across major climate conferences.

Panel 3 (Top Right): “Semantic Map”
- Geographic map overlay with colored circular nodes indicating semantic clusters.
- Nodes are color-coded (pink, green, red) and positioned over regions such as Australia, Southeast Asia, and parts of North America.
- Labels visible: “warming and climate,” “environmental issues.”
- Purpose: Spatial representation of thematic associations in search results or document metadata.

Panel 4 (Center): “Content View”
- Displays a sample document snippet titled “Energy Efficiency - Environment - smh.com.au.”
- Snippet text discusses federal government actions, energy efficiency efforts, and financial impacts related to climate policy.
- Includes metadata: Published in AU, Test results for Sydney, Date: 2013-03-12.
- Purpose: Preview of relevant documents retrieved by the system, with contextual excerpts.

Panel 5 (Bottom Left): “Associations”
- Lists “Charm Terms” including: warming and climate, ben cubby, activism, heartland institute, hurricanes, etc. bigger, hurricane zone, national weather service, national hurricane center, storms, high tide, tornado.
- Each term has a checkbox and associated color-coded bar (likely indicating strength or category).
- Purpose: Display co-occurring or semantically linked terms extracted from corpus analysis.

Panel 6 (Bottom Right): “Visualizations”
- Contains two sub-panels:
  a) “Tag Cloud”: Words like “inside coal,” “energy,” “government,” “greenhouse,” “growth,” “group,” “growth,” “greenhouse,” “growth,” “group,” “growth” — arranged by size/frequency.
  b) “Geographic Map”: Satellite-style map with overlaid lines and points, possibly showing event locations or data trajectories (e.g., hurricane paths, disaster zones).
- Purpose: Aggregate textual and spatial visualizations for quick insight into dominant themes and geographic patterns.

Overall System Functionality:
- The dashboard integrates multiple NLP and GIS-based analytics modules to monitor, visualize, and interpret climate-related discourse across news sources, academic papers, and policy documents.
- Real-time or near-real-time updates are implied by date stamps (e.g., “17 Mar 2012, 13:21”) and dynamic charting.
- Designed for researchers, policymakers, or analysts tracking climate change communication and impact.

Key Takeaways:
- The system enables multi-dimensional exploration of climate discourse through temporal, spatial, semantic, and textual lenses.
- Integration of conference-specific data (COP events) suggests targeted monitoring of international climate negotiations.
- Use of “webLyzard” branding indicates proprietary technology for web-scale text mining and visualization.
- All components are interconnected via underlying search engine and indexing infrastructure (“powered by webLyzard technology” noted at bottom right).

No speculative interpretation beyond visual evidence is provided; all descriptions are grounded in labeled elements, visible data, and structural layout.

## Temporal Controls

Users can adjust the time interval and access historic data by selecting "from" and "to" dates using the two calendar elements. This is a global setting that not only affects the trend chart, as outlined in the next section, but also limits search queries and dynamic visualizations to the chosen time interval. Dates can be selected by navigating one day or week into the past or future by using the provided back and forward buttons, respectively, or by selecting a specific date using the drop-down calendar. Selecting a new "to" date automatically updates the trend charts, the active document, as well as the semantic map in case the new date belongs to a different weekly snapshot.

## Real-Time Map Synchronization

The maps on the right side of the dashboard facilitate access to the underlying knowledge base. Clicking on the 'maximize' button increases the size of the maps; clicking on the 'popup' button opens the map in a separate browser window (which allows using the system in multiple-screen configurations). Maps can be rearranged by dragging them to the desired position, and switched on and off using the buttons in the top bar.

The various windows are tightly coupled - user actions in one window trigger an immediate update of all other displays - thus supporting an interactive exploration of the information space (Hubmann-Haidvogel et al., 2009; Scharl, 2006). As an alternative to entering query terms to find specific documents, users can click on any position in the maps (not only on the markers) to retrieve articles related to that particular location, topic or domain concept.

Hovering above a map previews the document closest to the current position of the mouse pointer, but does not activate it. When previewing documents, the other visualizations on the right side automatically adjust to show the immediate context of the previewed documents. Users who want to focus on a particular region can disable this default setting and "freeze" the currently displayed part of the map by pressing the pause button.

## TOPIC MANAGEMENT

Registered users can add and modify topics through the topic editor, which also provides the option to set customized email alerts. The mouse-over 'settings' symbol to activate the editor is available in the topic management section.

## Topic Editor

Each topic is represented as a list of regular expressions; i.e., a term list with optional wildcards for matching arbitrary character strings. For computing the charts and ranking search results, a document is considered relevant to the topic if it contains at least one of the stated terms. The topic label (= the name to be displayed in the topic management section) itself is not considered in the matching process.

## Sentiment Detection

Measures of bias in news and social media coverage are essential when investigating trends and differing perceptions of interest groups (Scharl and Weichselbraun, 2008). A significant portion of news and social media coverage contains opinions with clear economic relevance: customer and travel reviews, for example, or articles of well-known and respected bloggers who influence purchase decisions. Analyzing and acting upon user-generated content is becoming imperative for decision makers aiming to engage large user communities.

The ever increasing amount of articles and the limits of human cognition require automated approaches to analyzing the sentiment expressed in user-generated content. As part of opinion mining, sentiment detection identifies and aggregates polar opinions - i.e., positive or negative statements about facts. For achieving accurate results, one needs to deal with the inherent ambiguities of human languages. webLyzard's method to determine sentiment automatically has continually been optimized since 2003, directing particular attention to the context of opinionated terms when resolving such ambiguities (Gindl et al., 2010).

webLyzard not only uses sentiment information to enrich visualizations such as tag clouds, geographic maps and information landscapes, but also offers high-performance data services (see below) for tagging third-party content.

## Trend Chart

Showing the rise and decay of topics over the last two months (default value, which can be changed using the date selector), the trend chart provides the following time series:

- Frequency (total, positive and negative) represents the number of occurrences in the last seven days. Selecting positive or negative coverage through the global sentiment filter affects the data displayed in the chart. Once activated, the footer of the portal also shows the current filter status.
- Sentiment shows the average sentiment towards the selected topic for the selected source and interval.
- Disagreement computed as standard deviation of the sentiment distribution reflects how contested a particular topic is (the term 'oil spill', for example, tends to have a low standard deviation since everyone agrees on its negative connotation).

Display Features. The vertical axis is rescaled automatically, a feature that is particularly useful if one keyword dominates the coverage and therefore obscures the distributions of the other keywords. Hovering above a data point displays the associated keywords and daily statistics (frequency, mean and standard deviation of sentiment). This mouseover effect identifies topical trends and shows their impact on the individual peaks in the chart. Clicking on a data point triggers a search for this particular topic cluster in the preceding week.

## MAP VISUALIZATIONS

The dashboard offers a suite of visualizations that display information along two main contextual dimensions: semantic and geographic. The Geographic Map allows users to interact with the information space in terms of the geographic locations relevant for the documents (i.e., both that of the author and the target of the document). The semantic dimension of the information space is exposed by three different views that leverage increasingly complex semantics: the tag cloud is derived from the most frequently mentioned keywords in the information space, the information landscape displays clusters of topically related documents thus depicting intrinsic semantic relations between documents, and, finally, the ontology graph displays an a-priori constructed semantic model of the domain and assigns each document to the best-matching concept.

## Geographic Map

The geographic map shows the locations of documents based on analyzing their textual content - a process typically referred to as "geo-tagging" (Amitay et al., 2004). The Active Document is highlighted by a yellow asterisk, and the letters [a-e] represent the five highest-ranking documents in the Similar Topics view. If interested in a specific location rather than a topic, users can click anywhere on the map to activate the closest document (hovering above the map previews the document, but does not activate it).

After entering a search term, the set of results is visualized in the geographic map. Circular markers show the target geography of the found articles. The diameter of the marker represents the number of matching documents for a given location, its color the average sentiment of these matches. Using a color range from yellow to either green or red, trajectories link the source and target geography of an article (source geography = location of the publisher; target geography = main location referenced in the document). The little '+' symbol on the right side of the window allows users choosing alternative base maps (e.g. NASA Blue Marble, Political Borders, Google Terrain, etc.), as well as deactivating the circular markers or trajectories.

## Tag Cloud

The tag cloud visualizes the most relevant keywords identified in recent online publications of a stakeholder group. Terms are arranged alphabetically; size and opacity are proportional to their importance - i.e., their relative frequency in the text archive (more frequent terms are rendered in darker shades, using a larger font, less frequent terms using a smaller font and lower opacity settings).

The color of terms indicates their sentiment (positive = green; neutral = black; negative = red). This allows investigating the "spin" across sources; e.g. typically balanced news media coverage compared to the very positive slant characteristic for corporate publications found on the Web sites of Fortune 1000 companies.

## Information Landscape

Reflecting topical relatedness in large document repositories, information landscapes cluster and visualize massive amounts of textual data (Krishnan et al., 2007). They implement the concept of 'location' in an innovative way that transcends the traditional geographic interpretation. The information landscape resembles a geographic map at first sight. Instead of geographic proximity, however, it represents semantic similarity between documents. At the time of map generation, its topography is determined by the content of the knowledge base. The peaks of the virtual landscape indicate abundant coverage on a particular topic, whereas valleys represent sparsely populated parts of the information space. The visualization provides the following interface elements mapped onto the underlying topography (Sabol and Scharl, 2008; Sabol et al., 2010):

- Captions. The keywords for each peak are calculated automatically, based on the content of surrounding documents.
- Document Markers. The markers [1-5] show the position of the documents from the Nearby Locations window, thus allowing a cross-interrogation along both semantic and geographic dimensions by showing topics and document clusters that are being discussed in conjunction with neighboring locations
- Document Selection. Hovering above any location in the map shows a preview of the closest matching document in the active document window, clicking selects this document (each of the small gray dots, which become visible after zooming in, represents one document).

## Ontology Graph

The ontology graph displays a clickable domain model that matches documents and concepts to help users determine their current location in the information space. The ontology graph depicts hierarchical relations as arrows. The currently active document is highlighted by a yellow asterisk, and the letters [1-5] represent the classification of the five highest-ranking documents in the similar locations view. Clicking on a concept activates the highest-ranking document for this particular concept.

## SEMANTIC SEARCH

The search box is located in the top bar of the portal. The system supports the usual wildcard characters - while the asterisk (*) symbol represents any number of unknown characters, for example, the question mark (?) represents exactly one character. The results are displayed either on the sentence or the document level:

- Sentence Level. Upon entering a search query, the system lists all sentences containing the search term and groups them by document. The column headers show publication date, document sentiment, currently selected and total number of matches, and average sentiment of the displayed search results. Users can sort the results by their date of publication as well as the sentiment on both the document level and the sentence level (the color of the term reflects sentence-level sentiment).
- Document Level. Two just-in-time information retrieval agents list documents referring to similar topics and nearby locations relative to the Active Document (the term 'nearby locations' referring to the five documents with the closest target geography). The document markers (a-e, 1-5) are also used in the various maps to indicate the position of this document. The value underneath the markers represents document sentiment. Clicking on the text block extends the quote, clicking on the circular marker on the left activates that particular document. Back and forward buttons enable the user to browse the list of related documents. RSS links provide a continuously updated list of documents related to the query.

A full-text query not only returns the search results, but also updates other views including associations, similar topics, keyword graph, various maps as well as the content view, which summarizes the highest-ranking document including source and target geography. Advanced query options extend the capabilities of the simple search. They enable users to filter the search results by specifying restrictions based on document metadata (title, source, date, location, etc.).

## SUMMARY AND CONCLUSION

This paper described the development of the Media Watch on Climate Change (www.ecoresarch.net/climate), a complex interactive computing system to extract actionable knowledge from unstructured and heterogeneous environmental resources. Addressing the inherent ambiguities of natural languages, the interactive process comprises document sample selection, query definition, and the configuration of filtering options and output services.

The extraction and interactive exploration of knowledge has significant commercial potential from market research and business intelligence to campaign management, product development, and monitoring the effectiveness of outreach programs. The gathered information creates feedback loops and shows how well an organization's communication is received, understood, and remembered. By uncovering patterns and trends in online media coverage and making them available through an interactive dashboard, the webLyzard platform (www.weblyzard.com) and its portfolio of semantic technologies helps to allocate communications resources and reach target audiences effectively.

Future research will involve a summative usability evaluation utilizing the eye tracking facilities of the University of Applied Sciences Chur (www.cheval-lab.ch). Formal experiments with test users will collect quantitative performance measurements (e.g., time required to successfully complete a given task) and analyze the collected data to optimize the interface structure and guide future development efforts.

## ACKNOWLEDGMENTS

The data integration, annotation and visualization methods presented in this paper were developed as part of DIVINE (www.weblyzard.com/divine), a research project funded by FIT-IT Semantic Systems of the Austrian Research Promotion Agency (www.ffg.at) and the Federal Ministry for Transport, Innovation and Technology (www.bmvit.gv.at).

## REFERENCES

1. Adams, B., Phung, D. and Venkatesh, S. (2011). Eventscapes: Visualizing Events Ever Times with Emotive Facets. 19th ACM International Conference on Multimedia (MM-2011). Scottsdale, USA: 1477-1480.
2. Amitay, E., Har'El, N., Sivan, R. and Soffer, A. (2004). "Web-a-Where: Geotagging Web Content", 27th Annual International ACM SIGIR Conference on Research and Development in Information Retrieval. Sheffield, UK: ACM Press. 273-280.
3. Bowman, T. (2008). Summary Report: A Meeting to Assess Public Attitudes about Climate Change. Silver Springs: National Oceanic and Atmospheric Administration (NOAA), George Mason University.
4. Diakopoulos, N., Naaman, M. and Kivran-Swaine, F. (2010). Diamonds in the Rough: Social Media Visual Analytics for Journalistic Inquiry. IEEE Symposium on Visual Analytics Science and Technology (VAST-2010). Salt Lake City, USA: IEEE: 115-122
5. Dönmez, D. and Grote, G. (2011). "Managing Uncertainty in Software Development Projects", Agile Processes in Software Engineering &amp; Extreme Programming. Ed. A. Sillitti. Berlin: Springer. 326-328.
6. Gindl, S., Weichselbraun, A. and Scharl, A. (2010). Cross-Domain Contextualisation of Sentiment Lexicons. 19th European Conference on Artificial Intelligence. H. Coelho et al. Lisbon, Portugal: IOS Press: 771-776.
7. Hubmann-Haidvogel, A., Scharl, A. and Weichselbraun, A. (2009). "Multiple Coordinated Views for Searching and Navigating Web Content Repositories", Information Sciences, 179(12): 1813-1821.
8. Krishnan, M., Bohn, S., et al. (2007). "Scalable Visual Analytics of Massive Textual Datasets", 21st IEEE International Parallel &amp; Distributed Processing Symposium. Long Beach, USA: IEEE Computer Society.
9. Marcus, A., Bernstein, M.S., et al. (2011). Twitinfo: Aggregating &amp; Visualizing Microblogs for Event Exploration. Annual Conference on Human Factors in Computing Systems. Vancouver, Canada: ACM: 227-236.
10. Sabol, V. and Scharl, A. (2008). "Visualizing TemporalSemantic Relations in Dynamic Information Landscapes", 11th International Conference on Geographic Information Science (AGILE-2008). Girona, Spain: AGILE Council.
11. Sabol, V., Syed, K.A.A., et al. (2010). Incremental Computation of Information Landscapes for Dynamic Web Interfaces. 10th Brazilian Symposium on Human Factors in Computer Systems (IHC-2010). M.S. Silveira et al. Belo Horizonte, Brazil: BCS: 205-208.
12. Scharl, A. (2000). Evolutionary Web Development. London: Springer.
13. Scharl, A. (2006). "Tightly Coupled Geospatial Interfaces for Collaborative Systems and Just-in-Time Information Retrieval Agents", Research in Computing Science, 25: 3-18.
14. Scharl, A. and Weichselbraun, A. (2008). "An Automated Approach to Investigating the Online Media Coverage of US Presidential Elections", Journal of Information Technology &amp; Politics, 5(1): 121-132.
15. Shamma, D.A., Kennedy, L. and Churchill, E.F. (2010). Tweetgeist: Can the Twitter Timeline Reveal the Structure of Broadcast Events? ACM Conference on Computer Supported Cooperative Work. Savannah, USA.