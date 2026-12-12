## Come Hack with OpeNER!

## Workshop Programme

- 9:00 - 9:20 Introduction by Workshop Chair
- 9:20 - 10:30 Tutorial: OpeNER technology
- 10:30 - 11:00 Coffee break
- 11:00 -11:45 Demo/Posters

Carlo Aliprandi, Sara Pupi and Giulia di Pietro, Ent-it-UP: a Sentiment Analysis system based on OpeNER cloud services

Jordi Atserias, Marieke van Erp, Isa Maks, German Rigau and J. Fernando Sánchez-Rada, EuroLoveMap: Confronting feelings from News

Estela Saquete and Sonia Vázquez, Improving reading comprehension for hearing impared students using Natural Language Processing

Aitor García Pablos, Montse Cuadros, Seán Gaines and German Rigau, OpeNER demo: Open Polarity Enhanced Named Entity Recognition

Andoni Azpeitia, Alexandra Balahur, Montse Cuadros, Antske Fokkens and Ruben Izquierdo Bevia, The Snowball effect: following opinions on controversial topics

Stefano Cresci, Andrea D'Errico, Davide Gazzé, Angelica Lo Duca, Andrea Marchetti and Maurizio Tesconi, Tour-pedia: a Web Application for Sentiment Visualization in Tourism Domain

- 12:00 -13:00 Lunch break
- 12:00 - 16:00 Hackathon
- 16:00 - 16:30 Coffee break
- 16:30 - 17:30 Results presentation

## Editors

| Seán Gaines    | Vicomtech-IK4   |
|----------------|-----------------|
| Montse Cuadros | Vicomtech-IK4   |

## Workshop Organizers/Organizing Committee

| Rodrigo Agerri       | EHU/UPV       |
|----------------------|---------------|
| Montse Cuadros       | Vicomtech-IK4 |
| Francesca Frontini   | CNR-ILC       |
| Seán Gaines          | Vicomtech-IK4 |
| Ruben Izquierdo      | VUA           |
| Wilco van Duinkerken | Olery         |

## Workshop Programme Committee

| Carlo Aliprandi     | Synthema      |
|---------------------|---------------|
| Andoni Azpeitia     | Vicomtech-IK4 |
| Aitor Garcia-Pablos | Vicomtech-IK4 |
| Angelica Lo Duca    | CNR-IIT       |
| Isa Maks            | VUA           |
| Andrea Marchetti    | CNR-IIT       |
| Monica Monachini    | CNR-ILC       |
| German Rigau        | EHU/UPV       |
| Piek Vossen         | VUA           |

## Table of contents

| Ent-it-UP: a Sentiment Analysis system based on OpeNER cloud services ,Carlo Aliprandi, Sara Pupi and Giulia di Pietro ..................................................................................................................... 1   |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| EuroLoveMap: Confronting feelings from News, Jordi Atserias, Marieke van Erp, Isa Maks, German Rigau and J. Fernando Sánchez-Rada ................................................................................... 5                          |
| Improving reading comprehension for hearing impared students using Natural Language Processing , Estela Saquete and Sonia Vázquez ..................................................................................................... 8        |
| OpeNER demo: Open Polarity Enhanced Named Entity Recognition, Aitor García Pablos, Montse Cuadros, Seán Gaines and German Rigau ........................................................................................ 12                      |
| The Snowball effect: following opinions on controversial topics, Andoni Azpeitia, Alexandra Balahur, Montse Cuadros, Antske Fokkens and Ruben Izquierdo Bevia, ......................................... 15                                      |
| Tour-pedia: a Web Application for Sentiment Visualization in Tourism Domain, Stefano Cresci, Andrea D'Errico, Davide Gazzé, Angelica Lo Duca, Andrea Marchetti and Maurizio Tesconi ....... 18                                                   |

## Author Index

Atserias, Jordi ....................................................................................................................................... 5

Aliprandi, Carlo ................................................................................................................................... 1

Azpeitia, Andoni ............................................................................................................................... 15

Balahur, Alexandra ............................................................................................................................ 15

Cresci, Stefano .................................................................................................................................. 18

Cuadros, Montse .......................................................................................................................... 12,15

Di Pietro, Giulia .................................................................................................................................. 1

D'Errico, Andrea ............................................................................................................................... 18

Fokkens, Antske ................................................................................................................................ 15

Gaines, Seán ...................................................................................................................................... 12

García-Pablos, Aitor .......................................................................................................................... 12

Gazzé, Davide ................................................................................................................................... 18

Izquierdo-Beviá, Ruben .................................................................................................................... 15

Lo Duca, Angelica ............................................................................................................................ 18

Maks, Isa ............................................................................................................................................. 5

Marchetti, Andrea ............................................................................................................................. 18

Pupi, Sara ............................................................................................................................................ 1

Rigau, German ............................................................................................................................... 5,12

Saquete, Estela .................................................................................................................................... 8

Sánchez-Rada, J.Fernando .................................................................................................................. 5

Tesconi, Maurizio ............................................................................................................................. 18

Van Erp, Marieke ................................................................................................................................ 5

Vázquez, Sonia .................................................................................................................................... 8

## Preface/Introduction

The OpeNER team is delighted to present a Tutorial and a Hackathon together in a one-day workshop on multilingual Sentiment Analysis and Named Entity Resolution using the OpeNER NLP pipelines as web services in the Cloud.

OpeNER hopes to repeat the success from the July 2013 Amsterdam Hackathon (http://www.opener-project.org/2013/07/18/opener-hackathon-in-amsterdam/) in which a broad spectrum of real end user SMEs, Micro-SMEs, Freelancers and even a few from technology giants, built creative applications using the OpeNER webservices. For examples of the applications built follow the URL provided above.

The proposed workshop will present briefly the project, and all the technology (http://openerproject.github.io/ ) multilingual NLP tools and resources created within the project. Additionally, it will be a slot for presentations of demos created before the Hackathon and presented in the call for papers.

The workshop will be complemented by a half day Hackathon. The Hackathon will encourage participants to form ad hoc multidisciplinary teams, brainstorm an idea, implement it and present a demo from which a winner will be picked by popular vote. Most of the "core developers" of the OpeNER pipeline technology will be available to help you out and get started.

All participants will be given access to the collateral needed such as NLP tools and resources in six languages beforehand from publicly deployed web services. As of writing the initial versions of the services are publically available at http://opener.olery.com. In order to present a demo or paper to the workshop the only thing that needs to be added is imagination.

## Ent-it-UP

## A Sentiment Analysis system based on OpeNER Cloud Services

## Sara Pupi, Giulia Di Pietro, Carlo Aliprandi

Synthema Srl Via Malasoma 24 56121 Ospedaletto (Pisa) - Italy {sara.pupi, giulia.dipietro, carlo.aliprandi}@synthema.it

## Abstract

In this paper we present a web application that exploits OpeNER Cloud Services. Ent-it-UP monitors Social Media and traditional Mass Media contents, performing multilingual Named Entity Recognition and Sentiment Analysis. Since consumers tend to trust the opinion of other consumers, reviews and ratings on the internet are increasingly important. Given the huge amount of data flowing in the web, it has become necessary to adopt an automatic data analysis strategy, in order to understand what people think about a certain product, brand or topic. The goal of Ent-it-Up is to carry out statistics about retrieved entities and display results in a communicative, intuitive and user friendly interface. In this way the final user can easily have a hint about people opinions without wasting too much time in analyzing the huge amount of User-Generated Content.

Keywords: Reference Application, OpeNER, Named Entity Recognition and Classification, Sentiment Analysis, Social Media, User-Generated Content.

## 1. Introduction

Customer reviews and ratings on the internet are increasingly important in the evaluation of products and services by potential customers. In certain sectors, it is even becoming a fundamental variable in the purchase decision. Consumers tend to trust the opinion of other consumers, especially those with prior experience of a product or service, rather than trust company marketing opinions which are usually business oriented. Given the huge amount of data flowing in the web, it has become necessary to adopt an automatic data analysis strategy. It gives the possibility to understand what people think about a certain product, brand or topic without wasting too much time in exploring User-Generated Contents.

On the other hand, traditional Mass Media still play an important role in the way people get information. Opinion Mining in Media is a pretty new - but already consolidated - field of research. People operating in this sector aims to know who is speaking, about what, when and in what sense. Named Entity Recognition and Classification (NERC) are important in determining roles (who, what and when) while Sentiment Analysis (SA) is necessary to determine the attitude of a writer with respect to the overall contextual polarity of the text (what sense).

OpeNER has created base technologies for Crosslingual NERC and Sentiment Analysis that are enabling industry users both to implement and contribute to a basic set of core technologies that all require and allow them to focus their efforts on providing tailored and innovative solutions at the rules and analysis levels. OpeNER aims to provide enterprise and society with online services for Crosslingual Named Entity Recognition and Classification and Sentiment Analysis.

In the paper we will present a new multimedia web application, Ent-It-UP, developed leveraging on OpeNER Cloud Services 1 . This application is a media monitoring solution for live analytics on User-Generated Contents (UGCs) and video contents.

## 2. Ent-it-UP design

Ent-it-UP is an application accessible from the Web that provides users with a clear and effective visualization of the knowledge extracted from two different sources: User-Generated Contents and the transcriptions of videos. In the following sections we describe the necessary steps which will lead from the collected data to their communicative and intuitive visualization through the Ent-it-UP interface.

## 1.1 Data harvesting

The first thing that has to be done is to collect the data and store them into a database.

The data are taken from two different sources, in order to have the possibility to look at the same thing from two different point of view. In fact, the first source we take our data from are Social Media (such as blogs, forums, Online Travelling Agencies and so on) - which can be taken into account to know what people think -, and the second one are international news programs - which can be taken into consideration to know what news say. The first dataset needs to be pre-processed in order to delete noise and get clean text. On the other hand the news programs, needs to be processed by the SAVAS Speech Recognition Engine 2 in order to get transcriptions of the recorded videos. The system returns both an XML file and a plain text file. The XML contains information about words' timestamp and will be used to link transcribed text to the video itself. The raw text will be taken as input by OpeNER tools. The same happens to the UGC text previously cleaned.

1 http://opener.olery.com/

All the data retrieved so far are stored on a MongoDB management system.

## 1.2 Data Annotation

The raw text files obtained are processed by the OpeNER Cloud Services which consist of a series of NLP tools, listed below.

- Language Identifier
- Tokenizer
- Tree Tagger
- Part-of-Speech Tagger
- Polarity Tagger
- Property Tagger
- Constituent Parser
- Kaf-Naf Parser
- Named Entity Recognition
- Scorer
- Named Entity Detection
- Opinion Detector

It is possible to use only some of the NLP tools or all of them. Of course, some basic analysis is required to provide implementation of Named Entity Recognition and Sentiment Analysis. This basic analysis can be performed by only two NLP tools, which are the Tokenizer (as far as the language of the text is known, otherwise the Language Identifier is required too) and the Part-of-Speech Tagger.

Thus, in order to implement Ent-it-UP functionalities, these are the four NLP tools that have been used:

- Tokenizer
- Part-of-Speech Tagger
- Named Entity Recognition
- Polarity Tagger

2 http://voiceinteraction.pt

The result is a KAF (Knowledge Annotation Framework) [1][2] file which has an XML-like structure. It consists of several linguistic layers (Figure 1).

Figure 1. KAF Layers.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000000_f768958102fb02db85a3a0c0761df98b98867309925fb2b637aa5890ce9e7464.png)

[Figure Type]: System Architecture Diagram

This figure illustrates a hierarchical, layered system architecture for natural language processing (NLP) or sentiment analysis, structured as a vertical pipeline with six distinct modules arranged from bottom to top. Each module is represented by a yellow cylindrical block with black text labeling its function. Blue upward-pointing arrows indicate the directional flow of data or processing between consecutive layers.

From bottom to top, the modules are:

1. **Text** – The foundational input layer, representing raw textual data (e.g., sentences, documents, or user-generated content).
2. **Terms** – Processes the raw text into discrete linguistic units (tokens), such as words or subword elements, enabling further syntactic and semantic analysis.
3. **Chunks** – Groups terms into meaningful phrases or syntactic constituents (e.g., noun phrases, verb phrases), capturing local context and structure.
4. **Dependencies** – Analyzes grammatical relationships between chunks or terms (e.g., subject-verb agreement, modifier-head relations), modeling sentence structure beyond linear sequence.
5. **Named Entities** – Identifies and classifies specific real-world objects within the text (e.g., persons, organizations, locations, dates), extracting structured semantic information.
6. **Sentiment** – The final output layer, which derives affective polarity (positive, negative, neutral) or intensity from the enriched linguistic representation built by lower layers.

Data flows unidirectionally upward: Text → Terms → Chunks → Dependencies → Named Entities → Sentiment. This implies that each higher-level module depends on the output of the preceding one, forming a cascaded processing pipeline where semantic and syntactic understanding progressively informs the final sentiment classification.

Key takeaways:
- The architecture embodies a bottom-up, compositional approach to NLP, where low-level linguistic features are incrementally combined to support high-level semantic interpretation.
- No mathematical operations or numerical values are depicted; the diagram focuses on functional modularity and data dependency.
- The design suggests modularity and potential scalability — each layer could be independently implemented or replaced (e.g., using different chunking algorithms or entity recognition models).
- The absence of feedback loops or parallel branches indicates a strictly sequential, feedforward pipeline suitable for deterministic or rule-based systems, though it may also represent a conceptual abstraction of more complex deep learning architectures.

This structure is typical in traditional NLP pipelines (e.g., spaCy, NLTK-based systems) and aligns with cognitive linguistics models where meaning emerges from structured composition of linguistic primitives.

The annotated levels of the KAF that will be taken into account from the Ent-it-UP system are the terms level (from which it gets the word polarity) and the named entities level. These data are also added to the MongoDB database.

## 1.3 Data Processing

Once the raw texts have been transformed into KAF, they can be elaborated. Some PHP scripts perform queries to the MongoDB collections and return quantitative results such as entity frequency, entity occurrences and other metrics.

## 1.4 Data Visualization

The above mentioned results have now to be shown. Some of the functionalities offered by Ent-it-UP are the following.

Figure 2. Ent-it-UP tagcloud

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000001_8ca50bdd1591f30924f7a80cb0ea208e16a2cd7407c9c616a9f2da8e42f70251.png)

[Figure Type]: This is a screenshot of a web interface for the OpenNER system, specifically displaying an "Entity UP!" feature that visualizes named entities extracted from text. The central area shows a word cloud or tag cloud of Italian political and cultural entities (e.g., "Palazzo Chigi", "Matteo Renzi", "Forza Italia"), indicating the system's ability to identify and rank entities by frequency or importance.

Key elements:
- Header: "OpenNER" logo with navigation tabs: Home, Video, Info.
- Left panel: "Entity UP!" section with a search box labeled "Search entity:".
- Right panel: Filters for "Domain" (TV News, Documentaries) and "Language" (Italian, English).
- Central visualization: A dynamic word cloud where entity size likely reflects relevance or occurrence count.
- Footer: Stylized orange skyline silhouette, possibly representing Rome or a generic cityscape.

Technical relevance:
This figure demonstrates the user-facing output of an NER (Named Entity Recognition) system designed for multilingual and multi-domain text analysis. It highlights real-time entity extraction and ranking capabilities, particularly for Italian political discourse. The interface supports filtering by domain and language, suggesting adaptability across media types and linguistic contexts. The visual design emphasizes clarity and interactivity, making complex NLP results accessible to non-expert users.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000002_1943076fe92fcdfcea15fbc501a4f93720893c6eaec193dd799dadfe87dbf239.png)

[Figure Type]: System Interface Screenshot with Data Visualization and Entity Extraction

This figure displays a screenshot of the OpenNER web interface, specifically showing the “Video” tab active. The system is designed for Named Entity Recognition (NER) on video content, extracting and visualizing entities such as persons, organizations, and locations.

The interface is structured into three main horizontal sections:

1. **Top Navigation Bar**:
   - Logo: “OpeNER” with a circular icon.
   - Tabs: “Home”, “Video” (active), “Info”.
   - Sub-navigation under “Video”: Three orange arrow-shaped buttons labeled “Videos”, “Transcription”, “Statistics”.

2. **Middle Section (Entity Composition & Video Player)**:
   - Left side: A pie chart titled “Entities composition”, displaying proportional breakdown of detected entity types:
     - “person: 87.2 %” (green segment — dominant)
     - “location: 22.4 %” (orange segment)
     - “organisation: 10.1 %” (blue segment)
     - Note: Percentages sum to >100%, suggesting possible overlap or multiple annotations per frame; source cited as “MyCharts.com”.
   - Right side: Embedded JW Player video player showing a live or recorded scene with three individuals seated at a table. One person stands speaking. Background includes a wall with repeated “PD” logos (possibly Partito Democratico). Video controls show current time “00:57”, total duration “01:48”, and CC (closed captions) enabled.

3. **Bottom Section (Entity Visualization & Timeline)**:
   - Left: A white card displaying extracted named entities arranged spatially around the central text “Palazzo Chigi” (in large font). Surrounding entities include:
     - “Marina Lebara” (top-left)
     - “Tribunale Di Ancona/Commissione Borso” (top-center)
     - “Nazionale” (left)
     - “Governo” (left)
     - “Fermo” (right)
     - “Girona” (right)
     - “Parlamento” (right)
     - “Corte Suprema Indiana” (bottom-left)
     - “Barack Bush” (bottom-left)
     - “Peter Barone” (bottom-center)
     - “Salvatore Grano” (bottom-right)
     - “Maurizio Paresi” (bottom-right)
     These are likely co-occurring or contextually linked entities extracted from the video’s audio or visual metadata.
   - Right: A horizontal timeline bar labeled “Palazzo Chigi” with start time “00:00” and end time “01:48”, indicating temporal alignment of this entity within the video.

Key Takeaways:
- The system performs real-time or post-hoc NER on video content, categorizing entities by type and frequency.
- “Palazzo Chigi” is highlighted as a primary location entity, possibly serving as an anchor for contextual clustering of other entities.
- The spatial arrangement of surrounding entities suggests a semantic or co-occurrence-based visualization, not just linear listing.
- The presence of diverse entities (e.g., “Barack Bush”, “Corte Suprema Indiana”) alongside Italian political terms (“Governo”, “Parlamento”) indicates multilingual or cross-domain entity recognition capabilities.
- The interface integrates video playback, statistical summarization, and entity mapping — typical of multimedia analysis tools in NLP or digital humanities.

No mathematical operations or directional flows are depicted beyond implicit data processing implied by the UI layout. All textual elements are in English or Italian, consistent with the content shown.

The user has the possibility to explore a general interactive tagcloud of the most frequent entities (Figure 2).

He can also explore an entity-focused report, which can be obtained by searching for a specific entity or choosing one of those shown in the tagcloud. The report includes the occurrences of the entity into the videos and its cross time frequency (Figure 3).

Figure 3. Ent-it-UP timeline

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000003_87cdc2519d45304de5f236f828a6bafedc59321b25994110059c819b1a2d3be0.png)

[Figure Type]: Data Visualization (Entity Frequency Chart)

1. Title: "Italia"
   Subtitle: "Occurrences: 10 | Type: location"
   Legend Categories: None explicitly shown, but the chart represents entity frequency over time.
   Axis Labels:
   - X-axis: Time (implied by the sequence of months from January to December)
   - Y-axis: Values (frequency of occurrences)

2. Numerical Values and Trends:
   - The chart shows a line graph with data points representing the frequency of the entity "Italia" over the course of a year.
   - The frequency starts low in January, increases gradually through the first half of the year, peaks around July-August, and then decreases towards December.
   - Exact numerical values are not provided on the axes, but the trend indicates a peak in mid-year with lower frequencies at the beginning and end of the year.
   - Confidence intervals and specific quantitative trends beyond the visual representation are not available.

Key Takeaways:
- The entity "Italia" has 10 occurrences, classified as a location.
- The frequency of mentions or references to "Italia" varies throughout the year, with a notable increase in the middle months and a decrease towards the end of the year.
- The chart provides a visual representation of how the entity "Italia" is referenced over time, which could be useful for understanding seasonal patterns or trends in data related to this location.

If the user decide to focus his search on transcriptions of videos he can also explore a video-focused report choosing one specific video among those present in the collection. The report includes statistics about the entities composition (percentage of entities recognized in the video transcription that has been identified as people, percentage of entities identified as organization, and so on). This report also provides a tagcloud of those entities found in the video. The user can further choose to narrow down the tagcloud selecting the only category of entities he is interested in (Figure 4).

Figure 4. Ent-it-UP statistics

The user can also explore the transcription in which entities are marked with different colors according to their type (i.e. entities identified as people are colored in orange, entities identified as location are colored in green and so on). Terms with polarity (positive, negative or neutral) are also highlighted (respectively green, red and grey). The user can choose to highlight only entities (all types or just some), only sentiment, or both. Next to the transcription there is a player of the video. If the user wants to listen to the point in which a certain word is spoken he can just click that word in the text and the video will jump to that point (Figure 5).

Figure 5. Ent-it-UP transcription

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000004_4a7fe2b403f83d937b54f4d4851318071085c35b8d9288aef017cffd78c0f707.png)

[Figure Type]: System Interface / Web Application Screenshot

This figure displays a screenshot of a web-based system interface named “OpeNER,” designed for processing and analyzing media content — specifically, a news broadcast from RAI (Italian public broadcaster) dated February 10, 2014, morning session (“RAI_3_(ITA)_2014_02_10_MATTINA”). The interface is structured to present multimodal data: video, transcription, statistics, sentiment analysis, and entity recognition.

---

**Interface Structure and Components:**

1. **Header Navigation Bar:**
   - Brand logo: “OpeNER” with a stylized circular icon.
   - Menu items: “Home”, “Video”, “Info”.

2. **Main Content Tabs (Orange Arrow-Shaped Buttons):**
   - “Videos” → currently active (highlighted).
   - “Transcription”
   - “Statistics”

3. **Title Section:**
   - Large orange text: “RAI_3_(ITA)_2014_02_10_MATTINA” — indicating the source, language (ITA), date, and time segment.

4. **Left Panel — Transcription Text:**
   - Contains Italian-language transcript of the broadcast.
   - Discusses legal proceedings involving piracy, terrorism charges against Marina Latone and Osone, references to Supreme Court rulings, Prosecutor General’s statements, and political reactions (e.g., Enrico Letta, Romano Prodi).
   - Mentions Twitter usage by officials and public discourse around terrorism labeling.
   - Text is dense, paragraph-formatted, with no line breaks or bullet points.

5. **Right Panel — Video Player:**
   - Embedded video player showing a female news anchor (identified as “VALENTINA MARTELLI” via lower-third graphic).
   - Background includes RAI logo and blue graphical elements.
   - Player controls not visible; only static frame shown.

6. **Bottom Right — Sentiment & Entities Panel:**
   - Two labeled boxes:
     - “Sentiment” — empty placeholder (no value displayed).
     - “Entities” — lists detected named entities with checkmarks:
       - Person
       - Place
       - Organization
       - Date
       - Misc
       - Italia
   - Indicates NLP-based entity extraction has been performed on the transcription.

7. **Footer Graphic:**
   - Stylized skyline silhouette in orange/yellow tones, featuring landmarks like Eiffel Tower, Big Ben, London Eye, etc., suggesting international scope or multilingual capability.

---

**Technical Relevance and Functionality:**

- The system appears to be an open-source or research-oriented tool (“OpeNER”) for automated analysis of news broadcasts.
- It integrates:
  - Video playback.
  - Automatic speech-to-text transcription (in Italian).
  - Named Entity Recognition (NER) for categorizing people, places, organizations, dates, etc.
  - Sentiment analysis (though currently unpopulated in this view).
- Designed for academic or journalistic use cases requiring structured extraction of semantic information from unstructured media.
- The interface suggests modular design: users can switch between video, transcription, and statistical views.

---

**Key Takeaways:**

- The system successfully processes and presents multimodal news content with linguistic and semantic annotations.
- Entity recognition identifies key actors (e.g., Valentina Martelli, Enrico Letta, Marina Latone) and contextual markers (Italy, terrorism, Supreme Court).
- The interface supports comparative or longitudinal analysis via tabbed navigation (“Videos”, “Transcription”, “Statistics”).
- No quantitative metrics (e.g., sentiment scores, frequency counts) are displayed in this snapshot — only qualitative entity tags.
- The footer graphic implies potential multilingual support or global applicability, despite current focus on Italian content.

---

**Note:** This is not a chart, plot, or diagram — it is a functional UI screenshot of a text/media analysis platform. No numerical data, axes, legends, or mathematical operations are present. All textual content is in Italian, consistent with the source material.

## 3. Usage case

In this section is presented a usage case in which both data sources are exploited. In the following case, in fact, UGC and video contents are both useful to the user, who can look at the same thing from two different point of view.

Suppose that the end user is interested in investigating what people think about a certain city. For example he wants to know how Paris is perceived by people. He could be interested in knowing what areas or features are the most mentioned and whether people love them or do not. On the other hand, he could be interested in having an overall insight of the city news events.

The user can access Ent-it-UP, search for the keyword Paris using one or the other dataset. In this way, he can get two different kind of information about Paris. In fact, choosing to use the UGC source he would probably get every-day-life information about Paris (what people think). On the other hand, choosing the video source, the user would probably get information about the facts happening in Paris (what news say).

## 4. Conclusions

This paper has presented Ent-it-UP as reference application of the OpeNER project. We have presented how Ent-it-UP monitors Media contents, performing multilingual Named Entity Recognition and Sentiment Analysis on User-Generated Content and video transcriptions. After a short introduction we have described the Ent-it-UP design, identifying the main steps that leads from raw texts to some kind of knowledge. We have reported a usage case in which Ent-it-UP could be used to have an overall insight of a place. However it could be used to discover information also about a certain brand, person, organization and so on.

Ent-it-UP allows the user to focus on other activities rather than spend time analyzing the raw language resources.

## Acknowledgments

This work is part of the OpeNER project which is funded by the European Commission 7 th Framework Programme (FP7), grant agreement no 296451.

## 5. References

[1] Tesconi M., Francesco Ronzano, Salvatore Minutoli, Carlo Aliprandi and Andrea Marchetti: "KAFnotator: a multilingual semantic text annotation tool": Proceedings of the 5th Joint ISO-ACL/SIGSEM Workshop on Interoperable Semantic Annotation, in conjunction with the Second International Conference on Global Interoperability for Language Resources, (ICGL 2010) Hong Kong, January 15-17, 2010.

[2] Wauter Bosma, Piek Vossen, Aitor Soroa, German Rigau, Maurizio Tesconi, Andrea Marchetti, Monica Monachini and Carlo Aliprandi: "KAF: a generic semantic annotation format", Proceedings of the 5th International Conference on Generative Approaches to the Lexicon GL 2009, Pisa, Italy, September 17-19, 2009.

[3] Carlo Aliprandi, Cristina Scudellari, Isabella Gallucci, Nicola Piccinini, Matteo Raffaelli, Arantza del Pozo, Aitor Álvarez, Haritz Arzelus, Renato Cassaca, Tiago Luis, Joao Neto, Carlos Mendes, Sérgio Paulo, Marcio Viveiros, "Automatic Live Subtitling: state of the art, expectations and current trends", NAB Broadcasting Conference, Las Vegas, Nevada, United States, April 2014 (forthcoming).

## EuroLoveMap: Confronting feelings from News

## Jordi Atserias1 , Marieke van Erp2 , Isa Maks2 , German Rigau3 , J. Fernando S´anchez-Rada4

1Yahoo Labs Barcelona, 2VU University Amsterdam, 3The University of Basque Country,

4Universidad Polit´ecnica de Madrid

jordi@yahoo-inc.com, {marieke.van.erp,e.maks}@vu.nl, german.rigau@ehu.es, jfernando@gsi.dit.upm.es

## Abstract

Opinion mining is a natural language analysis task aimed at obtaining the overall sentiment regarding a particular topic. This paper presents a prototype that presents the overall sentiment of a topic based on the geographical distribution of the sources on this topic. The prototype was developed in a single day during the hackathon organised by the OpeNER project in Amsterdam last year. The OpeNER infrastructure was used to process a large set of news articles in four different languages. Using these tools, an overall sentiment analysis was obtained for a set of topics mentioned in the news articles and presented on an interactive worldmap. Keywords: Opinion Mining, Visualisation, Hackathon

## 1. Introduction

Different topics are often presented in news from different perspectives. These perspectives may differ between countries and cultures, and are brought to the fore through different communication outlets. We aim to detect these opinions from news articles from different languages to compare the polarity profiles in different countries with respect to a particular topic. Within NLP research, there is a fair body of work on opinion and sentiment analysis (Pang and Lee, 2008; Liu, 2012). Several toolkits have been developed for the detection of polarity in text, but full multilingual opinion detection which includes the holder of the opinion and the target is still lagging. The OpeNER project plans to deliver an opinion detection tool that is trained on an annotated corpus of political news and aims at a sentence-based detection of opinion expressions with their holders and targets. For this demo, however, we use the rule-based opinion tagger that was available in June 2013.

This paper presents a prototype developed in a single day during the June 2013 hackathon organised by the OpeNER project (Agerri et al., 2013) 1 in Amsterdam. 2 OpeNER aims to detect and disambiguate entity mentions and perform sentiment analysis and opinion detection on the texts for six different languages (Maks et al., 2014). Team NAPOLEON used the OpeNER infrastructure 3 and web services 4 to obtain sentiment analyses for news articles in four different languages which were then aggregated into topics per country and presented visually on a map.

In the remainder of this contribution, we detail our system in Section 2., and present some examples in Section 3. We conclude with future work in Section 4.

## 2. Mining feelings from news using OpeNER

During the hackathon, we processed around 22,000 news articles in four different languages obtained from the RSS service of the European Media Monitor. 5 The content as

1 http://www.opener-project.org

2 http://opener-fp7project.rhcloud.com/

2013/07/18/opener-hackathon-in-amsterdam/

3 http://opener-project.github.io/

4 http://opener.olery.com/

5 http://emm.newsbrief.eu/overview.html

well as some metadata of the newspaper articles was obtained before the hackathon. For this prototype, we decided to focus on English, Spanish, Italian and Dutch. For instance, the topic gay marriage was manually translated to the four languages and news articles relevant to this topic were collected and processed. An overall sentiment score was also obtained per language for each topic. Finally, the aggregated score for every topic-language pair was used for colouring a world map.

During the hackathon, we developed some software modules to process each news article through the OpeNER web services. In the remainder of this section, we detail the different steps in the workflow.

The OpeNER architecture consists of several Natural Language Processing (NLP) components. Each component is configured to take the information it requires to perform a specific analysis. KAF (Bosma et al., 2009) is used as linguistic representation. Each of the NLP processing pipelines is deployed as a Cloud Computing service using Amazon Elastic Computing Cloud 6 (Amazon EC2). Figure 1 presents an overview of the OpeNER components deployed as web services.

At the end of the different natural language processing pipelines, the extracted information is combined to obtain polarity clusters for the different topics selected.

Language Identifier: This component is responsible for detecting the language of an input news article and delivers it to the correct pipeline.

Tokenizer: This component is responsible for tokenising the text on two levels; 1) sentence level and 2) word level. This component is crucial for the rest of NLP components and is the first component in each language processing pipeline.

Part of Speech Tagger: This component is responsible for assigning to each token its morphological label, it also includes the lemmatisation of words. Combining the lemma and morphological label, later modules will consult a sentiment lexicon in order to assign polarity values to the words appearing in the news being processed.

Named Entity Recognition: This module provides Named Entity Recognition (NER) for the six languages covered by OpeNER and tries to recognize four types of named entities: persons, locations, organisations and names of miscellaneous entities that do not belong to the previous three groups.

6 http://aws.amazon.com/ec2

Figure 1: Overview of the components of the OpeNER pipeline

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000005_08809e940babe100ba0de19dafd0349d266dfaf84e6cee67738d9c5e63f5f401.png)

[Figure Type]: System Architecture Diagram

This figure illustrates a modular pipeline for natural language processing (NLP) tasks, structured as a directed acyclic graph with sequential and parallel processing stages. The architecture begins with raw text input and progresses through multiple layers of linguistic analysis, each producing outputs in the KAF (Knowledge Annotation Format) standard, which are then passed to subsequent modules or emitted as final outputs.

**Modules and Data Flows:**

1. **Input Stage:**
   - Input: “Raw text input” (labeled in green) enters the system from the left.

2. **Stage 1: Language Detection**
   - Module: “Language detection”
   - Output: Produces KAF-formatted output, which feeds into the next module.
   - Function: Identifies the language(s) present in the input text.

3. **Stage 2: Tokenization**
   - Module: “Tokenization”
   - Input: Receives KAF output from Language Detection.
   - Output: Produces KAF-formatted tokenized text, passed to Part-of-Speech tagging.
   - Function: Splits text into tokens (words, punctuation, etc.) while preserving linguistic structure.

4. **Stage 3: Part-of-Speech (POS) Tagging**
   - Module: “Part-of-Speech”
   - Input: Receives KAF output from Tokenization.
   - Output: Produces KAF-formatted POS-tagged text, which branches into two parallel paths:
     a) To “NER” (Named Entity Recognition)
     b) To “Sentiment Analysis”

5. **Parallel Processing Branches:**

   a) **Named Entity Recognition (NER)**
      - Module: “NER”
      - Input: Receives KAF output from POS tagging.
      - Outputs (two branches):
        i) To “Coreference” (via KAF)
        ii) To “NED (Linking)” (via KAF)

   b) **Sentiment Analysis**
      - Module: “Sentiment Analysis”
      - Input: Receives KAF output from POS tagging.
      - Output: Feeds into “Opinion Detector” via KAF.

6. **Downstream Modules:**

   a) **Coreference Resolution**
      - Module: “Coreference”
      - Input: Receives KAF output from NER.
      - Output: Emits final KAF output (rightward arrow).
      - Function: Resolves pronoun and noun phrase references to their antecedents.

   b) **NED (Linking)**
      - Module: “NED (Linking)” — likely stands for Named Entity Disambiguation or Linking
      - Input: Receives KAF output from NER.
      - Output: Emits final KAF output (rightward arrow).
      - Function: Links entities to canonical knowledge bases or resolves ambiguities.

   c) **Opinion Detector**
      - Module: “Opinion Detector”
      - Input: Receives KAF output from Sentiment Analysis.
      - Output: Emits final KAF output (rightward arrow).
      - Function: Extracts or classifies opinionated expressions based on sentiment context.

**Key Takeaways:**

- All intermediate and final outputs are formatted in KAF, suggesting interoperability with external NLP tools or systems that consume this annotation format.
- The architecture supports both sequential processing (Language Detection → Tokenization → POS) and parallel branching (POS → NER/Sentiment), enabling efficient multi-task analysis.
- Final outputs from Coreference, NED (Linking), and Opinion Detector are independent end-products, indicating the system can be used for diverse downstream applications such as information extraction, summarization, or opinion mining.
- No mathematical operations or numerical values are depicted; the diagram focuses on structural flow and module dependencies.

The design reflects a scalable, modular NLP pipeline suitable for production environments where standardized annotation formats and task decomposition are critical.

Named Entity Linking: Once the named entities are recognised they can be identified or disambiguated with respect to an existing catalogue. This is required because the "surface form" of a Named Entity can actually refer to several different things in the world. Wikipedia has become the de facto standard as named entity catalogue. In OpeNER the NED component is based on the DBpedia Spotlight 7 which uses the DBpedia 8 as the resource for disambiguation entities.

Sentiment Analysis: The Opinion tagger we used is a rule and dictionary based tagger. It detects positive and negative polarity words (such as 'nice' and 'awful'), as well as intensifiers or weakeners (such as 'very' and 'hardly') and polarity shifters (such as 'not'). In addition, the module includes some simple rules that detect the holders and targets of the opinions related to the positive and negative polarity words.

Finally, the processed news in KAF format are stored and indexed using Solr 9 to easily query and retrieve the news articles about a selected topic. A web service was deployed to obtain json results grouping the scores detected by topic and language. The json results are then presented to the user in a world map.

## 3. Topics on EuroLoveMap

In order to test the prototype we manually selected a small number of topics in English, which were manually translated to Spanish, Italian and Dutch. 10 Table 1 presents the English topics and the corresponding translations in Spanish, Italian and Dutch used in the prototype 11 .

Figure 2 presents a screenshot of the EuroLoveMap demo showing the extracted opinions on "gay marriage".

7 http://github.com/dbpedia-spotlight/ dbpedia-spotlight/wiki

8 http://dbpedia.org

9 https://lucene.apache.org/solr/

10 To scope the prototype, we decided to focus only on four out of the six project languages.

11 The resulting demo can be found at http: //eurolovemap.herokuapp.com/.

## 4. Future Work

As this is only a very first prototype built in a few hours during the previous OpeNER hackathon, there are several different avenues of research as well as engineering issues that spring from it.

To make the prototype more informative and useful for users interested in analysing trending opitions, possible extension to the prototype could be a trend line or the option to look at different snapshots of the EuroLoveMap. This could provide insights into how the opinions on the different topics evolve in different countries.

For selecting the news sources, we currently use language identification, but one preferably uses the publisher information as there may be news sources aimed at expats in languages different from the country's main language. This would not only be more precise, but also give us access to a host of background information about these sources that can be mined in order to obtain more fine-grained information. Different publishers can for example be classified as more left or right leaning. Having this information enables us to present a more fine-grained analysis of the different perspectives within a country. Information about the publisher or authors of the articles could be further mined to create authority and trust profiles using PROV-O(Moreau et al., 2012). Being able to bring up the actual text of the mined articles would make the EuroLoveMap a useful tool to for example communication scientists or anthropologists.

For this prototype, we manually selected the topics and translated them. Ideally, a system picks up on trending topics, for example by plugging into the European Media Monitor or Twitter trends and detecting which topics would be interesting to analyse. To translate these topics automatically one could imagine using DBpedia or a similar resource.

As processing the articles via the NLP pipelines is a timeconsuming process, we are currently working with a static dump of processed articles. Research in for example the NewsReader 12 architecture is underway to optimise NLP pipelines further, but until then the most viable option for updating the demo would be with daily batches that are processed overnight.

12 http://www.newsreader-project.eu

Table 1: Topics and translations

| English                                                                                                                                   | Spanish                                                                                                                                                  | Italian                                                                                                           | Dutch                                                                                                                                            |
|-------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Berlusconi Boston North Korea Obama Putin CIA Snowden Spain United States, US Netherlands Italy Germany Gay marriage, homosexual marriage | Berlusconi Boston Corea del Norte Obama Putin CIA Snowden Espa˜na Estados Unidos, E.E.U.U. Holanda Italia Alemania matrimonio homosexual, matrimonio gay | Berlusconi Boston Corea del Nord Obama Putin CIA Snowden Spagna Stati Uniti Olanda Italia Germania matrimonio gay | Berlusconi Boston Noord-Korea Obama Poetin CIA Snowden Spanje Verenigde Staten van Amerika, VS Nederland, Holland Itali¨e Duitsland homohuwelijk |

Figure 2: Screenshot of the EuroLoveMap demo showing the extracted opinions on "gay marriage"

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000006_33e2a90f67c6b8d8d99f9aa7c2139380e4311622b6b9ce032a66e7733c79c11c.png)

[Data Visualization]: The image displays a web-based interactive map titled "EuroLoveMap," designed to visualize sentiment scores across European countries for specific search terms. The interface includes a navigation bar with tabs labeled "Home," "About," and "Contact." On the left side, a vertical menu lists selectable topics such as "gay marriage" (currently selected), "Berlusconi," "Boston," "Obama," "Putin," "CIA," "Snowden," "North Korea," "Spain," "United States," "Netherlands," "Italy," and "Germany."

The main visualization is a map of Europe where countries are color-coded according to a sentiment scale ranging from -1 (red) to +1 (green). A legend at the bottom of the map confirms this gradient: red represents negative sentiment, yellow represents neutral sentiment, and green represents positive sentiment.

Currently, the term "gay marriage" is selected, and the map shows the following sentiment values for specific countries:
- United Kingdom: Sentiment = 0.19429347826086957 (displayed in a tooltip over the UK, colored light green)
- Netherlands: Colored orange (indicating a value between 0 and 0.5, though exact value not shown)
- Italy: Colored bright yellow (indicating a value near 0)
- Spain: Colored green (indicating a positive sentiment value, likely > 0.5)
- Other countries are either uncolored (no data or neutral) or faintly grayed out.

The tooltip for the United Kingdom provides an exact numerical sentiment score: 0.19429347826086957, which falls within the neutral-to-slightly-positive range on the scale.

Key takeaways:
- The visualization uses a continuous color scale to represent sentiment polarity (-1 to +1).
- Only a subset of countries display visible sentiment values; others are not highlighted.
- The system appears to be built on a searchable database of public sentiment derived from online sources (e.g., social media, news), mapped geographically.
- The precision of the sentiment score suggests underlying computational analysis (e.g., NLP-based sentiment scoring).
- The interface allows users to explore sentiment trends across different topics and regions, making it a tool for comparative social sentiment analysis in Europe.

## Acknowledgements

This research is supported by the European Union's 7th Framework Programme via the OpeNER project (ICT 296541) and the NewsReader Project (ICT-316404).

## 5. References

Agerri, R., Cuadros, M., Gaines, S., and Rigau, G. (2013). Opener: open polarity enhanced named entity recognition. Sociedad Espa˜nola para el Procesamiento del Lenguaje Natural (SEPLN'2013).

Bosma, Wauter, Vossen, Piek, Soroa, Aitor, Rigau, German, Tesconi, Maurizio, Marchetti, Andrea, Monachini, Monica, and Aliprandi, Carlo. (2009). Kaf: a generic semantic annotation format. In Proceedings of the GL2009 Workshop on Semantic Annotation.

Liu, Bing. (2012). Sentiment analysis and opinion mining. Synthesis Lectures on Human Language Technologies, 5(1):1-167.

Maks, Isa, Izquierdo, Ruben, Frontini, Francesca, Azpeitia, Andoni, Agerri, Rodrigo, and Vossen, Piek. (2014). Generating polarity lexicons with wordnet propagation in 5 languages. In In Proceedings of the 9th International Conference on Language Resources and Evaluation (LREC 2014), Reykjavik, Iceland, May.

Moreau, Luc, Missier, Paolo, Belhajjame, Khalid, B'Far, Reza, Cheney, James, Coppens, Sam, Cresswell, Stephen, Gil, Yolanda, Groth, Paul, Klyne, Graham, Lebo, Timothy, McCusker, Jim, Miles, Simon, Myers, James, Sahoo, Satya, and Tilmes, Curt. (2012). PROVDM: The PROV Data Model. Technical report.

Pang, Bo and Lee, Lilian. (2008). Opinion mining and sentiment analysis. Foundations and Trends in Information Retrieval, 2(1-2).

## Improving reading comprehension for hearing-impared students using Natural Language Processing

## E. Saquete, S. V´azquez

University of Alicante

University of Alicante stela@dlsi.ua.es, svazquez@dlsi.ua.es

## Abstract

The main objective of this paper is developing a system, known as SimplexEduReading, capable of transforming educational texts in Spanish into very easy reading texts by using Natural Language Processing (NLP). This system is mainly oriented to support people with problems in reading comprehension, for instance, deaf people. The process of simplification and enrichment of texts consists of the automatically detection of linguistic features of input texts and: a) the reduction and removal of obstacles, but preserving in all cases the original meaning of the text, and b) the enrichment of texts using different open tools. To achieve our aim, at this point different NLP tools will be used: 1) OpeNER in order to detect name entities. Once detected, our system will provide extra information about them, for example, related images, information from Wikipedia or synonyms; 2) TERSEO in order to detect and resolve temporal expressions giving also a chronological timeline of the events; and 3) Wiktionary in order to clarify complex words. As further work Wordnet Domains will be used in order to detect the main domains of the text and therefore providing a context of the text to the reader.

Keywords: human language technologies, natural language processing, Name Entity Recognizer

## 1. Introduction

Reading comprehension, according to the PISA 2000 report, is defined as "the ability to understand, using and thinking about information from written texts, with the aim of achieving personal goals, developing the knowledge and the personal potential, and taking efficient part in the society.". For this reason, the reading comprehension has currently become one of the main important research issues in the psychology and education field. Previously research works have determined that the skills and conditions required to a properly reading comprehension are many and very complex. Moreover, the problem of reading comprehension becomes even higher for deaf people.

The main objective of this paper is developing a system (SimplexEduReading) capable of transforming educational texts in Spanish into very easy reading texts by using different Natural Language Processing (NLP) techniques. More specifically, in this paper we are integrating OpeNER 1 web services in order to determine the Name Entities of the text in Spanish.

## 2. Previous work

As published by the PISA report in 2006, the barely ability in reading comprehension is an increasing problem in this society, and it is higher for hearing impared people. This problem has been studied during years, not only from a lexical perspective, but also from a syntactic one (King and Quigley, 1985) (Berent, 1996) (LaSasso and Davey, 1987) (Paul and Gustafson, 1991). Previous studies have detected the following linguistic barriers that hearing impaired people find in reading comprehension:

1. Ambiguity problems: There are a lot of words that can have multiple meanings, and have a different sense depending on the context in which they appear. All of

1 http://opener.olery.com

- these polysemic words can lead to multiple problems for reading comprehension;
2. Limited vocabulary: This type of readers focuses fundamentally on common words, using very specific nouns and familiar verbs. Most of the times they have problems recognizing name entities and contextualizing them;
3. Complex sentences: Difficulties in the interpretation of complex syntactic structures, that are different from the basic syntactic structures like noun-verb-noun and subject-verb-object. Therefore, more complex structures like transitive active sentences, passive sentences or subordination increase the problem in reading comprehension;
4. Temporal reasoning: Difficulties in locating events in the temporal timeline: normally a text has different temporal points, and goes temporally backward and forward, implying temporal signals and temporal expressions interpretation for a full comprehension.

Previous works are focused in English problems with reading comprehension, and only some of them are focused in Spanish, not only at a lexical level (Mies, 1992), but also at a syntactic level (Stockseth, 2002). Besides, there are also some works in the educational field (Alegr´ıa and Leybaert, 1985) (Asensio and Carretero, 1989) (Mora, 1989). Within the Natural Language Processing research area, there are several works related to the extraction of sign languages from written and spoken texts with automatic and semiautomatic approaches (Parton, 2005) (Wu et al., 2004) (Duchnowsku et al., 2000). Furthermore, we want to stand out the MAS project (Manch´on, 2001), which aim is to check the effects of using a multimedia tool to improve the reading comprehension using sign languages.

## 3. Architecture of the system

The transformation perform by SimplexEduReading system implies:

- the automatic detection of specific linguistic features of the input texts that may interfere in the reading comprehension together with the automatic decrease and/or removal of these barriers, taking into account that the original meaning of the text has to be preserved
- the enrichment of these texts using resources like Simple Wikipedia 2 , Wiktionary 3 or Google Images 4 .

Natural Language Processing techniques will be applied to locate and eliminate these barriers, transforming them into much simpler elements or enriching the elements with additional simple information, thus facilitating the reading comprehension process. Such language barriers are derived from complex structures, ambiguity in terms, lack of context and problems with timeline, so the tool would generate supporting material by means of images, definitions of proper nouns extracted from online encyclopedias, timelines and resolution of temporal expressions to concrete dates and setting the context and topics of the original texts. The system integrates different NLP tools and open resources in order to transform the texts into simpler ones and enrich them with additional information. We distinguish in the system three main parts:

- The lexical transformations, that include: 1) the recognition of Name Entities and the enrichment of them using Wikipedia and images, and 2) the detection of complex words whose definition will be provided.
- The syntactic transformations, that affected the transformation of complex syntactic structures to simpler ones.
- The semantic transformations, that include: 1) the temporal expressions recognition and resolution, and the graphical timeline representation, and 2) the detection of the context and main topics of the text.

Each implemented module will be shown in depth in next subsections. At this moment, the prototype system has been developed for Spanish. The interface is very simple (Figure 1). The user can upload a document and the system requires that the date of the input document is indicated in order to resolve the temporal expressions appearing in the text.

The modules that are part of the transformation of the text at this moment are:

1. Name Entity Recognition and Enrichment: The system is able to recognize this type of entities using OpeNER web services, providing the definition of the entity from an online encyclopaedia and a set of images related to the entity.

2 http://simple.wikipedia.org

3 http://es.wiktionary.org

4 http://images.google.es

Figure 1: Tool Interface

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000007_ed09fad5dd88cdbc80ed2684228e9eecceb3f9118e72610f29910b8c0034a212.png)

2. Temporal Expressions Recognition and Resolution: The system, by means of TERSEO system, is able to recognize temporal entities and provide the exact date or period of dates that the expression is referring to.
3. Complex Words Recognition and Resolution: At this point, words are not marked as complex, but the user can get an online definition for all the words in the text if required.

These modules are explained in depth in following subsections.

## 3.1. Name Entity Recognition and Enrichment

In order to recognize and resolve Name Entities in the text, the web services provided by the OpeNER project 5 have been used. OpeNER is a project funded by the European Commission under the FP7 (7th Framework Program). Its acronym stands for Open Polarity Enhanced Name Entity Recognition. It is a two year duration project which officially started at July 2012, and finishes at July 2014. In OpeNER are collaborating partners from Italy, Holland and Spain.

OpeNER's main goal is to provide a set of ready to use tools to perform some natural language processing tasks, free and easy to adapt for SMEs to integrate them in their workflow. The OpeNER web services are available at http://opener.olery.com/. Specifically, in this system we have used three of them: a) the tokenizer 6 ; b) the POS-tagger 7 ; and c)the name entity recognizer 8 .

Once the Name Entities are recognized, the system will mark them in blue colour font and it will allow the user to click them, if he or she wants to obtain additional information related to the Named Entity. For instance, Figure 2 shows an example of a text, where the Named Entities "Max Weber" and "Europa" are recognized.

As shown in Figure 2, by clicking the entity, the system opens a pop-up window, where the entity is explained. This information is automatically obtained from Wikipedia 9 . By clicking the button next to the entity, another pop-up window appears with a set of images related to the entity and automatically extracted from Google Images 10 .

5 http://www.opener-project.org/

6 http://opener.olery.com/tokenizer

7 http://opener.olery.com/pos-tagger

8 http://opener.olery.com/ner

Figure 2: NE in the tool

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000008_da8bbaba1c975c166cc1ff95fe111805316394b41860a64508638df7531c5db7.png)

[Figure Type]: The image displays three distinct visual elements arranged horizontally: (1) a screenshot of a webpage from the “Departamento de Lenguajes y Sistemas Informáticos” (Department of Languages and Information Systems), containing a paragraph of text in Spanish discussing Max Weber’s theories on rationality, capitalism, and the Protestant ethic; (2) a screenshot of the Wikipedia page for “Max Weber,” showing his portrait, biographical data (full name: Maximilian Carl Emil Weber, dates: April 21, 1864 – June 14, 1920), and a brief description of his roles as economist, jurist, historian, political scientist, and sociologist; and (3) a screenshot of a Google Images search results page for “Max Weber,” displaying multiple black-and-white portraits of him from different angles and periods.

Key takeaways:
- The top section presents an academic or educational context, likely from a university course or research material, referencing Max Weber’s sociological concepts such as disenchantment of the world, rationalization, and the role of Protestant ethics in the development of capitalism.
- The middle and bottom sections serve as digital encyclopedic and visual references to Max Weber, confirming his identity and providing contextual imagery consistent with historical portraiture of early 20th-century German intellectuals.
- All textual content is in Spanish, indicating the source material is intended for a Spanish-speaking audience or institution.
- No quantitative data, charts, plots, or system diagrams are present — this is a composite figure composed of web interface screenshots used to illustrate biographical and theoretical information about Max Weber within an academic setting.

## 3.2. Temporal Expressions Recognition and Resolution

Temporal entities in the text are automatically recognized and resolved using a tool called TERSEO (Saquete et al., 2005). TERSEO system, whose architecture is shown in Figure 3 is a tool that performs the recognition and resolution of temporal expression in texts using a knowledge database that was manually created for Spanish and it was automatically extended to other languages like English and Italian.

Figure 3: TERSEO system architecture

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000009_2e18950a98e5b526a3f22c40be38e38d1d2724068eb3ede53abb8bdeec570a87.png)

[Figure Type]: System Architecture Diagram

This figure illustrates a modular, iterative system architecture for processing textual documents to extract and order temporal events. The diagram is structured as a vertical pipeline with feedback loops, indicating an iterative refinement process.

**Modules and Components:**
1. **Documental DataBase** (top cylinder): Serves as the primary input source, storing raw textual documents.
2. **TEXT** (arrow label): Represents the output from the Documental DataBase, feeding into the next stage.
3. **POS TAGGER** (rectangle): Performs part-of-speech tagging on the input text, providing lexical and morphological information.
4. **Temporal Expression Grammar** (left cylinder): Provides grammatical rules or patterns for recognizing temporal expressions; feeds into the PARSER.
5. **PARSER** (rectangle): Uses the POS Tagger’s output and the Temporal Expression Grammar to identify and parse temporal expressions within the text.
6. **TEMPORAL EXPRESSION COREFERENCE RESOLUTION** (rectangle): Resolves references between multiple temporal expressions (e.g., “yesterday” referring to a previously mentioned date).
7. **DATE ESTIMATION** (rectangle): Estimates specific calendar dates based on contextual clues; receives input from the Dictionary.
8. **Dictionary** (bottom-right cylinder): Contains lexical resources (e.g., month names, day names, relative time units) used by DATE ESTIMATION.
9. **EVENT ORDERING** (rectangle): Orders the resolved temporal expressions into a coherent chronological sequence.
10. **T.E. TAGS** (arrow label): Output from COREFERENCE RESOLUTION, representing tagged temporal expressions passed to EVENT ORDERING.
11. **ORDERED TEXT** (bottom-left label): Final output of the system — the original text with temporally ordered events annotated or restructured.
12. **Feedback Loop**: An arrow returns from ORDERED TEXT back to the Documental DataBase, suggesting that processed or enriched documents are stored or re-ingested for further cycles or updates.

**Data Flows and Directionality:**
- Primary flow: Top-to-bottom through the pipeline: Documental DataBase → TEXT → POS TAGGER → PARSER → TEMPORAL EXPRESSION COREFERENCE RESOLUTION → EVENT ORDERING → ORDERED TEXT.
- Side inputs:
  - Temporal Expression Grammar → PARSER
  - Dictionary → DATE ESTIMATION → TEMPORAL EXPRESSION COREFERENCE RESOLUTION
- Feedback loop: ORDERED TEXT → Documental DataBase (indicating iteration or storage of processed results).

**Key Takeaways:**
- The system integrates linguistic analysis (POS tagging, parsing), domain-specific knowledge (Temporal Expression Grammar, Dictionary), and reasoning (coreference resolution, date estimation) to produce chronologically ordered text.
- The architecture supports iterative processing via the feedback loop, implying potential for reprocessing or updating the database with refined outputs.
- All components are clearly labeled with functional roles, and data dependencies are explicitly shown via directional arrows.
- No numerical values or quantitative metrics are present — this is purely a qualitative structural representation.

The diagram reflects a typical NLP pipeline for temporal reasoning, likely part of a larger system for event extraction, timeline construction, or historical text analysis.

Given an input text, the system analyzes the text with a Postagger. A Postagger is a tagging program whose labels indicate a word's part of speech. With this information and a temporal expression grammar is able to recognize temporal expressions. After that, the expressions are resolved using the information stored in a resolution rule database. Finally, using the specific dates and periods obtained, the events are ordered in a timeline sequence. Our proposed system integrates TERSEO, indicating in a red colour link when a temporal expression appears in the text. If the user clicks on the expression, a pop-up window appears with the exact date or period of dates that the expression is referring to.

9 http://es.wikipedia.org

10 http://images.google.es

Figure 4: Temporal expressions in the tool

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000010_223bd538da796c89aa6b99be6635402061924069f780119cc08777703e10e925.png)

For instance, as shown in the example depicted in Figure 4, the temporal expression "1984" is found by calling to TERSEO system. By clicking in the temporal expression,a pop-up window is obtained with the exact date or period of dates the expression is referring to.

## 3.3. Complex Words Recognition and Resolution

At this moment, due to the fact that complex words are not being detected, all the words in the text could be clicked in order to obtain a definition from an online dictionary. In our system, we used Wiktionary.org 11 . This tool is a collaborative project to produce a free-content multilingual dictionary. It aims to describe all words of all languages using definitions and descriptions. The information is presented following the same procedure as for the other types of entities (pop-up window).

In the example shown in Figure 5 the word "Carisma" (Charisma) has been clicked and the dictionary was automatically invoked, presenting the different definitions of the word.

## 4. Conclusions

Therefore, the main objective of this paper is designing and developing a system, called SimplexEduReading, that is able to transform Spanish Educational texts into texts that are easier to understand for hearing impaired people and enrich them with extra information and context. Different Natural Language Processing tools and techniques are used to detect the potential linguistic barriers. As mentioned before, such language barriers are derived from complex structures, ambiguity in terms, lack of context and problems with timeline, so the system would simplify complex text and generate supporting material by means of images, definitions of proper nouns extracted from online encyclopaedias, timelines and resolution of temporal expressions to concrete dates, definitions of common names with online dictionaries, or the main topics of the original text.

11 http://es.wiktionary.org/

Figure 5: Common entities in the tool

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000011_dab6e05f3abd2cea63f76e37283349c82dd4a52d846cfbfdd6531fc3ea5e19c0.png)

[Photograph]: The image displays a computer screen with two overlapping web browser windows, both running on what appears to be an older version of Windows (likely Windows XP or early Vista), as indicated by the taskbar at the bottom and window styling. The primary focus is on the right-hand browser window, which shows the Spanish Wikipedia page for the term “carisma” (charisma). The page includes:

- A search bar at the top with “Español” selected.
- The heading “carisma” in bold blue hyperlink style.
- Pronunciation guide: [kaˈɾisma] (AF).
- Etymology section: derived from Latin *charisma*, itself from Greek *χάρισμα* (*charisma*, “gift”), meaning “grace” or “favor.”
- Grammatical classification: “Sustantivo masculino” (masculine noun).
- Three numbered definitions:
  1. General definition: “Capacidad de suscitar admiración o entusiasmo en las personas que rodean a un individuo.” (Capacity to evoke admiration or enthusiasm in people surrounding an individual.)
  2. Religious context: “Don divino concedido a algunas personas o grupos de personas.” (Divine gift granted to some individuals or groups.)
  3. Sociological context: “Capacidad de ejercer autoridad en base a la creencia de los seguidores en las capacidades especiales de sanidad, carisma o excepcionalidad de una persona.” (Capacity to exercise authority based on followers’ belief in the special healing, charismatic, or exceptional abilities of a person.)

The left browser window is partially obscured but shows a text-heavy page, possibly an academic article or essay, discussing concepts like “racionalidad,” “capitalismo,” “ciencia,” and referencing “Alvin Toffler.” It also contains a “VOLVER” (Return) button and navigation elements typical of early 2000s web design.

The taskbar at the bottom shows icons for Internet Explorer, Outlook Express, Windows Media Player, Word, PowerPoint, and other applications, confirming the OS era. The system clock in the bottom-right corner reads “26.11 18:50:03,” indicating November 26th at 6:50 PM.

Technical relevance: This photograph captures a historical snapshot of digital information access circa mid-2000s, illustrating how users interacted with multilingual encyclopedic resources (Wikipedia) and academic texts simultaneously. The presence of Spanish-language content alongside English interface elements (e.g., browser tabs, toolbars) reflects the globalizing nature of early internet culture. The visual also serves as evidence of pre-modern web UI design — characterized by low-resolution graphics, minimal CSS, and reliance on frames or sidebars — contrasting sharply with contemporary responsive, mobile-first interfaces.

Key takeaways:
- Demonstrates early 2000s computing environment and user behavior.
- Highlights the role of Wikipedia as a primary source for linguistic and conceptual definitions.
- Illustrates cross-lingual digital literacy (Spanish content accessed via English-dominant interface).
- Provides contextual artifact for studying evolution of web design and information retrieval systems.

The existing technological tools in this field are mainly oriented to help reading comprehension using the sign language. However, our proposal, aims at helping users by simplifying and enriching the text, preserving also its meaning. In this manner, not only the lexical comprehension is facilitated, but also the syntactic and semantic comprehension of the text. At this moment, the system is able to provide the following supporting material by a given input educational text:1) For temporal entities: The system, by means of TERSEO system, is able to recognize temporal entities and provides the exact date or period of dates that the expression refers to; 2) For Named Entities or Proper Nouns: The system, by means of OpeNER web services, is able to recognize this type of entities, providing the definition of the entity from an online encyclopaedia and a set of images related to the entity; and 3) For all the common entities in the text, due to the fact that some of them could be difficult to understand, the system allows the user to directly obtain a definition from an online dictionary.

As further work, the system is able to detect the context of the text by means of Wordnet and Wordnet Domains. Besides, complex syntactic structures would be divided into simpler ones. It is important to emphasize that this type of tool is very helpful and appropriate in the educational area, especially for deaf students or people who are learning new languages. Nowadays, teachers and professionals are helping these people by manually performing this simplification task in order to make easier the reading comprehension for these students.

## 5. Acknowledgements

This paper has been supported by the University of Alicante with the project GRE1121 and by the Spanish government, Ministerio de Econom´ıa y Competitividad con n´umero de referencia TIN201231224.

## 6. References

Alegr´ıa, J. and Leybaert, J. (1985). Adquisici´on de la lectura en el ni˜no sordo: un enfoque psicoling¨u´ıstico. Investigaci´on y Logopedia.

Asensio, M. and Carretero, M. (1989). La lectura en los ni˜nos sordos. Cuadernos de pedagog´ıa, 174.

Berent, G. (1996). The acquisition of English Syntax by Deaf Learners. Handbook of Second Language Acquisition, pages 469-506.

Duchnowsku, P., Lum, D., Krause, J., Sexton, M., Bratakos, M., and Braida, L. (2000). Development of speechreading supplements based on automatic speech recognition. IEEE Trans Biomed Eng., 47(4):487-496.

King, C. and Quigley, S. (1985). Reading and Deafness. Collegue Hill Press.

LaSasso, C. and Davey, B. (1987). The relationship between lexical knowledge and reading comprehension for prelingually, profoundly hearing impaired students. The Volta Review, 89:211-220.

Manch´on, A. F. (2001). La comprensi´on lectora en personas sordas adultas y el acceso a la Universidad. ISAAC 2001: Odisea de la Comunicaci´on. Segundas Jornadas sobre comunicaci´on Aumentativa y Alternativa.

Mies, B. (1992). El l´exico en la comprensi´on lectora: Estudio de un grupo de alumnos sordos adolescentes. Rev. Logop., Fon., Audiol., XII.

Mora, J. A. F. (1989). La lectura en el corriculum escolar del ni˜no sordo. Rev. Logop Fon Audiol, IX.

Parton, B. (2005). Sign language recognition and translation: a multidisciplined approach from the field of the artificial intelligence. J. Deaf Stud Deaf Educ.

Paul, P. and Gustafson, G. (1991). Hearing-impaired students' comprenhension of hig-frequency multi-meaning words. Remedial and special education, 12:52-62.

Saquete, E., Mu˜noz-Guillena, R., and Mart´ınez-Barco, P. (2005). Event ordering using TERSEO system. Data and knowledge Engineering Journal, 58.

Stockseth, D. R. (2002). Comprensi´on de la sintaxis espa˜nola por lectores sordos chilenos. Revista Signos, 35.

Wu, C., Chiu, Y., and Guo, C. (2004). Text generation from Taiwanese Sign Language using PST-based language model for augmentative communication. IEEE Trans Neural Syst. Rehabil Eng., 12(4).

!

## !"#$%&amp;'(#)*+'!"#,'-*./0123'%,4/,5#('$/)#('%,2123'&amp;#5*6,121*,'

!

"#$%&amp;!'(&amp;)*(+,(-.%/0!1%2$/3!45(6&amp;%/0!7382!'(#23/!! 9#)%:$3);+&lt;=&gt;!&amp;3/3(&amp;);!)32$&amp;3! 1#?3.3$3@#!AB0!7(2!73-(/$#(20!7C(#2! D(@(&amp;)#(C0!:)5(6&amp;%/0/@(#23/EFG#)%:$3);H%&amp;@!

## 78920/52'

NC3OKI! #/! (! C&amp;%P3)$! Q52636! -R! $;3! K5&amp;%C3(2! 4%::#//#%2! 5263&amp;! $;3! B$;! S&amp;(:3T%&amp;?! ,&amp;%@&amp;(::3H! &lt;$/! ()&amp;%2R:! :3(2/! NC32!,%.(&amp;#$R!K2;(2)36!O(:36!K2$#$R!I3)%@2#$#%2H!NC3OKI!:(#2!@%(.!#/!$%!C&amp;%G#63!(!/3$!%Q!%C32!(26!&amp;3(6R!$%!5/3!$%%./! $%!C3&amp;Q%&amp;:!/%:3!OU,!$(/?/!#2!/#V!.(2@5(@3/W!K2@.#/;0!7C(2#/;0!&lt;$(.#(20!X5$);0!'3&amp;:(2!(26!S&amp;32);H!&lt;2!%&amp;63&amp;!$%!6#/C.(R! $;3/3!NC3OKI!(2(.R/#/!%5$C5$!#2!(!Q%&amp;:($!/5#$(-.3!Q%&amp;!(!2%2+3VC3&amp;$!;5:(2!&amp;3(63&amp;!T3!;(G3!63G3.%C36!(!Y3-!(CC.#)($#%2! $%!6#/C.(R!$;#/!)%2$32$!#2!6#QQ3&amp;32$!T(R/H!Z;#/!Y3-!(CC.#)($#%2!/;%5.6!/3&amp;G3!(/!(!63:%2/$&amp;($#%2!%Q!/%:3!%Q!$;3!NC3OKI! :%65.3/!)(C(-#.#$#3/H!

!

:#3;*0(9+'XK1N0!NC3OKI0!2(:36!32$#$R!&amp;3)%@2#$#%20!2(:36!32$#$R!.#2?#2@0!/32$#:32$!(2(.R/#/!

!

!

## &lt;='&gt;,20*(?521*,'

NC3OKI [ ! #/! (! C&amp;%P3)$! Q52636! -R! $;3! K5&amp;%C3(2! 4%::#//#%2!5263&amp;!$;3!S,B!\B$;!S&amp;(:3T%&amp;?!,&amp;%@&amp;(::30! C&amp;%P3)$! &amp;3Q3&amp;32)3W! ]^\_&gt;A[`H! &lt;$/! ()&amp;%2R:! :3(2/! NC32! ,%.(&amp;#$R!K2;(2)36!O(:36!K2$#$R!I3)%@2#$#%2H!&lt;$!#/!(!$T%! R3(&amp;!65&amp;($#%2!C&amp;%P3)$!T;#);!%QQ#)#(..R!/$(&amp;$36!($!a5.R!]b[]0! (26! Q#2#/;3/! ($! a5.R! ]b[&gt;H! &lt;2! NC3OKI! (&amp;3! )%..(-%&amp;($#2@! /#V! C(&amp;$23&amp;/c! $T%! Q&amp;%:! &lt;$(.R0! $T%! Q&amp;%:! L%..(26! (26! $T%! Q&amp;%:!7C(#2H!

NC3OKI!:(#2!@%(.!#/!$%!C&amp;%G#63!(!/3$!%Q!%C32!(26!&amp;3(6R! $%!5/3!$%%./!$%!C3&amp;Q%&amp;:!/%:3!OU,!$(/?/!#2!/#V!.(2@5(@3/! \K2@.#/;0! 7C(2#/;0! &lt;$(.#(20! X5$);0! '3&amp;:(2! (26! S&amp;32);`0! Q&amp;33!(26!3(/R!$%!(6(C$!Q%&amp;!71K/!$%!#2$3@&amp;($3!$;3:!#2!$;3#&amp;! T%&amp;?Q.%TH! 7%:3! %Q! $;3/3! OU,! $(/?! (&amp;3! O(:36! K2$#$R! I3)%@2#$#%2! (26! 4.(//#Q#)($#%20! O(:36! K2$#$R! U#2?#2@! (26!732$#:32$!"2(.R/#/H!

Z;3!NC3OKI!C&amp;%P3)$!(2(.R/#/!$%%./!C&amp;%65)3!$;3#&amp;!%5$C5$! #2! J1U! Q%..%T#2@! $;3! ="S ] ! Q%&amp;:($0! ()&amp;%2R:! %Q! =2%T.36@3!"22%$($#%2!S&amp;(:3T%&amp;?!\d%/:(0!3$!(.H0!]bb^`H! Z;3! ="S! 6%)5:32$/! @323&amp;($36! -R! $;3! NC3OKI! OU,! :%65.3/! (&amp;3! G3&amp;R! &amp;#);! (26! )%:C.3V! J1U! Q#.3/H! N-G#%5/.R0! $;#/! :(?3/! 6#QQ#)5.$! Q%&amp;! (! ;5:(2! &amp;3(63&amp;! $%! #2$3&amp;C&amp;3$! $;3! &amp;3/5.$/! -R! &amp;3(6#2@! $;3! ="S! 6%)5:32$! T#$;%5$!(2R!Q5&amp;$;3&amp;!C%/$+C&amp;%)3//#2@H!

&lt;2! %&amp;63&amp;! $%! 6#/C.(R! $;3/3! ="S! 6%)5:32$/! #2! (! Q%&amp;:($! /5#$(-.3! Q%&amp;! (! 2%2+3VC3&amp;$! ;5:(2! &amp;3(63&amp;! T3! ;(G3! 63G3.%C36! (! Y3-! (CC.#)($#%2! )(C(-.3! %Q! 6#/C.(R#2@! $;3! )%2$32$!%Q!(!="S!6%)5:32$!#2!6#QQ3&amp;32$!T(R/H!Z;#/!Y3-! (CC.#)($#%2! /;%5.6! /3&amp;G3! (/! (! 63:%2/$&amp;($#%2! %Q! /%:3! %Q! $;3! NC3OKI! :%65.3/! )(C(-#.#$#3/! (26! $%! 3VC.%&amp;3! $;3! &amp;3/5.$/!/$%&amp;36!#2!="S!Q%&amp;:($H!

!

!

!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

[ !;$$CWeeTTTH%C323&amp;+C&amp;%P3)$H%&amp;@e!

] !;$$C/Wee@#$;5-H)%:e%C323&amp;+C&amp;%P3)$e?(QeT#?#e="S+/$&amp;5)$5&amp;3+ %G3&amp;G#3T!

'3&amp;:(2!I#@(5! &lt;J"!'&amp;%5C! K5/?(.!L3&amp;&amp;#?%!M2#-3&amp;$/#$($3(0!! 7(2!73-(/$#(20!7C(#2! D@3&amp;:(2H&amp;#@(5EF3;5H3/!

!

## @='A19?/.1B/21*,'*C':7D'(*5?)#,29'

="S!6%)5:32$/!@323&amp;($36!-R!NC3OKI!(2(.R/#/!:%65.3/! (&amp;3!J1U!Q#.3/!T#$;!(!)%:C.3V!/$&amp;5)$5&amp;3H!="S!6%)5:32$/! (&amp;3!/$&amp;5)$5&amp;36!#2!6#QQ3&amp;32$!.(R3&amp;/0!3();!%23!)%&amp;&amp;3/C%26#2@! $%!(!6#QQ3&amp;32$!OU,!$(/?!\3H@H!fZ3V$f!.(R3&amp;!Q%&amp;!$%?32!&amp;3.($36! #2Q%&amp;:($#%20!fZ3&amp;:/f!.(R3&amp;!Q%&amp;!f$3&amp;:f!&amp;3.($36!#2Q%&amp;:($#%2! .#?3!,(&amp;$+%Q+7C33);0!.3::(!(26!C%.(&amp;#$R0!fK2$#$#3/f!.(R3&amp;! Q%&amp;!O(:36!K2$#$R!I3)%@2#$#%20!3$)H`H!&lt;2!$;#/!Q%&amp;:($!$;3R! (&amp;3!6#QQ#)5.$!$%!&amp;3(6!(26!#2$3&amp;C&amp;3$!-R!(!;5:(2!&amp;3(63&amp;H!

'

!

":%2@!%$;3&amp;!#2Q%&amp;:($#%2!)%2$(#236!#2!(!="S!6%)5:32$0! $;3&amp;3!(&amp;3!/%:3!(/C3)$/!$;($!/;%5.6!-3!6#/C.(R36!#2!(!T(R! /5#$(-.3!Q%&amp;!(!;5:(2H!Z;3/3!(/C3)$/!(&amp;3W!

```python
for NameId, Entity, Recognition, etc. in This format they
            are difficult to read and interpret by a human reader.

    dy
        [...]
        <text>
            <wf wid="w1"  sent="1" para="1" offset="0"
                  length="3">The</wf>
            <wf wid="w2"  sent="1" para="1" offSet="4"
                  length="4">city</wf>
            </text>
            <terms>
                <!--The-->
            of
                    pos="D" morphofeat="DT">
                        <span>
                            <target id="w1" />
                        </span>
            </term>
            <!--city-->
            <term tid="t2" type="open" lemma="city"
                      pos="N" morphofeat="NN">
                        <span>
                            <target id="w2" />
                        </span>
            </term>
            </terms>
            [...]
```

S#@5&amp;3![H!"!/2#CC3$!%Q!(!="S!6%)5:32$!

!"#"$#"%&amp; '()"%&amp; *+#,#,"-.! "#$"%&amp;! '! ()*! %+,-.&amp;#/! /0&amp;! %&amp;/&amp;,/&amp;%!#'.&amp;%!&amp;#/"/"&amp;$!'1&amp;!$/+1&amp;%!"#!/0&amp;"1!+2#!3'4&amp;15!2"/0! '!6+"#/&amp;1!/+!/0&amp;!$6'#!+7!/&amp;1.$!/0'/!0+3%!/0&amp;!.&amp;#/"+#!"#!/0&amp;! /&amp;8/9!)/!/0&amp;!$'.&amp;!/".&amp;5!&amp;',0!+7!/0&amp;$&amp;!/&amp;1.$!6+"#/!/+!/0&amp;"1! 1&amp;$6&amp;,/":&amp;!/+;&amp;#!&lt;=27=!&amp;3&amp;.&amp;#/!"#!/0&amp;!=/&amp;8/=!3'4&amp;1&gt;!"#!/0&amp;! ()*! %+,-.&amp;#/9! ?+! :"$-'3"@&amp;! /0"$! "#7+1.'/"+#! /0&amp;! /&amp;8/! .-$/! A&amp;! 1&amp;,+#$/1-,/&amp;%! 71+.! /0&amp;$&amp;! /+;&amp;#$! '%%"#B! '#! '661+61"'/&amp;%!.'1;-6!/+!/0&amp;!/+;&amp;#$!/0'/!'1&amp;!"#$"%&amp;!'!#'.&amp;%! &amp;#/"/4!$6'#9!?0"$!.'1;-6!$0+-3%!'33+2!%"$63'4"#B!/0&amp;!/&amp;8/! "#!'!C&amp;A!A1+2$&amp;1!2"/0!/0&amp;!2+1%$!A&amp;3+#B"#B!/+!'!#'.&amp;%! &amp;#/"/4! 0"B03"B0/&amp;%! &lt;7+1! &amp;8'.63&amp;5! 1&amp;#%&amp;1"#B! /0&amp;.! 2"/0! '! %"77&amp;1&amp;#/! ,+3+1&gt;! +1! /+! &amp;#1",0! /0&amp;! 2+1%$! '%%"#B! '#! 046&amp;13"#;!+1!'!/++3/"69!

!

'()"%&amp; "+#,#/&amp; #/0"-.! ()*! '3$+! ,+#/'"#$! "#7+1.'/"+#! 'A+-/! /0&amp;! /46&amp;! +7! %&amp;/&amp;,/&amp;%! &amp;#/"/"&amp;$! &lt;&amp;9B9! 6&amp;1$+#5! +1B'#"@'/"+#5! 3+,'/"+#&gt;9! ?0"$! "#7+1.'/"+#! ,'#! A&amp;! -$&amp;%! /+! %"$63'4!/0&amp;!%"77&amp;1&amp;#/!&amp;#/"/4!/46&amp;$!0"B03"B0/&amp;%!"#!%"77&amp;1&amp;#/! 2'4$!&lt;7+1!&amp;8'.63&amp;5!'!,+3+1!,+%&amp;!7+1!&amp;',0!&amp;#/"/4!/46&amp;&gt;9!

!

&amp;

1,+2"%&amp;"+#,#,"-.!"7!'!#'.&amp;%!&amp;#/"/4!"$!%"$'.A"B-'/&amp;%!'#%! 3"#;&amp;%! /+! '#! &amp;8/&amp;1#'3! ;#+23&amp;%B&amp;EA'$&amp;! &lt;&amp;9B9! /+! FG6&amp;%"'&gt;! ()*!0+3%$!/0&amp;!3"#;&amp;%!1&amp;$+-1,&amp;!HIJ9!?0"$!"#7+1.'/"+#!,'#! A&amp;!-$&amp;%!/+!'%%!046&amp;13"#;$!/+!/0&amp;!3"#;&amp;%!1&amp;$+-1,&amp;!20&amp;#!'! 3"#;&amp;%! #'.&amp;%! &amp;#/"/4! .&amp;#/"+#! +,,-1$5! +1! -$&amp;! /0&amp;! 3"#;&amp;%! 1&amp;$+-1,&amp;! '//1"A-/&amp;$! /+! B'/0&amp;1! '#%! %"$63'4! 7-1/0&amp;1! "#7+1.'/"+#!'A+-/!/0&amp;!&amp;#/"/"&amp;$9!

!

```xml
<information about the entities.
                                    each of each has been
                                    has been
                                    the res
                                    of the
                                    KAF of the
                                    of the
                                    shown
                                    <target id="t15" />
                                </span>
                            </referrals>
                            <externalReferences>
                                <externalRef resource="spotlight_v1"
                                name="http://dbpedia.org/resource/Barack_Obama"
                                >
                                </externalReferences>
                            </entity>
```

*"B-1&amp;!K9!)#!&amp;8'.63&amp;!+7!3"#;&amp;%!&amp;#/"/45!'!=&amp;#/"/4=!&amp;3&amp;.&amp;#/! 2"/0!'#!=&amp;8/&amp;1#'3!1&amp;7&amp;1&amp;#,&amp;=!6+"#/"#B!/+!FG6&amp;%"'!

&amp;

345(6,#/&amp; 746%-.! ()*! ,+#/'"#$! "#7+1.'/"+#! 'A+-/! /0&amp;! %&amp;/&amp;,/&amp;%!6+3'1"/4!+7!/0&amp;!2+1%$!"#!'!/&amp;8/9!?0"$!"#7+1.'/"+#! "$!"#$"%&amp;!/0&amp;!L/&amp;1.$M!3'4&amp;15!20",0!,+#/'"#!"#7+1.'/"+#!'#%! =/&amp;1.=!3&amp;:&amp;35!3";&amp;!/0&amp;!N'1/E+7EO6&amp;&amp;,0!/'B!+1!/0&amp;!3&amp;..'!+7!

```xml
<entity eid="e24" type="person">
        <references>
          <!--Chris Stevens-->
          <span>
            <target id="t322" />
            <target id="t323" />
          </span>
        </references>
    </entity>


    Fijoune 2. An enfolde of "entity" allorem
```

*"B-1&amp;!D9!)#!&amp;8'.63&amp;!+7!'!=&amp;#/"/4=!&amp;3&amp;.&amp;#/!71+.!/0&amp;! =&amp;#/"/"&amp;$=!3'4&amp;1!"#!'!()*!%+,-.&amp;#/!

/0&amp;!/+;&amp;#!6+"#/&amp;%!A4!'!6'1/",-3'1!/&amp;1.9!'#%!,'#!A&amp;!-$&amp;%!/+! 0"B03"B0/! 6+$"/":&amp;! '#%! #&amp;B'/":&amp;! 2+1%$! "#! '! /&amp;8/9! P/0&amp;1! ;"#%!+7!2+1%$!1&amp;3&amp;:'#/!/+!/0&amp;!$&amp;#/".&amp;#/5!3";&amp;!/0&amp;!6+3'1"/4! $0"7/&amp;1$! &lt;"9&amp;9! 2+1%$! /0'/! 1&amp;:&amp;1$&amp;! /0&amp;! 6+3'1"/4! +7! +/0&amp;1! 2+1%$5!3";&amp;!=#+/=&gt;!+1!/0&amp;!6+3'1"/4!"#/&amp;#$"7"&amp;1$!&lt;"9&amp;9! 2+1%$! /0'/! "#/&amp;#$"74! /0&amp;! 6+3'1"/4! +7! +/0&amp;1! 2+1%$5! 3";&amp;! =:&amp;14=&gt;! .'4!'3$+!A&amp;!0"B03"B0/&amp;%9!

!

```html
<!--thanking-->
            <term tid="t116" type="open" lemma="thank"
                    pos="V" monopf="VBG">
            <sentiment
                    resource="VUA_olery_lexicon_en_1mf"
                    polarity="positive" />
            <span>
                <target id="w116" />
            </span>
        </term>

        
        Figure 4. A snippet of K A F showing the polarity
```

*"B-1&amp;!Q9!)!$#"66&amp;/!+7!()*!$0+2"#B!/0&amp;!6+3'1"/4! '##+/'/"+#!"#$"%&amp;!'!=/&amp;1.=!&amp;3&amp;.&amp;#/!

## 89&amp;:&amp;;"&lt;&amp;%")4&amp;=46&amp;&gt;0"'*?&amp;

?0&amp;! .'"#! '661+',0! /+! %"$63'4! '33! /0"$! "#7+1.'/"+#! "#! '! .+1&amp;! 0-.'#E1&amp;'%'A3&amp;! 2'4! "$! /+! 1&amp;,+#$/1-,/! /0&amp;! +1"B"#'3! /&amp;8/! 71+.! /0&amp;! ()*! %+,-.&amp;#/5! /+;&amp;#! A4! /+;&amp;#5! 0"B03"B0/"#B! 1&amp;3&amp;:'#/! "#7+1.'/"+#! :"'! R?ST! .'1;-69! U',0! /+;&amp;#! "$! ,0&amp;,;&amp;%! 'B'"#$/! %"77&amp;1&amp;#/! ()*! 3'4&amp;1$! /+! 7"#%!+-/!"7!"/!A&amp;3+#B$!/+!'!1&amp;3&amp;:'#/!,'/&amp;B+14!&lt;"9&amp;9!'!#'.&amp;%! &amp;#/"/45!'!6+$"/":&amp;!+1!#&amp;B'/":&amp;!2+1%5!&amp;/,9&gt;9!?0&amp;!7"#'3!1&amp;$-3/! +7!/0"$!0"B03"B0/&amp;%!1&amp;,+#$/1-,/"+#!"$!%"$63'4&amp;%!/+!/0&amp;!-$&amp;15! 20",0! ,'#! /0&amp;#! 1&amp;'%! /0&amp;! 7-33! /&amp;8/! '#%! '$$&amp;$! "7! /0&amp;! 0"B03"B0/&amp;%!2+1%$!'1&amp;!,+11&amp;,/34!'##+/'/&amp;%!+1!#+/9!

!

?0&amp;! C&amp;A! '663",'/"+#! 0'$! A&amp;&amp;#! +1B'#"@&amp;%! "#! /01&amp;&amp;! %"77&amp;1&amp;#/!/+6!3&amp;:&amp;3!.&amp;#-$5!20",0!,'#!A&amp;!$&amp;3&amp;,/&amp;%!,3",;"#B! "#!/0&amp;!,+11&amp;$6+#%"#B!A-//+#!"#!/0&amp;!/+6!A'1V!

!

'*?@AB"+#,)"+#&amp;%")4!,+#/'"#$!'!$&amp;/!+7!#&amp;2$!/&amp;8/$!7+1! &amp;',0!+7!/0&amp;!$"8!3'#B-'B&amp;$!0'#%3&amp;%!A4!P6&amp;WUI9!U',0!/&amp;8/! 0'$!A&amp;&amp;#!61&amp;61+,&amp;$$&amp;%!2"/0!/0&amp;!P6&amp;WUI!WTN!/++3$5!'#%! /0&amp;! 1&amp;$-3/"#B! ()*! 0'$! A&amp;&amp;#! $/+1&amp;%! "#! '! %'/'A'$&amp;9! ?0&amp;$&amp;! ()*!%+,-.&amp;#/$!'1&amp;!&amp;.63+4&amp;%!/+!$0+2!%"77&amp;1&amp;#/!'$6&amp;,/$! +7! /0&amp;! '#'34$"$9! ?0&amp;! '#'34$"$! 1&amp;$-3/$! 7+1! &amp;',0! /&amp;8/! '1&amp;! $0+2#! "#! '! /'AA&amp;%! 6'#&amp;! "#! /0&amp;! 1"B0/! $"%&amp;! +7! /0&amp;! $,1&amp;&amp;#! &amp;:&amp;14!/".&amp;!'!/&amp;8/!"$!$&amp;3&amp;,/&amp;%9!U',0!/'A!+7!/0"$!6'#&amp;!$0+2$! '!%"77&amp;1&amp;#/!:"&amp;2!+7!/0&amp;!$&amp;3&amp;,/&amp;%!/&amp;8/9!?0&amp;1&amp;!"$!'!/'A!7+1!/0&amp;! +1"B"#'3! /&amp;8/! 2"/0! #+! .'1;-65! '! WUIX! /'A! 2"/0! /0&amp;! W'.&amp;%! U#/"/"&amp;$! 0"B03"B0/&amp;%5! '! O&amp;#/".&amp;#/! /'A! 2"/0! /0&amp;! 6+3'1"/"&amp;$! +7! /0&amp;! 2+1%$! 0"B03"B0/&amp;%! '#%! '! ()*! /'A! 2"/0! /0&amp;! B&amp;#&amp;1'/&amp;%! ()*! %+,-.&amp;#/9! J#! '%%"/"+#! /+! /0&amp;$&amp;! /'A$5! /0&amp;1&amp;! '1&amp;! /2+! /'A$! &amp;863+"/"#B! /0&amp;! 3"#;$! /+! FG6&amp;%"'! '//',0&amp;%!/+!$+.&amp;!+7!/0&amp;!%&amp;/&amp;,/&amp;%!W'.&amp;%!U#/"/"&amp;$9!?0&amp;!7"1$/! +#&amp;5! =J.'B&amp;$=5! $0+2$! /0&amp;! /0-.A#'"3$! +7! /0&amp;! 3"#;&amp;%! &amp;#/"/"&amp;$9! ?0&amp;! $&amp;,+#%! +#&amp;5! =S'6=5! $0+2$! /0&amp;! %&amp;/&amp;,/&amp;%! 3+,'/"+#$! &amp;.63',&amp;.&amp;#/! -$"#B! /0&amp;! B&amp;+E,++1%"#'/&amp;$! 71+.! /0&amp;"1! 1&amp;$6&amp;,/":&amp;! 3"#;&amp;%! FG6&amp;%"'! 1&amp;$+-1,&amp;! '#%! Y++B3&amp;! S'6$9!J7!/0&amp;1&amp;!'1&amp;!#+!3"#;&amp;%!&amp;#/"/"&amp;$!"#!/0&amp;!$&amp;3&amp;,/&amp;%!/&amp;8/5! +1!"7!FG6&amp;%"'!,+#/'"#$! #+!/0-.A#'"3!+1!B&amp;+E,++1%"#'/&amp;$! 7+1!/0&amp;!3"#;&amp;%!1&amp;$+-1,&amp;$5!/0&amp;$&amp;!/'A$!2"33!A&amp;!&amp;.6/49!

!

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000012_423637a12e1f25b386e575fb480630c39dd46ba917f58136548a1932d995d736.png)

## Video: Obama lays wreath at Veterans Day ceremony

Obama lays wreath at ceremony November 11, 2012 12:37 PM President Obama on Sunday paid a visit to Arlington Cemetery, where he laid a wreath and met with U.S. war veterans. Recommended 3:27 November 11, 2012 Obama lays wreath at ceremony President Obama on Sunday paid a visit to Arlington Cemetery, where he laid a wreath and met with U.S. war veterans. 1:39 November 9, 2012 Petraeus kisses, thanks wife at 2011 swearing-in Retired Gen.David Petraeus, who Friday announced his resignation as CIA director amid an extramarital affair, is shown here kissing and thanking his wife, Holly at his swearing·in ceremony September 6, 2011. 8:00 ber 9, 2012 Full remarks: President Obama on fiscal cliff Turning attention from his recently won re-election to the end of year's "fiscal cliff," PresidentObama in a White House press conference

!

!"#$%&amp;'()'*'+,%&amp;&amp;-+./0'1%/2'0.&amp;'0344&amp;5'63-&amp;'310&amp;%' +&amp;7&amp;,0"-#'3'0&amp;809'+./:"-#'."#.7"#.0&amp;5':/%5+'

'

!""# $%&amp;'()*+%,# -.&amp;%' "+' 3' -32&amp;5' &amp;-0"0;' %&amp;,/#-"0"/-' ,/263%"+/-' 4&amp;0:&amp;&amp;-' &lt;6&amp;=&gt;?' 3-5' 0.&amp;' @?A' &gt;$%/6&amp;3-' B&amp;5"3' B/-"0/%' =&amp;:+' &gt;867/%&amp;%)' C.&amp;' &gt;BB' =&amp;:+' &gt;867/%&amp;%'#30.&amp;%+'3-5'3-37;D&amp;+'-&amp;:+'1%/2'3'23-;'+/$%,&amp;+' 3-5'"-'3'7/0'/1'73-#$3#&amp;+)'C.&amp;'&gt;BB'=&amp;:+'&gt;867/%&amp;%'E&amp;4' +"0&amp;' ,/-03"-+' "-1/%230"/-' 34/$0' 0.&amp;' 5"11&amp;%&amp;-0' &amp;-0"0"&amp;+' 5&amp;0&amp;,0&amp;5'"-'0.&amp;'0&amp;80+'/1'0.&amp;'-&amp;:+'"-+"5&amp;'&amp;3,.',7$+0&amp;%)'F/2&amp;' /1' 0./+&amp;' &amp;-0"0"&amp;+' 3%&amp;' 5"+324"#$30&amp;5' 3-5' 7"-G&amp;5' 0/' 0.&amp;"%' %&amp;+6&amp;,0"H&amp;' E"G"6&amp;5"3' 63#&amp;)' *+' &lt;6&amp;=&gt;?' ,3-' 5/' 3' H&amp;%;' +"2"73%' 03+G9' "0' "+' 3' #//5' ,.3-,&amp;' 0/' 0%;' 0/' ,/263%&amp;' &lt;6&amp;=&gt;?':"0.'3-/0.&amp;%':/%G"-#'+;+0&amp;2)'C."+'H"&amp;:'+./:+' 0:/'7"+0'/1'5&amp;0&amp;,0&amp;5'&amp;-0"0"&amp;+'1/%'3'+32&amp;'+&amp;0'/1'-&amp;:+'0&amp;80+)' &lt;-&amp;'7"+0',/-03"-+'0.&amp;'&amp;-0"0"&amp;+'5&amp;0&amp;,0&amp;5'"-'0.&amp;'&gt;BB'3-5'0.&amp;' /0.&amp;%' 7"+0' ,/-03"-+' 0.&amp;' &amp;-0"0"&amp;+' 5&amp;0&amp;,0&amp;5' "-' 0.&amp;' &lt;6&amp;=&gt;?' 3-37;+"+)' C.&amp;' &amp;-0"0"&amp;+' 0.30' 366&amp;3%' "-' 0.&amp;' 4/0.' 7"+0+' 3%&amp;' ."#.7"#.0&amp;5)'

'

!"#$%&amp;'I)'F,%&amp;&amp;-+./0'+./:"-#'0.&amp;',/263%"+"/-'4&amp;0:&amp;&amp;-' &gt;BB'3-5'&lt;6&amp;=&gt;?'5&amp;0&amp;,0&amp;5'&amp;-0"0"&amp;+'

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000013_aa365a33e14843c4fc5718165c44f425f3709fea50e7901e3bb194dc0bd994ee.png)

[Figure Type]: Comparison of Person Name Detection by Two Named Entity Recognition (NER) Systems

This figure presents a side-by-side comparison of person name detection results from two different NER systems: “EMM” (left panel) and “OpeNER” (right panel). Both panels display lists of detected entities, with some entries highlighted in gray to indicate they are recognized as person names. The right panel additionally includes curly braces `{}` around each detected entity, likely indicating confidence scores or alternative tokenizations, though no explicit scale or legend is provided for these values.

Left Panel — EMM Detected Person Names:
- Title: “EMM detected person names”
- List of 15 detected entities, many of which are clearly personal names:
  - Andrew Bell
  - Angel Gurria (highlighted)
  - Angela Merkel (highlighted)
  - Blaise Robinson
  - Brian Lan
  - Chen Deming (highlighted)
  - David Cui
  - Donald Lewis (highlighted)
  - Gary Evans
  - Hirokazu Yuihama
  - Hong Lei (highlighted)
  - Hu Jintao (highlighted)
  - John Stonestreet
  - Kampung Ambon (highlighted — note: this is not a person name but a place; its inclusion suggests EMM may have false positives)
- Highlighted items (gray background) appear to denote high-confidence detections, possibly based on internal scoring or annotation.
- No numerical scores or confidence intervals are shown.
- One non-person entity (“Kampung Ambon”) is incorrectly flagged, suggesting potential over-detection or lack of contextual filtering.

Right Panel — OpeNER Detected Person Names:
- Title: “OpeNER detected person names”
- List of 17 detected entities, including both person names and other entity types (e.g., organizations, titles, locations):
  - AFP { AFP } → likely an organization (Agence France-Presse)
  - Air Wick { Air Wick } → brand/product name
  - Andrew Bell { Andrew Bell } → person
  - Angel Gurria { Angel Gurria } → person
  - Angela Merkel { Angela Merkel } → person
  - Chen Deming { Chen Deming } → person
  - Chief Executive { Chief Executive } → title/role (not a person)
  - Chinese Indonesians { Chinese·s, Chinese-Indonesians } → ethnic group/demographic (not a single person)
  - David Cui { David Cui } → person
  - Donald Lewis { Donald Lewis } → person
  - Green Innovation Development Model { Green Innovation Development Model } → concept/model (not a person)
  - Gu Shengzu { Gu Shengzu } → person
- Curly braces `{}` surround each detected entity, possibly representing:
  - Confidence scores (but no scale is given)
  - Alternative tokenizations or normalization forms
  - Metadata tags (e.g., entity type, though not labeled)
- Unlike EMM, OpeNER does not highlight any entries visually; instead, it uses structural formatting (braces) to denote detection.
- OpeNER includes more diverse entity types beyond persons, indicating broader NER capability but also higher risk of false positives if filtered only for “person” category.

Key Observations:
- Both systems detect overlapping person names: Andrew Bell, Angel Gurria, Angela Merkel, Chen Deming, David Cui, Donald Lewis, Gu Shengzu.
- EMM highlights certain names (possibly high confidence), while OpeNER uses uniform brace notation without visual emphasis.
- EMM falsely detects “Kampung Ambon” as a person name — a clear error.
- OpeNER detects non-person entities (AFP, Air Wick, Chief Executive, Chinese Indonesians, Green Innovation Development Model), suggesting it may be less selective or operating under a broader entity schema.
- Neither system provides quantitative metrics (precision, recall, F1, confidence scores) — qualitative comparison only.
- The figure serves to illustrate differences in detection behavior, granularity, and error patterns between two NER implementations.

Takeaways:
- EMM appears more focused on person names but suffers from at least one false positive.
- OpeNER is more comprehensive in entity typing but may require post-processing to isolate person names.
- Visual highlighting in EMM may reflect internal confidence thresholds, whereas OpeNER’s brace notation may represent structural metadata.
- For applications requiring strict person name extraction, EMM’s highlighted list may be more usable despite the false positive, while OpeNER requires additional filtering logic.

'

/0+1%&amp;#1.21#-.&amp;%'377/:+':%"0"-#'/%',/6;"-#'3'6"&amp;,&amp;'/1' 0&amp;80' 3-5' 73$-,."-#' 0.&amp;' &lt;6&amp;=&gt;?' =JK' 3-37;+"+' /-' "0)' L-' 0."+',3+&amp;'0.&amp;'3-37;+"+'"+'5/-&amp;'"-',377"-#'0.&amp;'&lt;6&amp;=&gt;?':&amp;4' +&amp;%H",&amp;+' "-' %&amp;37' 0"2&amp;9' 3-5' 0.&amp;' %&amp;+$70+' "+' 5"+673;&amp;5' "22&amp;5"30&amp;7;' 310&amp;%' 0.&amp;' &amp;-5' /1' 0.&amp;' 3-37;+"+' ,.3"-)' C.&amp;' 73-#$3#&amp;',3-'4&amp;'+&amp;7&amp;,0&amp;5' 23-$377;'/%'"0',3-'4&amp;'5&amp;0&amp;,0&amp;5' 4;'0.&amp;'&lt;6&amp;=&gt;?'73-#$3#&amp;'"5&amp;-0"1"&amp;%'2/5$7&amp;)'F/2&amp;'/1'0.&amp;' 3-37;+"+' +0&amp;6+' ,3-' 4&amp;' +&amp;7&amp;,0&amp;5' /%' 5&amp;+&amp;7&amp;,0&amp;5' $+"-#' 0.&amp;' ,/%%&amp;+6/-5"-#' ,.&amp;,G' 4/8)' C.&amp;' %&amp;+$70' "+' 5"+673;&amp;5' "-' 0.&amp;' +32&amp;'G"-5'/1'0344&amp;5'63-&amp;'0.3-'"-'0.&amp;'M=&gt;?ANF&amp;-0"2&amp;-0'

!

5&amp;2/O' P+&amp;&amp;' !"#$%&amp;' (Q9' :"0.' 0.&amp;' 5"11&amp;%&amp;-0' 3-37;D&amp;5' "-1/%230"/-',/-03"-&amp;5'"-'R*!'."#.7"#.0&amp;5'"-'0.&amp;'0&amp;80)'

'

C.&amp;'6%/0/0;6&amp;'1/%'0.&amp;'5&amp;2/ S '.3+'4&amp;&amp;-'5&amp;+"#-&amp;5'3+'3'E&amp;4' 3667",30"/-'$+"-#'@3H3'0&amp;,.-/7/#"&amp;+'7"G&amp;'*63,.&amp;'F0%$0+T U 3-5' F6%"-# ( ' !%32&amp;:/%G9' 3-5' /0.&amp;%' E&amp;4' 6%/#%322"-#' %&amp;730&amp;5' 0&amp;,.-/7/#"&amp;+' 7"G&amp;' 0.&amp;' @3H3+,%"60' @V$&amp;%; I ' 7"4%3%;)' W&amp;"-#' 3' E&amp;4' 3667",30"/-' 2&amp;3-+' 0.30' "0' ,3-' 4&amp;' 3,,&amp;++&amp;5' 1%/2'3'E&amp;4'4%/:+&amp;%':"0.'-/'/0.&amp;%'%&amp;X$"%&amp;2&amp;-0'1/%'3-'&amp;-5' $+&amp;%)' *77' 0.&amp;' &lt;6&amp;=&gt;?' =JK' 2/5$7&amp;+' 3%&amp;' 3,,&amp;++"47&amp;' 3+' :&amp;4' +&amp;%H",&amp;+' 5&amp;67/;&amp;5' 4;' 0.&amp;' &lt;6&amp;=&gt;?' ,/-+/%0"$2 Y )' C.&amp;+&amp;' :&amp;4' +&amp;%H",&amp;+' 3%&amp;' 3,,&amp;++&amp;5' 1%/2' 0.&amp;' 5&amp;2/' 0/' 6&amp;%1/%2'0.&amp;',$+0/2'0&amp;80'3-37;+"+)'

'

!"#$%&amp;'Y)'W3+",'3%,."0&amp;,0$%&amp;'/H&amp;%H"&amp;:'

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000014_6dae395a9a58a03da87996083857abb124d9fa8cb97f4324b019546b503b101b.png)

[Figure Type]: System Architecture Diagram

This figure illustrates a layered web application architecture that integrates external web services, specifically the OpenNER Web services, into a client-server environment. The diagram is structured to show data flow and component interaction between a Web Client, a Web Server, and an external cloud-based service.

**Components and Layers:**

1. **Web Client**: Represented by a desktop computer icon with a monitor and tower, labeled “Web Client.” This is the user-facing interface that initiates requests and receives responses.

2. **Web Server**: A vertical stack labeled “WEB SERVER” on its left side, indicating the server-side infrastructure. It contains three internal layers:
   - **Demo Web Application**: The topmost layer, representing the frontend or presentation tier of the application.
   - **Application Business logic**: The middle layer, containing the core business rules and processing logic of the application.
   - **Web service invocation logic**: The bottom layer, responsible for interacting with external web services — in this case, OpenNER Web services.

3. **OpenNER Web services**: Depicted as a cloud icon labeled “OpenNER Web services,” representing an external, remotely hosted service (likely a natural language processing or named entity recognition service) accessible over the network.

**Data Flows and Interactions:**

- A bidirectional arrow connects the **Web Client** and the **Web Server**, indicating two-way communication: the client sends requests to the server and receives responses back.
- A unidirectional arrow flows from the **Web Server** (specifically from the “Web service invocation logic” layer) to the **OpenNER Web services** cloud, indicating that the server invokes external services to perform specific tasks.
- Although not explicitly drawn as a return path, the architecture implies that results from the OpenNER Web services are processed by the “Application Business logic” and then returned via the “Demo Web Application” to the Web Client through the bidirectional client-server channel.

**Technical Relevance:**

This architecture demonstrates a typical service-oriented design pattern where a web application delegates specialized tasks (e.g., NLP, entity extraction) to external APIs. The separation of concerns is clear: the client handles UI, the server manages business logic and service orchestration, and external services provide domain-specific functionality. The inclusion of “Web service invocation logic” at the lowest layer suggests that service calls are made after business logic has been applied or as part of it, depending on implementation.

**Key Takeaways:**

- The system is modular and follows a layered architecture for maintainability and scalability.
- External dependencies (OpenNER Web services) are abstracted behind a dedicated invocation layer, allowing the core application to remain agnostic to service implementation details.
- The diagram supports a RESTful or SOAP-based integration model, common in enterprise web applications.
- No error handling, authentication, or asynchronous mechanisms are depicted — this is a high-level conceptual model.

No numerical values, axes, legends, or quantitative trends are present — this is purely a qualitative architectural representation.

## 34#/%,$50++*%,+#

L-' 0."+' 636&amp;%' :&amp;' 6%&amp;+&amp;-0' 3' 5&amp;2/' 6%/0/0;6&amp;' 0.30' 377/:+' %&amp;35"-#'0.&amp;'%&amp;+$70'/1'0.&amp;'&lt;6&amp;=&gt;?'3-37;+"+'2/%&amp;'&amp;3+"7;'1/%' .$23-'%&amp;35&amp;%+)'R*!'%&amp;6%&amp;+&amp;-0+'3'7/0'/1'"-1/%230"/-9'4$0' "0'4&amp;,/2&amp;+'5"11",$70'0/'"-0&amp;%6%&amp;0'4;'.$23-+)''F$,.'3'5&amp;2/' ,/$75' 4&amp;' $+&amp;1$7' 0/' &amp;8673"-' ./:' 0.&amp;' 5"11&amp;%&amp;-0' &lt;6&amp;=&gt;?' 2/5$7&amp;+':/%G9'1/%'5"++&amp;2"-30"/-'/%'0&amp;3,."-#)'

## 6$7,%85.-9.&amp;.,1+#

C."+' :/%G'"+'63%0'/1'0.&amp;'&lt;6&amp;=&gt;?'6%/Z&amp;,0'1$-5&amp;5'4;'0.&amp;' &gt;$%/6&amp;3-'A/22"++"/-'Y0.'!%32&amp;:/%G'K%/#%322&amp;'P!KYQ9' #%3-0'3#%&amp;&amp;2&amp;-0'-/'T[IU(\)'

## :.;.).,$.+##

?/5%"#/' *#&amp;%%"9' B/-0+&amp;' A$35%/+9' F&amp;]-' ^3"-&amp;+' 3-5' ^&amp;%23-' ?"#3$' PT\_\SQ)' &lt;6&amp;=&gt;?`' &lt;6&amp;-' K/73%"0;' &gt;-.3-,&amp;5' =32&amp;5' &gt;-0"0;' ?&amp;,/#-"0"/-9' F/,"&amp;535' &gt;+63a/73' 63%3' &amp;7' K%/,&amp;+32"&amp;-0/' 5&amp;7' J&amp;-#$3Z&amp;' =30$%379b/7$2&amp;'(\!

W/+239' E)9' b/++&amp;-9' K)9' F/%/39' *)9' ?"#3$9' ^)9' C&amp;+,/-"9' B)9' B3%,.&amp;00"9' *7"6%3-5"9' A)' PT\_\_[Q)' R*!`' 3' #&amp;-&amp;%",' +&amp;23-0",' 3--/030"/-' 1/%230)' L-' K%/,&amp;&amp;5"-#+' /1' 0.&amp;' ^JT\_\_['E/%G+./6'/-'F&amp;23-0",'*--/030"/-)'

'''''''''''''''''''''''''''''''''''''''''''''''''''''

S 'C.&amp;'6%/0/0;6&amp;',3-'4&amp;'3,,&amp;++&amp;5'1%/2'.006`NN5&amp;2/Tc /6&amp;-&amp;%)%.,7/$5),/2'

U ''.006`NN+0%$0+)363,.&amp;)/%#N5&amp;H&amp;7/62&amp;-0NT)8N'

( ''.006`NN+6%"-#)"/N''

I ''.006`NNZX$&amp;%;),/2N'

Y 'C.&amp;'+&amp;%H",&amp;+',3-'4&amp;'3,,&amp;++&amp;5'1%/2'.006`NN/6&amp;-&amp;%)/7&amp;%;),/2''

'

'

## The Snowball effect: following opinions on controversial topics

Andoni Azpeitia Vicomtech-IK4 Donostia-San Sebastian, Spain

aazpeitia@vicomtech.org

## Montse Cuadros

Vicomtech-IK4 Donostia-San Sebastian, Spain mcuadros@vicomtech.org

## Alexandra Balahur

European Commission Joint Research Centre Ispra, Italy alexandra.balahur@jrc.ec.europa.eu

Antske Fokkens

VU University Amsterdam, Netherlands antske.fokkens@vu.nl

## Abstract

This paper describes a practical application of technology developed as part of the OpeNER project. This technology finds trending topics in different media sources and different languages. We use a rulebased opinion mining tool to analyze the global scandal on leaking data involving Edward Snowden. Results show a diversity of opinions depending on the language and the sources that were analyzed. Additionally, we found an interesting division between the opinions expressed in favor of Snowden's actions and in favor of the United States' reaction towards them.

## 1 Introduction

Since the emergence of Social Media sources and the global interest to know what people think about a specific topic, the field of opinion mining has become one of the most business-interesting areas in Natural Language Processing. This field studies the sentiment and opinions about objects, companies and events and is popular in fields such as Brand Monitoring and Social Opinion (Pang and Lee, 2008; Liu, 2012). For instance, a large number of companies build applications to help customers find out what the market thinks about them, what people think about their immediate competitors or simply to help them follow the news or social events that are of their concern. However, easy-to-use resources for cases where opinions come from multilingual sources are difficult to find. Most open-source and ready-to-use tools only support English. OpeNER(Agerri et al., 2013) 1 is a project funded by the European Com-

1 http://www.opener-project.eu

## Ruben Izquierdo

VU University Amsterdam, Netherlands ruben.izquierdo@vu.nl

mission under the FP7 (7th Framework Program). Its acronym stands for Open Polarity Enhanced Name Entity Recognition. It is a two year project which officially started in July 2012, and finishes in July 2014. OpeNER's main goal is to provide a set of ready-to-use tools to perform natural language processing tasks, free and easy to adapt and integrate in workflows of SMEs. More precisely, OpeNER aims to detect and disambiguate entity mentions and perform sentiment analysis and opinion detection on texts, for example, to be able to extract the sentiment and the opinion of customers about certain resources (e.g. hotels and accommodations) in Web reviews. OpeNER supports six different languages. We present a prototype that was developed during an OpeNER hackathon that uses OpeNER tools. The aim of this exercise was to explore what could be done in four hours (in terms of extracting multilingual opinions of a specific topic) of drafting and programming using these tools. In this paper, we describe a system that gathers and analyzes opinions on a trending topic (we took the "Snowden case" as an example, which was a very "hot" topic at the time) in different languages from different perspectives. This paper is organized as follows: Section 2 presents the methodology performed in the project, Section 3 shows the results of the opinions and Section 4 outlines the general conclusions obtained from the project.

## 2 Methodology

The project presented in this paper was divided in several blocks in order to make it feasible to implement in four hours. First, three main tasks were taken into account: acquiring datasets, data processing and visualization. These tasks formed the basic preparation blocks which were carried out in parallel by different members of the team cooperating and organizing themselves.

Table 1: Number of articles and tokens per language

| Language   |   Articles |   Tokens |
|------------|------------|----------|
| German     |         13 |      194 |
| English    |        123 |     1903 |
| Spanish    |         31 |      497 |
| French     |          7 |       90 |
| Italian    |          4 |       67 |
| Dutch      |          7 |      122 |

## 2.1 Data acquisition

Regarding the acquisition of datasets, we employed the RSS feeds provided by the Europe Media Monitor 2 site. The output RSS and Twitter were scraped in order to find all possible news and opinions in several languages related to the "snowball effect" created by Snowden's leaking of confidential news. News and Tweets containing the words "Snowden" in English, German, Dutch, Italian, Spanish and French were filtered. Table 2.1 shows the number of articles and total number of tokens scraped for each language. For some languages such as English, the amount of online data was bigger resulting in a higher number of articles related to Snowden.

## 2.2 Data processing

The datasets were obtained and stored in raw text format and subsequently processed using the available webservices from OpeNER. 3 OpeNER uses as standard input and output codification between the tools, an XML based format called KAF(Bosma et al., 2009). 4 The datasets were processed through a pipeline of tools to extract the opinions using the following tools in this particular order:

- Language Detector: 5 This component detects the language that predominates in the document.

2 http://emm.newsbrief.eu/NewsBrief/ clusteredition/en/latest.html

3 http://opener.olery.org

4 http://www.opener-project.org/kaf/

5 http://http://opener.olery.com/

language-identifier

- Tokenizer: 6 This component splits the words in the document in order to segment the content units from the punctuation marks.
- POS-tagger: 7 This component detects the morphological category of each word.
- Named Entity Recognizer: 8 This component detects the different entities in the document and categorizes them.
- Opinion mining: This component detects opinions expressed in the documents. There are two variations:
- Ruled-based for Spanish, French, Italian and German. 9
- Machine Learning-based for English and Dutch. 10

The opinion mining module returns single opinions found in the news, indicating what was the real opinion (the expression), what was this expression about (the opinion target), and who stated it (the opinion holder). The output of the analysis was transformed to JSON. 11 We aggregated single opinions for each of the languages in order to obtain an overall estimation of the amount of positive and negative opinions about Snowden that were found in each language. Furthermore, we collected opinions about the NSA and CIA. Because the NSA and CIA were the "opposing parties" in this conflict with Snowden, negative opinions about NSA and CIA contributed to positive opinions about Snowden and positive opinions on NSA and CIA increased the score of negative opinions about Snowden. Note that it is likely that most opinions about the CIA and NSA in our dataset can be seen in the context of the controversy about Snowden since we filtered our data set to exclusively include articles that explicitly mention Snowden.

## 2.3 Visualization

All agglomerated information obtained from the data processing was fed in a user-friendly interface which would highlight the main outcome of the analysis. In order to do this, the Django web toolkit 12 was used to generate bubbles in different colors. The bubbles show the strength of the opinions per language at first glance (big bubbles for more frequent opinions), and the polarity of these opinions (green for positive, grey for neutral and red for negative). Figure 1 shows the opinions on Snowden we extracted from text in different languages.

6 http://http://opener.olery.com/ tokenizer 7 http://http://opener.olery.com/ pos-tagger 8 http://http://opener.olery.com/ner 9 http://http://opener.olery.com/ property-tagger 10 http://http://opener.olery.com/ opinion-detector

11 http://www.opener-project.org/json/

Figure 1: Overview of "Pro-Snowden" opinions in different languages and per polarity class - positive, negative, neutral

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000015_55fdaf452e0bf28d7499a2971f60de5c3af283f3daaed40d43d4a0bd39354ff4.png)

[Figure Type]: Data Visualization (Bubble Chart)

This figure is a bubble chart visualizing sentiment distribution across multiple languages. Each circle represents a language-sentiment combination, with the following attributes:

- **Label Format**: `lang_sentiment`, where `lang` is a two-letter ISO 639-1 language code and `sentiment` is one of: `positive`, `neutral`, or `negative`.
- **Color Coding**:
  - Red circles: negative sentiment
  - Green circles: positive sentiment
  - Gray circles: neutral sentiment
- **Size Encoding**: The area of each bubble corresponds to the volume or frequency of that sentiment category for the given language (larger bubbles = higher count/frequency).

**Observed Categories and Relative Sizes**:

Neutral Sentiment (Gray):
- nl_neutral (largest gray bubble — Dutch neutral)
- de_neutral (second largest gray — German neutral)
- en_neutral (medium-large gray — English neutral)
- fr_neutral (small gray — French neutral)
- es_neutral (very small gray — Spanish neutral)
- it_neutral (medium gray — Italian neutral)

Positive Sentiment (Green):
- fr_positive (large green — French positive)
- es_positive (large green — Spanish positive)
- en_positive (small green — English positive)
- de_positive (not visible — possibly zero or negligible)
- it_positive (not visible — possibly zero or negligible)
- nl_positive (not visible — possibly zero or negligible)

Negative Sentiment (Red):
- it_negative (large red — Italian negative)
- en_negative (medium red — English negative)
- es_negative (small red — Spanish negative)
- fr_negative (not visible — possibly zero or negligible)
- de_negative (not visible — possibly zero or negligible)
- nl_negative (not visible — possibly zero or negligible)

**Key Observations**:

1. **Language Coverage**: The chart includes six languages: Dutch (nl), English (en), French (fr), German (de), Italian (it), and Spanish (es).

2. **Sentiment Imbalance by Language**:
   - Dutch: Only neutral sentiment represented; no positive or negative bubbles visible.
   - German: Only neutral sentiment represented; no positive or negative bubbles visible.
   - English: All three sentiments present, but neutral dominates; positive and negative are smaller.
   - French: Strong positive sentiment (large green); neutral and negative absent or negligible.
   - Italian: Strong negative sentiment (large red); neutral present but smaller; positive absent.
   - Spanish: Strong positive sentiment (large green); neutral and negative present but smaller.

3. **Absence of Bubbles**: For several language-sentiment combinations (e.g., de_positive, de_negative, fr_negative, nl_positive, nl_negative, it_positive), no bubble is rendered, implying either zero occurrences or data not included in this visualization.

4. **Dominant Patterns**:
   - Neutral sentiment is most prevalent overall, especially in Dutch and German.
   - Positive sentiment dominates in French and Spanish.
   - Negative sentiment is notably strong only in Italian among the languages shown.

**Technical Relevance**:

This visualization likely originates from a multilingual sentiment analysis study, possibly evaluating model performance or data distribution across languages. It may be used to:
- Identify language-specific biases or data imbalances.
- Highlight underrepresented sentiment categories per language.
- Inform preprocessing or sampling strategies for downstream NLP tasks.

No axis labels, units, titles, or legends are provided in the image, so quantitative trends are inferred solely from relative bubble sizes and color coding. No numerical values, confidence intervals, or statistical measures are displayed.

**Conclusion**:

The chart effectively communicates qualitative and semi-quantitative sentiment distributions across six languages using color and size encoding. It reveals significant asymmetries in sentiment representation — particularly the absence of positive/negative sentiments in Dutch and German, and the dominance of negative sentiment in Italian — which may reflect real-world data characteristics or limitations in the underlying dataset or model coverage.

## 3 Results

The results in the graph show that the users posting opinions in different languages have different views on the Snowden case. English and Italian-speaking sources seem to be more negative about Snowden, while the Spanish and Frenchspeaking sources are more positive. In other languages, we can see that the majority of the opinions are neutral. Being able to split the results into languages (and possibly, for the future, on text sources) may thus help to shed more light on the perception of specific populations of controversial topics. This can be useful to many real-world applications. It should be noted, however, that a four hour hackathon does not leave time for an elaborate evaluation. Future work will thus have to investigate the reliability of the opinions found by the OpeNER tools.

## 4 Conclusions

This paper presents a prototype system drafted in four hours that illustrates the possibility of analyzing mainstream and Social Media multilingual texts regarding a specific targeted topic and displaying the results of the analysis in a userfriendly way. The results in this case show that at first glance, there is a strong difference between the opinion on Snowden in terms of polarity between different languages. In this project, we have also demonstrated that OpeNER webservices were ready to use in an easy-to-plug-and-play way and performed the analysis fast enough to get meaningful results in a short period of time. Of course, the experiment was based in OpeNER's organized Hackathon in Amsterdam in limited time. Bearing this in mind, it is possible for the results to be relatively different in other conditions (e.g. by doing a more robust analysis of the datasets acquired and the results obtained) and a more elaborate evaluation is necessary to confirm the validity of our results.

12 http://www.caktusgroup.com/services/ custom-web-applications/

## 5 Acknowledgments

This work is part of the OpeNER project funded by the European Commission 7th Framework Programme (FP7), grant agreement no 296451.

## References

Rodrigo Agerri, Montse Cuadros, Se´an Gaines, and German Rigau. 2013. OpeNER: Open Polarity Enhanced Named Entity Recognition. Procesamiento del Lenguaje Natural, 51(0).

Wauter Bosma, Piek Vossen, Aitor Soroa, German Rigau, Maurizio Tesconi, Andrea Marchetti, Monica Monachini, and Carlo Aliprandi. 2009. kaf: a generic semantic annotation format. In GL.

Bing Liu. 2012. Sentiment Analysis and Opinion Mining. Synthesis Lectures on Human Language Technologies. Morgan &amp; Claypool Publishers, San Rafael.

Bob Pang and Lillian Lee. 2008. Opinion mining and sentiment analysis. Foundations and Trends in Information Retrieval, 2(1-2):1-135.

## Tour-pedia: a Web Application for Sentiment Visualization in Tourism Domain

## Stefano Cresci, Andrea D'Errico, Davide Gazz´e, Angelica Lo Duca, Andrea Marchetti, Maurizio Tesconi

Institute of Informatics and Telematics, National Research Council (CNR) Via Moruzzi, 1 - Pisa, Italy

name.surname@iit.cnr.it

## Abstract

Tour-pedia is a Web application which shows the sentiment of users about touristic locations in some of the most important cities and regions in Europe. It is implemented within the OpeNER project, which aims to provide a pipeline for processing natural language. More specifically, Tour-pedia, exploits the OpeNER pipeline to analyse users' reviews on places. All reviews are extracted from social media. Once analysed, each review is associated to a rate, which ranges from 0 to 100. The sentiment of each place is calculated as a function of all the reviews sentiment on that place. As a result, Tour-pedia shows all the places and their users sentiments on a map.

Keywords: tourism application, sentiment visualization, social media

## 1. Introduction

OpeNER (Open Polarity Enhanced Name Entity Recognition) 1 is a project funded under the 7th Framework Program of the European Commission. Its main objective is to implement a pipeline to process natural language. More specifically, OpeNER focuses on building a linguistic pipeline supporting six languages (English, Spanish, German, French, Italian, Dutch) that enables the identification and disambiguation of named entities and the analysis of sentiment in opinionated texts.

Within OpeNER, we have developed Tour-pedia, a Web application, which exploits the OpeNER pipeline in order to extract the sentiment of places related to tourism domain. In details, each place is associated to zero or more reviews extracted from social media (i.e. Facebook, Foursquare and Google Places). Each review is processed by the OpeNER pipeline and is associated to a rate, in order to extract its specific sentiment. The sentiment of a place is calculated as a function of all the sentiments of the reviews on that place.

As a result, Tour-pedia shows all the sentiments of all places on a map (as shown in Figure 1). This view allows a user to locate the best places with little effort. In practice, Tour-pedia guides the user in choosing the most suitable solution for his needs. In addition, it helps the user to overcome the most common problems of tourism web sites, such as the difficulty to retrieve detailed information about a specific entity in a single web site. In fact, users generally need to explore several pages on the web to extract the required information. Moreover, most of the tourism web sites analyze and show the reviews of a place from a unique source, and this cannot be representative of its overall overview on the Web. Finally, a user may have trouble in understanding, at a glance, the overall rating about a specific area or a certain entity.

Tour-pedia, instead, supplies a service where the user can find out every touristic information he needs in a unique web page. Infact, Tour-pedia provides the web page of a specific entity for the following social medias: Facebook, Foursquare and Google Places. It also includes different reviews from different sources and shows the reviews summary as an indicator of sentiment.

1 http://www.opener-project.org

Currently Tour-pedia contains data about seven cities (Amsterdam, Barcelona, Berlin, Dubai, London, Paris and Rome) and one region (Tuscany). Tour-pedia contains more than 550.000 places divided into four categories: accommodations, restaurants, points of interest and attractions. An accommodation is a place where it is possible to sleep. A restaurant is a place where it is possible to eat and drink. A point of interest is a place where people can have public services, like in airport, railway station etc. Finally, an attraction is a place of entertainment, both for cultural purposes (museum, theater, cinema) and for sport or recreation (night club, swimming pool, golf, gym).

Tour-pedia is available at the following URL: http://www.tour-pedia.org/.

The remainder of the paper is organized as follows: in Section 2. we give an overview of some related work, while in Section 3. we describe the OpeNER project. In Section 4. we illustrate Tourpedia and its Graphical User Interface. Finally in Sections 5. and 6. we discuss some critical points and give our conclusions and future work.

## 2. Background

There are many initiatives having almost the same purpose of Tour-pedia such as (Dunlop et al., 2004) and (Kenteris et al., 2009).

Dunlop et al. designed and implemented a tourism information software, named Taeneb City Guide, for Personal Digital Assistant (PDA) and handheld computer. It is limited to the city of Taeneb. The main features of the application are the dynamic map interface, the dynamic information content and the community review system.

Kenteris et al. described the issues connected to a "Mobile tourism" application either in terms of networking capabilities of mobile either in terms of User Experience of the application (design, usability, portability). In addition, they implemented a prototye named myMytileneCity Guide.

Figure 1: A snapshot of Tourpedia.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000016_ce929959e08f1a3f248f7c4400a5ebbcb05fdcb697d2be4d36ec13786a2e22d8.png)

[Figure Type]: Data Visualization (Geospatial Heatmap with Sentiment Indicators)

This figure is a geospatial data visualization overlaid on a map of central Amsterdam, Netherlands. It displays the spatial distribution of user-generated sentiment indicators—represented as emoji-style icons—at specific geographic locations across the city center. The map includes labeled streets, canals, landmarks (e.g., Amsterdam Centraal station, University of Amsterdam), and waterways, providing contextual geography for the sentiment data points.

**Legend Categories (Emoji-Based Sentiment):**
- 😊 Green smiley face: Positive sentiment
- 😐 Neutral/gray face: Neutral sentiment
- 😠 Red angry face: Negative sentiment
- 🟠 Orange frowning face: Mildly negative or mixed sentiment (less frequent)
- 🟡 Yellow smiling face: Possibly moderate positive or uncertain positive (context-dependent)

**Spatial Distribution and Key Observations:**
- Highest density of green (positive) emojis clusters around:
  - Dam Square and surrounding areas (including Damrak, Nieuwmarkt)
  - The canal ring (Grachtengordel), particularly near Prinsengracht, Keizersgracht, and Herengracht
  - Areas adjacent to major tourist attractions and cultural sites (e.g., Rijksmuseum vicinity, though not directly labeled in this crop)
- Neutral (gray) faces are distributed more evenly but show higher concentration in residential zones and less tourist-heavy areas (e.g., Jordaan neighborhood, parts of Oud-West)
- Negative (red) faces appear sporadically but notably cluster near:
  - Amsterdam Centraal station (likely due to congestion, noise, or transit stress)
  - Some areas near the IJtunnel and eastern docks (possibly industrial or less maintained zones)
  - A few isolated points near university campuses or high-density housing
- Orange and yellow faces are rare and scattered; no clear pattern emerges without additional metadata

**Quantitative Trends (Qualitative Assessment):**
- Total count of sentiment markers: Approximately 200+ visible icons (exact count not feasible from image resolution)
- Dominant sentiment: Positive (green) — estimated >60% of all markers
- Secondary: Neutral (gray) — ~30%
- Minor: Negative (red) — <5%
- Spatial correlation: Strongest positive sentiment correlates with high foot traffic, tourism infrastructure, and historic canal districts. Negative sentiment correlates with transportation hubs and peripheral/industrial zones.

**Technical Relevance:**
This visualization likely originates from a mobile app or web platform aggregating real-time or historical user reviews, ratings, or social media sentiment tagged with GPS coordinates. It serves as a tool for urban planners, tourism boards, or business analysts to identify areas of public satisfaction or dissatisfaction based on crowd-sourced feedback. The overlay on a detailed street map enables precise localization of sentiment hotspots relative to physical infrastructure.

No axis labels, numerical scales, or statistical confidence intervals are present — this is a qualitative spatial representation rather than a quantitative plot. The absence of a legend key or scale bar limits precise interpretation of intensity or volume per location.

**Key Takeaways:**
- Sentiment is strongly correlated with urban function: tourism and culture drive positivity; transit and industry drive negativity.
- The map reveals micro-geographic variations in public perception within a compact urban core.
- Data granularity suggests high-resolution geotagging capability, enabling neighborhood-level analysis.
- Limitations include lack of temporal context, sample size per location, and absence of weighting or aggregation metrics.

[End of Analysis]

| Name                 | Coverage             | Categories            | No. places   | Social Media     | Recommendation   |
|----------------------|----------------------|-----------------------|--------------|------------------|------------------|
| Taeneb City Guide    | Taeneb               | tourism               | n.a.         | NO               | YES              |
| myMytileneCity Guide | Lancaster, UK        | Acco, Rest, Attr      | n.a.         | NO               | NO               |
| The Hotel Map        | all the World        | Accommodation         | ≥ 200.000    | TA               | NO               |
| Google Hotel Finder  | all the World        | Accommodation         | n.a.         | B, E, etc        | YES              |
| Tour-pedia           | Some parts of Europe | Acco, POI, Attr, Rest | 500.000      | FS, FB, B, GP, I | YES              |

Some parts of Europe Acco, POI, Attr, Rest ≥ 500.000 FS, FB, B, GP, I

Table 1: Comparison among existing initiatives.

Other important works are: The Hotel Map and Google Hotel Finder. The Hotel Map 2 is a web application which shows hotels on a world map and allows the user to catch some information, like address, website and reviews from Travel Now 3 about the selected entity. However, the graphic seems very old and the website seems not so rich of informations.

Google Hotel Finder 4 is a Google service for room booking. After the specification of dates of vacation, the user can see the list of available hotels with their details of address, website, services, reviews and price.

The mentioned web sites offer a lot of information about accomodations but their attention is focused only on the booking of rooms or beds. It is difficult to find out data about user reviews or social media information related to a certain hotel; instead, this is the fundamental point of Tourpedia.

2 http://www.thehotelmap.net/

3 http://travel.ian.com/

4 https://www.google.com/hotels

Table 1 shows a comparison among the four described initiatives plus Tourpedia. We mean B for Booking, E for Expedia, FS for Foursquare, FB for Facebook, GP for Google Places, TA for TripAdvisor and I for Instagram. The Hotel Map and Google Hotel Finder cover all over the world, Tour-pedia only a subset of Europe and the Taeneb City Guide and myMytilenCity Guide only a city. However, the number of places hosted by Tour-pedia is greater than those hosted by The Hotel Map. This means that Tour-pedia contains more places than The Hotel Map for the same location.

In addition, The Hotel Map and Google Hotel Finder are devoted only to accommodations, while Tour-pedia includes also POIs, attractions and restaurants.

Figure 2: An example of infowindow.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Cresci2014_artifacts/image_000017_0d6330b33b9006aa7d66a3c12e245e2baf1b2252cbc675925003b3a415ff41ed.png)

[Figure Type]: This is a composite image combining a textual information panel (left) with a geospatial map visualization (right), likely from a technical or scientific document discussing location-based sentiment analysis or place review aggregation.

**Detailed Explanation:**

The left panel presents structured metadata for “The Monk Amsterdam Apartments,” including:
- Name: The Monk Amsterdam Apartments
- Address: Monnikenstraat 19, Amsterdam, Netherlands (in red text)
- Official website: http://www.the-monk.nl/ (in red text)
- Links: GooglePlaces Page (in red text)
- Reviews: Num Reviews: 2; Polarity: 86; Review1 Review2 (both in red text)
- A photograph of the building facade showing signage reading “TheMonkApartments.com” and a Google watermark with © 2014 Google.

The right panel displays a Google Maps-style interface centered on Amsterdam, specifically around the area of Amsterdam Centraal station and De Ruijterkade. Overlaid on the map are numerous emoji icons representing user sentiment: green smiley faces (positive), yellow neutral faces, and red frowning faces (negative). These emojis are clustered densely near the location of “The Monk Amsterdam Apartments,” which is labeled with a white callout box pointing to its approximate position on the map. The map also shows surrounding streets, waterways (e.g., IJhaven, Sixhaven), and landmarks such as Amsterdam Centraal station and M (metro) stations.

**Key Takeaways:**
- The figure illustrates a system that aggregates and visualizes user-generated reviews (via sentiment emojis) geographically.
- The polarity score of 86 suggests a high average sentiment rating derived from the two available reviews.
- The spatial clustering of positive (green) emojis around the apartment’s location indicates localized positive sentiment.
- The inclusion of official contact details and external links implies this is part of a larger platform or tool for managing or analyzing business reviews.
- The 2014 copyright date suggests the data or interface design is from that era, possibly indicating legacy systems or historical data visualization practices.

This figure serves as an example of how geospatial platforms can integrate qualitative user feedback (reviews) with quantitative metrics (polarity) and visual representations (emoji maps) to provide actionable insights for businesses or researchers studying location-based reputation.

Finally, Google Hotel Finder provides links to many external social media, that allow an user to book a room, whilethe others do not. However, Tour-pedia provides links to other kinds of social media, i.e. Facebook, Foursquare, Google Places and Booking.

## 3. OpeNER

The OpeNER project provides a set of ready-to-use modules for the processing of natural language.

OpeNER focuses on building a linguistic pipeline that supports six European languages: English, Spanish, German, French, Italian and Dutch, in order to enable the identification and disambiguation of named entities and the analysis of sentiment in opinionated texts. As a result, the project produces a framework for the extraction of the attitude of customers regarding given topics in online reviews. This means both the analysis of large quantities of data and the aggregation of such data for the benefit of professionals within the tourism industry.

The named entities that are found in reviews can belong both to the general domain (e.g. people, locations, dates) and to the tourism domain (e.g. accommodations, attractions, point of interests).

Tour-pedia exploits the OpeNER pipeline. First of all, a pre-analysis is done. A dedicated module elaborates the text of each review, by exploiting the following modules of the OpeNER pipeline: the language identifier, the tokenizer, the polarity tagger and the opinion detector. Firstly, the language identifier extracts the language of the review. Then, the tokenizer extracts tokens from the text of the review. After that, the pos-tagger extracts the parts of speech for each term in the review. The polarity tagger extracts the polarity of each term. The opinion-detector, eventually, extracts the opinion.

Once analysed, reviews about the same place are aggregated. Then, the sentiment about a place is calculated as a function of the extracted opinions on all the reviews about that place. Finally the sentiment of every place is shown on a map, as shown in Figure 1.

## 4. Tour-pedia

Recent research demonstrated that the APIs provided by Google Maps are very flexible (Pan et al., 2007). For this reason, Tour-pedia exploits them and emulates the navigation style of Google Maps 5 , leveraging and enhancing its fundamental characteristics: a map which occupies the whole page; a simple menu placed over the map; a search bar embedded inside the map itself.

In order to draw users' attention on the map on the map (the focal point of the interface) all info-windows appear over the map, without subtracting too much space. Figure 2 shows an example of info-window for "The Monk Amsterdam Apartments".

Places appear on the map as smileys: the color and mood of the icons is determined by aggregating the sentiment extracted from the reviews for that entity. A prevalent number of positive sentiment produces a green smiley, red is produced by a prevalent negative sentiment and different colors express intermediate ranges. White locations have no reviews available for evaluation. In addition, the size of the emoticon is proportional to the number of reviews for that entity, so big smileys mean many reviews and small smileys mean few reviews.

5 https://maps.google.com/

## 5. Discussion

As already said, Tour-pedia shows the result of sentiment on reviews extracted from Facebook, Foursquare and GooglePlaces. For this reason, sentiments resulting from the OpeNER analysis, reflect real users sentiments. A mechanism to analyse reviews on the fly should be implemented, since new reviews continously add to existing ones. However, generally, the overall opinion about a place does not change frequently, unless the place itself changes something, i.e. adding new features or solving issues reported in past reviews. For this cause, it is quite reasonable that the reviews analysis could be done off-line.

## 6. Conclusions and Future Work

Tour-pedia is a practical example of how the OpeNER pipeline can be exploited. At the moment it shows the sentiment of places of seven cities and a region, but the final goal is to extend the project to the whole Europe. In future, Tour-pedia could exploit also the module of named entity recognition developed within OpeNER, in order to show in the map the entities cited within the reviews.

## Acknowledgements

This work has been carried out within OpeNER project, cofunded by the European Commission under the FP7 (7th Framework Programs Grant Agreement n. 296451).

## 7. References

MarkD. Dunlop, Piotr Ptasinski, Alison Morrison, Stephen McCallum, Chris Risbey, and Fraser Stewart. 2004. Design and development of Taeneb City Guide: From Paper Maps and Guidebooks to Electronic Guides. In AndrewJ. Frew, editor, Information and Communication Technologies in Tourism 2004, pages 58-64. Springer Vienna. Michael Kenteris, Damianos Gavalas, and Daphne Economou. 2009. An innovative mobile electronic tourist guide application. Personal and Ubiquitous Computing, 13(2):103-118. Bing Pan, JohnC. Crotts, and Brian Muller. 2007. Developing Web-Based Tourist Information Tools Using Google Map. In Marianna Sigala, Luisa Mich, and Jamie Murphy, editors, Information and Communication Technologies in Tourism 2007, pages 503-512. Springer Vi-

- enna.