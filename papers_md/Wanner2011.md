First publ. in: Proceedings of the International Conference on Web Intelligence, Mining and Semantics, WIMS'11 : Sogndal, Norway, May 25 - 27, 2011 / ed. by Rajendra Akerkar. - New York : ACM, 2011. - Article No. 14. - ISBN 978-1-4503-0148-0

http://dx.doi.org/10.1145/1988688.1988705

## ForAVis - Explorative User Forum Analysis

Franz Wanner University of Konstanz 78457 Konstanz, Germany Franz.Wanner@unikonstanz.de Thomas Ramm University of Konstanz 78457 Konstanz, Germany Thomas.Ramm@unikonstanz.de Daniel A. Keim University of Konstanz 78457 Konstanz, Germany Daniel.Keim@unikonstanz.de

## ABSTRACT

## 1. INTRODUCTION

User generated textual content on the internet has become increasingly valueable during the past few years. Forums, blogs, twitter and other social media websites are accessible for a huge amount of people all over the world. Hence, methods and tools are needed to handle this vast bulk of textual data. In this paper we present an explorative forum analysis system helping various stakeholders to cope with the task analyzing user generated content in online forums. The used mobile communication forums picture an example of user generated content in online discussion forums.

Central to our system is a flexible visualization, which supports the analysis and exploration visually. Flexible means, that the ordering and the mapping of colors can be interactively changed by the analyst and the visualization is also capable to show the different structural levels of a user forum. The filter area offers beside well-known features many interesting features with respect to forum analysis, which we introduce in this paper. A detailed view of the particularly selected thread in the main visualization is presented in a third area. For a convenient manipulation and interaction we implemented intuitive mechanism. We describe the system and present various fictive user scenarios of different typical stakeholder tasks to illustrate the benefit of the system.

## Categories and Subject Descriptors

H.3.3 [Information Search and Retrieval]: Information filtering; H.4.3 [Informations Systems]: Communications Applications—bulletin boards

## General Terms

Application

## Keywords

user generated content, social media analysis, forum analysis, forum visualization, visual analytics The web is the largest information source in the world. Web 2.0 technology helps more and more people to actively contribute to this valuable information source by creating content in an easy way. There are many possibilities to take an active part in the web: forums, blogs, twitter, reviews and other ways to addcomments.

A demonstrative example for the impact of social media was the dead of Michael Jackson on June 25th, 2009. First the amount of twitter messages was doubled when the dead became known to the masses. Afterwards the Los Angeles Times and AP authenticated the message. Another example is the video and the online rumor about picking Kryptonite bicycle locks. First there was a Youtube video and some discussions in bike and security forums. Kryptonite did not react to this contents, perhaps they did not even know anything about this issue. After short time customer complaints increased and Kryptonite had to admit that their locks were adversely affected by faulty design. After that, Kryptonite was forced to start a very expensive and expansive recall campaign.

As the examples show, one major aspect of the web is that enables people to meet others who share similar interests and exchange experiences. This happens amongst other social media in online forums. Exploration and searching in these forums is normally possible through keyword search or the author name (Figure 1). Options allow the user to narrow the results down and search for threads with more than a given number of replies or were posted within a specified time range. Other options allow the user to specify whether threads or posts are returned and the results list can usually be ordered in some way.

However, these search techniques are not particularly convenient for detecting relevant rumors and discussions. A relevant rumor is defined as a rumor, which could cause a negative effect on the reputation of a company. They do not allow searches on either a semantic level or based on some interesting features such as the sentiment of threads, post and authors. Effective and efficient monitoring of a forum is therefore not possible.

In this paper, we demonstrate a novel way of exploring and searching online forums using various features in combination with a visual representation. Section 2 describes related work and Section 3 shows the data, its structure, the feature space and the user interface for forums analysis in detail. Section 4 illustrates the handling and advantages of our approach with use cases from both private and business domains.

Figure 1: That is the extended search interface in a common online forum [6].

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000000_b0b2d8a379ba3b3ae2d70b4421dfea9b1162dd8f9d66d77078dc806bd229c7b5.png)

[Figure Type]: System Interface (Search Functionality)

This figure displays a screenshot of a German-language forum search interface titled “Foren durchsuchen” (Search Forums). The interface is structured into two main sections: the top section contains global search parameters, and the bottom section, labeled “Suchoptionen” (Search Options), provides advanced filtering and sorting capabilities.

**Top Section – Global Search Parameters:**
- Left panel: “Suche mit Schlüsselwörtern” (Search with keywords)
  - Input field: “Schlüsselwörter” (Keywords)
  - Dropdown: “Gesamten Beitrag durchsuchen” (Search entire post)
- Right panel: “Suche nach Benutzernamen” (Search by username)
  - Input field: “Benutzername” (Username)
  - Dropdown: “Beiträge vom Benutzer suchen” (Search posts by user)
  - Checkbox: “Exakter Name” (Exact name)

**Bottom Section – Search Options (“Suchoptionen”):**
- Left column:
  - “Suche Themen mit” (Search topics with):
    - Dropdown: “mindestens” (at least)
    - Input: “0”
    - Label: “Antworten” (Answers)
  - “Suche nach Beiträgen” (Search for posts):
    - Dropdown: “jeden Datums” (any date)
    - Dropdown: “und neuer” (and newer)
  - “Sortiere Treffer nach” (Sort results by):
    - Dropdown: “letzten Beitrag” (last post)
    - Dropdown: “in absteigender Sortierung” (in descending order)
  - “Treffer anzeigen als” (Display results as):
    - Radio buttons: “Themen” (Topics) or “Beiträge” (Posts)

- Right column:
  - “Suche nach Stichwort” (Search by keyword):
    - Input field: “Stichwort” (Keyword)
  - “Suche im Forum” (Search in forum):
    - Dropdown list showing forum categories:
      - “In abonnierten Foren suchen” (Search in subscribed forums)
      - “Intern” (Internal)
        - “Probleme bei der Anmeldung / Login” (Problems with login)
        - “Alles zum Forum” (Everything about the forum)
        - “Umfragen” (Surveys)
        - “Verbesserungsvorschläge” (Improvement suggestions)
        - “Vorstellungsthread” (Introduction thread)
      - “Netzbetreiber Forum” (Network operator forum)
        - “T-Mobile Forum”
          - “Aktuelle News & Infos von T-Mobile” (Latest news & info from T-Mobile)
          - “T-Mobile Allgemein” (T-Mobile general)
          - “Fragen zu T-Mobile” (Questions about T-Mobile)
    - Checkbox: “Unterforen ebenfalls durchsuchen” (Also search subforums)

**Technical Relevance:**
The interface represents a client-side search engine for a multi-category online forum, likely hosted by or associated with T-Mobile Germany, given the presence of “T-Mobile Forum” in the forum tree. It allows users to perform granular searches across topics, posts, usernames, and specific forum sections, with options to filter by recency, sort results, and choose display format. The hierarchical structure of forums suggests an organized community platform where users can subscribe to specific topics and refine their search accordingly.

**Key Takeaways:**
- Fully localized in German, indicating target audience is German-speaking users.
- Supports both keyword-based and user-based searches.
- Enables advanced filtering via date ranges, minimum answer counts, and sorting preferences.
- Forum hierarchy is explicitly displayed, allowing targeted searches within specific categories or subforums.
- Checkbox option for “Unterforen ebenfalls durchsuchen” implies recursive search capability within forum trees.
- No backend logic or data flow is visible — this is purely a UI representation of search functionality.

## 2. RELATED WORK 2. RELATED WORK

## Content Based Analysis ContentBasedAnalysis

The analysis of user generated content has been done for many years, often using NLP and IR methods. Publications in this area are generally about summarizing discussions in forums [14], [38], [23] and to detect the conversation focus in threaded discussions [15]. An automatic scoring method which rates postings in online discussion forums, based on the value of their contribution has been demonstrated by [40]. Summarization has also been undertaken for blogs [48], microblogs [33] e.g. by sentence extraction [19]. The analysis of user generated content has been done for many years, often using NLP and IRmethods. Publications in this area are generally about summarizing discussions in forums [14], [38], [23] and to detect the conversation focus in threaded discussions [15]. An automatic scoring method which rates postings in online discussion forums, based on the value of their contribution has been demonstrated by [40]. Summarization has also been undertaken for blogs [48], microblogs [33] e.g. by sentence extraction [19].

A recommender system which includes relevance feedback based on brands, product categories and products discussed in shopping forums is shown in [12]. This work addresses the task of identifying product-related discussions in discussion forums. The result is a ranked list of relevant forums. A recommender system which includes relevance feedback based on brands, product categories and products discussed in shopping forums is shown in [12]. This work addresses the task of identifying product-related discussions in discussion forums. The result is a ranked list of relevant forums.

An example of detecting posts which do not belong to the topic (off topic detection) is [41]. They use discriminating terms to describe the topic of a thread. Novelty detection of content on sentence level was done in [47] and on document level in [27]. An example of detecting posts which do not belong to the topic (off topic detection) is [41]. They use discriminating terms to describe the topic of a thread. Novelty detection of content on sentence level was done in [47] and on document level in [27].

Assessing the quality of posts is very interesting in many tasks. A method on a textual base is showed in [8] and on non-textual features in [20]. [10] presents a domain specific comparison of frameworks measuring quality. [45] is an approach for predicting the quality of web forum posts domain independently. A framework for the credibility of posts is introduced in [44]. Assessing the quality of posts is very interesting in many tasks. A method on a textual base is showed in [8] and on non-textual features in [20]. [10] presents a domain specific comparison of frameworks measuring quality. [45] is an approach for predicting the quality of web forum posts domain independently. A framework for the credibility of posts is introduced in [44].

Another analysis task is hotspot detection and forecasting. Feature vectors used for this include the number of posts, the average number of answers in a discussion, the average sentiment polarity score of a post and the percentage of negative and positive posts [26]. An overview in the area of sentiment analysis in different domains is given in [30]. Another analysis task is hotspot detection and forecasting. Feature vectors used for this include the number of posts, the average number of answers in a discussion, the average sentiment polarity score of a post and the percentage of negative and positive posts [26]. An overview in the area of sentiment analysis in different domains is given in [30].

Analyzing the specific properties of emails, like for example thread-initial messages, to get improved archive overviews is shown in [29]. They also used visualizations developed for their purposes.

## Visual Analysis

Narayan and Cheshire enrich the list with different visualizations [28]. They support the opportunity to visualize a forum with a modified histogram to see the activity over time or as a tree visualization to see the concatenation of posts in a forum. A third, based on work of Wattenberg and Millen [42] displays the discussion as sequence of rectangles. Important posts are highlighted with a color map to give the user feedback on positive or negative reader judgments.

[17] combine mining and interactive visualization techniques to analyse online discussions relating to consumer products. They tag messages with the topic they belong to, a relevance score, the polarity and more and apply analysis methods in an interactive way to these data.

Both, Turner et al. [39] and Engdahl et al. [13], illustrate forums using a treemap visualization. Engdahl's work here focused on visualization for a PDA device. [46] presents a possibility to structure posts within a thread using a treemap. [35] focuses on the social relations of a discussion. Different visualizations are used, such as a tree or a treemap.

For e-learning purposes, Giguet and Lucas [16] developed a system to support the tutor. This work aimed to analyse the posts concerning their point in time to see if there was collaborative work or not.

Lam and Donath [24] visualize the activity of discussions and users through moving objects. Discussions are rectangles which move along individually computed curves. The faster the movement the more active is the discussion, whereas the amplitude and frequency of the curve show the actuality.

DifVis [22] represents a thread as a square. The actuality and dimension is mapped on the position and the size, whereas a color coding shows activity, popularity and the duration of a thread.

Our visualization approach was inspired by Seesoft [11] and a visualization of Wikipedia edit sequences [43]. Seesoft is a tool for visualizing lines of code of large software projects; colours show when code was modified. The visualization for the Wikipedia edit sequences shows the history by means of a 'chromogram', a technique which Wattenberg et al. developed and is said to support finding patterns in the long sequences. The FilmFinder [9] has also a related search interface. The layout of ForAVis is inspired by [1]. An application for exploring the sentiment of blogs is shown in [25].

## 3. THE FORAVIS APPLICATION

## 3.1 Structure of Forums and Data

A conventional forum has a logical structure. On top it deals with a main topic, let's say mobile communication or automobiles. In most cases, beneath you will find some categories, also called sub-forums. Within mobile communication forums sub-forums could be: one for internal issues regarding the forum, one for content which belongs to the network operators, one for topics about mobile phones, one for security themes and in most cases one sub-forum which deals with off-topic stuff. Please note that this enumeration is not complete at all. Every sub-forum has different topics as you can see in Figure 2. Each topic includes more or less threads and every thread consists of more or less posts. Posts are the smallest logical structure object in a forum and contain therefore the statement of an author.

Figure 2: Topics in the network operator sub-forum in a mobile communication forum [7].

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000001_c8d62d7020b01e946e0a69972542664a70f213bbd024010f8752437865a81ba9.png)

[Figure Type]: Web Forum Directory Listing (German)

This image displays a screenshot of a German-language web forum directory titled “Netzbetreiber Forum” (Network Operator Forum). It is not a chart, plot, diagram, or scientific illustration — rather, it is a structured list of hyperlinked forum categories related to mobile network operators and telecommunications services in Germany and surrounding regions.

Each entry consists of:
- A small icon (appearing as a document or folder symbol) on the left.
- A bolded forum title followed by the number of viewers (“Betrachter”) in parentheses.
- A descriptive subtitle explaining the forum’s focus.
- Two or more underlined hyperlinks at the bottom of each entry, typically labeled “Tarife” (Plans/Rates) and “News”.

The forums listed are:

1. **T-Mobile Forum** (16 Betrachter)  
   Focus: Topics concerning the German market leader among network operators.  
   Links: T-Mobile Tarife | T-Mobile News

2. **Vodafone Forum** (19 Betrachter)  
   Focus: Forum for the world’s largest mobile network operator.  
   Links: Vodafone Tarife | Vodafone News

3. **E-Plus + Base Forum** (16 Betrachter)  
   Focus: Discussions about Base and the network operator E-Plus.  
   Links: E-Plus Tarife | Base Tarife | E-Plus News

4. **O2 Forum** (37 Betrachter)  
   Focus: Forum for the network operator o2.  
   Links: O2 Tarife | O2 News

5. **Provider der Netzbetreiber** (12 Betrachter)  
   Focus: Other providers such as Debitel, Mobilcom, The PhoneHouse, Sparhandy, etc.  
   Additional note: Includes “Netzbetreiber Österreich & Schweiz” (Network Operators Austria & Switzerland).  
   Links: Provider News | Netzbetreiber Österreich & Schweiz

6. **Mobiles Internet / Mobile Datentarife** (9 Betrachter)  
   Focus: Questions about mobile data rates, Internet USB / Surfsticks.  
   Links: Mobile Datentarife Datentarif News

7. **Prepaidkarten + Discount Anbieter** (29 Betrachter)  
   Focus: Everything around prepaid cards from discounters.  
   Links: Prepaid Tarife Prepaid News

8. **Mobilfunk/GSM** (4 Betrachter)  
   Focus: All topics that do not fit into other GSM-related forums.  
   Links: Mobilfunk News

Key Observations:
- The term “Betrachter” likely refers to “viewers” or “visitors”, indicating current or recent activity levels per forum.
- The structure suggests this is a navigation page from a consumer-focused telecommunications advice website, possibly from the early-to-mid 2000s given the terminology (e.g., “Surfsticks”, “Prepaidkarten”) and design style.
- No mathematical operations, directional flows, or quantitative trends beyond visitor counts are present.
- All text is in German; no English translation is provided within the image.

Takeaway: This is a functional directory of specialized online communities for German mobile network users, organized by operator type, service category, and geographic scope. It serves as a centralized portal for consumers seeking information on tariffs, news, and technical discussions related to mobile telephony.

We crawled nine different mobile communication forums (four are used in the screenshots later [2, 3, 4, 5]) to get data for ForAVis. Since we were only interested in discussions containing content about mobile communication providers, we filtered out all other discussions in a preprocessing step and stored the relevant discussions in an xml format. Thereby, we labeled quotations and used only the tagged descriptions of the emoticons. In a further step, these files were used to compute the sentiment scores as well as word and sentence counts. Finally, we stored the xml-data in a relational database having four tables: discussions, posts, authors and quotations. In the end, this resulted in about 5.000 discussions and approximately 40.000 posts.

## 3.2 Features

Table 1: Features for forum analysis

| Author posts active days duration starter count emoticons shouting   | Post length     | Thread           |
|----------------------------------------------------------------------|-----------------|------------------|
|                                                                      |                 | posts            |
|                                                                      | word length     | author diversity |
|                                                                      | sentence length | starter activity |
|                                                                      | emoticons       | hits             |
| avg text length                                                      | shouting        | last post        |
| avg word length                                                      | thread count    | duaton           |
| avg sentence length                                                  | question        | active days      |
|                                                                      | response time   | acitivity        |
|                                                                      | sentiment       | sentiment        |
| sentiment                                                            |                 | title            |
|                                                                      |                 | provider         |

First a short description how we use the term feature in this work. A forum consists of many posts and threads. How often a thread was clicked by the users is considered as feature in this work. To capture the features of forums, we had to look on different structure levels. Hence, this is not enough for an author analysis, we aditionally created a special feature set for authors which is accessible during the analysis on the post level. Table 3.2 shows an overview of our features. Through combination of different features during the analysis process, we empower the analyst in finding interesting posts, threads and authors. The user interface of the ForAVis-System is shown in 3.3.

## 3.2.1 Quantitative interestingness features Author level

Posts shows the amount of posts from an author. It enables us to detect highly contributing authors in a forum with a lot of experience. Starter count shows how often an author starts a thread. This feature can be interesting if an analyst wants to extract people playing an active role and often initializing discussions in a forum. Avg text length is the average length of the postings of an author. We also considered avg word length and sentence length.

## Post level

With regard to elaborateness the post length is important. Two quantitative linguistic features are the word length and the sentence length.

## Discussion level

Beside post analysis it is also essential to make discussions measurable. Posts shows the amount of posts in a discussion. Another feature is author diversity. Here we calculate how many different authors contributed to a discussion compared to the total amount of posts in the thread. The more people participate in a discussion, the more general the topic of the thread seems to be. Starter activity reflects, if an author who starts the thread contributes in the course of the discussion. If there is high activity of the starter after starting the thread, he is interested in a solution for his problem. Another case could be, that the content of a thread is of high interest, then hits expresses how many users clicked on this discussion.

## 3.2.2 Time dependent interestingness features

## Author level

Active days are days on which the author wrote at least one post. Duration is the time span since registration for the forum until today.

## Post level

In an analysis it could be interesting to see how fast other users write a reply to the previous post. Response time measures the elapsed time, starting from the previous post. Following a controversial contribution, posts could be made within seconds.

## Discussion level

To measure actuality we use last post to see, when the latest post was written. Another closely related time dependent property is the duration of a discussion. Thereby, we measure the time span from the first to the last post. Active days are days, where at least one post is written. Activity contains, how active and lively a discussion is. A discussion is interesting in terms of activity if there are days in time when there was a high appearance of posts. It does not matter, when the discussion was interesting but only that there are days where the thread was extended by posts. Hence, we do not use the duration of a thread for this feature, but we set up the ratio of active days and the overall score of posts in the concerned discussion. The less the ratio, the more activity in terms of posts was concentrated on few activity days.

## 3.2.3 Affective features

## Author level

Emoticons are an obvious source measuring emotional content in posts. Please note, that emoticons only show the sum of emoticons an author used globally in a forum. Here it does not matter, which sentiment the emoticons belong to. However, the polarity of an emoticon plays a role in sentiment, which contains a sentiment score. Here we take the taggings of the emoticons. For example, the tagging looks like "thumbs up" or "thumbs down". They have a higher impact on the sentiment score because they reflect the emotions quite clear and are meaningful even without context information in a post. Furthermore, we used positive and negative word lists to extract positive and negative terms. The lists we used, were developed especially for sentiment analysis in the area of news and blogs [31, 32]. Additionally, we adjusted the lists, e.g. we deleted general used terms and added special terms, to get better results in technical web forums. Furthermore, we paid attention to negations and ignored upper and lower cases, because in web forums people often ignore that. For the sentiment score we take the average of all sentiment scores on the post level written from the same author. Words and sentences where every character is capitalized are used for shouting in online discussion forums. Thus, shouting is a boolean value which tells the analyst if the author writes "loudly" in his postings or not. These posts can be also interesting in an analysis process.

## Post level

The following three features are already introduced in the preceding paragraph. The difference here is, that the scores are features on the post level. So emoticons is the amount of emoticons in a post, sentiment reflects the sentiment score of a post and shouting if there are shouted words or not.

## 3.2.4 Content and other interestingness features Post level

Thread count shows the position of a post in its corresponding thread. Interesting in this respect could be the intention for writing a post e.g. as a reply to a previous post. Hence, in question we store a boolean value if a posting contains a question or not.

## Discussion level

Not only the popularity or chronology are worth being measured. Just the content of a thread provides meaningful information. Therefore, we measure the sentiment of a thread using a sentiment dictionary. Furthermore, we store the provider a user is talking about in the thread, because in many tasks that could be of high impact. Also important: the title of a thread.

## 3.3The ForAVis User Interface

ForAVis was implemented in Java. For functionality and interactivity purposes we used the Prefuse framework [18]. In Figure 3 you see the complete ForAVis user interface. Our system follows the principles of visual data exploration: "overview, zoom and filter, then details on demand" [34]. The anticipated exploration behaviour has three steps: first we want to give the user an overview of the data set. Afterwards, we enable the user to filter the data depending on the task. Since we use Linking &amp; Brushing [21] the user will see immediately the result in the visualization. Now the user is able to see interesting discussions and this can be used as starting point for a further explorative analysis. By clicking on a discussion we show a post frequency visualization, the whole thread segmented in its posts and further details (features and content) in a text field.

## 3.3.1 Main window

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000002_e57e34445a3182f86893a8f0d3cd1aa9af42e758ffe34df7f4e9365f66c4d6e8.png)

[Figure Type]: Data Visualization (Heatmap with Dropdown Menu)

The image displays a large, horizontally oriented heatmap composed of numerous thin horizontal bands. Each band is filled with a color that transitions vertically from dark gray/black at the bottom, through green, yellow, orange, to red at the top. Superimposed on each colored band is a dense pattern of small, dark, vertical lines or symbols, resembling text or code characters, which are difficult to read individually but create a textured appearance across the entire visualization.

Below the heatmap, there is a user interface element, specifically a dropdown menu. The menu has two labeled rows:
- "Layout Order": The selected value in the dropdown is "hits".
- "Color Mapping": The selected value in the dropdown is "activity".

The dropdown list under "Color Mapping" shows several other selectable options, including:
- activity (currently selected)
- posts
- author_activity
- editor_activity
- duration
- continent
- and
- end

The visual content suggests this is a data visualization tool, likely for analyzing large datasets where "activity" is mapped to color intensity (with red indicating high activity and dark gray/black indicating low or no activity). The "Layout Order" being set to "hits" implies the data rows are sorted by the number of hits. The small symbols within the bands may represent individual data points, events, or textual annotations associated with each row of activity. The overall structure indicates an interactive dashboard or analysis panel where users can adjust parameters like layout order and color mapping to explore different aspects of the underlying data.

Figure 4: The main visualization of ForAVis. Two drop down menues enable the user to interact with the visualization. Available features for the layout ordering and the color mapping are: hits, activity, posts, author diversity, starter activity, duration, sentiment, start and end.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000003_95783a19956c0ad8639e1838b02166fb1950099c04d823540ce33a9652ac2cfe.png)

[Figure Type]: This is a data visualization, specifically a heatmap or matrix plot, likely representing a large-scale dataset with categorical or continuous variables encoded by color intensity.

Detailed explanation:
The image displays a rectangular grid composed of numerous small cells arranged in rows and columns. The cells are colored using a gradient scale that transitions from dark gray/black at the bottom to bright yellow at the top, with some cells appearing as intermediate shades of gray or muted yellow. This suggests a quantitative variable mapped to color intensity — darker colors may represent lower values, while brighter yellows indicate higher values.

There are no visible axis labels, legends, titles, or numerical annotations within the image. No text, scale bars, or unit indicators are present. The structure implies a high-dimensional dataset — possibly gene expression levels, pixel intensities in an image, or scores across many samples/features — where each cell corresponds to one observation.

The uniformity of the grid and the smooth transition of color intensity suggest this may be a rendered output from software such as R (ggplot2), Python (matplotlib/seaborn), or specialized bioinformatics tools (e.g., for RNA-seq data). The absence of labels makes it impossible to identify specific variables, sample names, or feature identifiers.

Key takeaways:
- The figure is a color-coded matrix visualization without explicit metadata.
- Color intensity encodes magnitude: low → dark gray; high → bright yellow.
- No axes, legends, or textual annotations are visible — limiting interpretability without context.
- Likely represents a large dataset requiring external documentation or accompanying text for full scientific meaning.
- Technical relevance depends entirely on the source document — could reflect clustering, differential expression, anomaly detection, or other analytical results.

Note: Without additional context or labels, definitive conclusions about the underlying data or its scientific purpose cannot be drawn.

Figure 5: The complete ForAVis user interface in the post mode. Each post of a thread is visible within the horizontal thread bars. The perception of the colours is different compared to the picture above. This is a result of the white spaces between each post item in the visualization.

In thread mode the main visualization (Figures 4 and 3) show each thread in a horizontal bar in a chromogram visualization with heatmap coloring from red to yellow to green to blue. The length of a horizontal bar is proportional to the amount of posts in it. In the post mode the visualization looks like Figure 5. Here each post is visible separately. Due to perception and analysis reasons the coloring of the whole thread remains in the post mode (if a thread is marked, post level information is shown in the detail area). We used a heuristic to align the thread bars to get a filled visualization window. The color mapping is done using three equi-depth bins of the data to align the colors. A legend helps the user to get a feeling for the values behind the colors but we also tried to map the colors preattentively (Choosing hits leads amongst other to red colored threads, which indicate often clicked respectively "hot" discussed topics of high interest in a thread). A tooltip shows the facts of a thread during moving on it with the cursor. The same happens for each post in the post view. The default layout and coloring is set to hits, but two menues enable the user to interact with the system and to change the layout and the color mapping. Possible other features beside hits are activity, posts, author diversity, starter activity, duration sentiment, start and end (Figure 4). The layout ordering always starts in the upper left corner from left to right, like reading text. Hence, the maximum value of the ordering feature is always the first bar in the upper left corner. Accordingly, the smaller values are in the lower right corner or the smallest ones are definitely at the end of the last line in the main visualization. At the beginning of each row in order to support and to alleviate the orientation in the visualization, we show the value of the first bar in this row. In Figure 6 you can see the visualization in thread mode with changed layout ordering (sentiment) and changed color mapping (starter activity) applied.

Figure 3: The complete ForAVis user interface. The main visualization and its menus to change the ordering and coloring in the upper right corner. At the right margin is the filter area and at the bottom of the screen, exactly below the visualization, you can see the detail area with a text field, a thread visualization and a frequency graph.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000004_fa9a73404b7f7dcf1f1d1cdd490ca549b156d22bbc0e49a959fdf28d448f36fe.png)

[Figure Type]: Data Visualization (Heatmap with Integrated Statistical Panels)

This figure is a complex data visualization interface from the software “FerAVis” (visible in the top-left window title), designed for analyzing large-scale forum or social media activity. The central component is a heatmap grid, flanked by statistical summaries and metadata panels.

---

**1. Heatmap Grid (Central Visualization):**

- **Structure**: A rectangular grid composed of thousands of horizontal rows and vertical columns.
- **Color Mapping**: Rows are color-coded along a gradient from red (top) → orange → yellow → green → dark gray/black (bottom). This likely represents temporal progression (e.g., time on y-axis) or intensity/frequency (e.g., number of posts per row).
- **Legend Below Heatmap**:
  - Red square: 54805
  - Yellow square: 1375
  - Green square: 631
  - Black square: 0
  → Indicates that color corresponds to numerical values, possibly representing counts (e.g., number of hits, posts, or activity units) per row.

- **Vertical Bars (Right of Heatmap)**: Six vertical bar charts aligned with the heatmap rows. These appear to represent aggregated metrics per row (e.g., total posts, average sentiment, or hit count). One bar is highlighted with a red box, indicating selection or focus.

- **Scatter Plot (Bottom Right of Heatmap Area)**:
  - X-axis: labeled 0, 100, 200, 300, 400 (likely “Hits” or “Activity Count”)
  - Y-axis: labeled 0, 5, 10 (possibly “Days Active” or “Sentiment Score”)
  - Points: Circles of varying sizes, with one large circle at origin (0,0) and others scattered. One point is marked with a red dot near (0,0).
  → Likely shows correlation between activity volume and another metric (e.g., user engagement or sentiment).

---

**2. Left Panel — Thread Detail View:**

- **Title**: “EDaumenhochE Mobile InternetFlat !”
- **Author**: “von Vodafone”
- **Content Snippet**: German text expressing satisfaction with Vodafone’s mobile internet flat-rate offer (“Hi Gemeinde, das ist ja mehr als cool...”). Mentions price (9,95€/month), device (N95), and positive sentiment (“freut sich”, “macht surfen sogar Spass”).
- **Metadata**:
  - Published: 2007-06-06 14:31:00.0
  - Words: 54
  - Sentiment: 4 (on an unspecified scale, likely 1–5 or 1–10)
  - Author: QuickNick
  - Registered: 27.05.07
  - Publications: 21
  - Days Active: 15

→ This panel displays detailed information for a selected thread/post, including linguistic content, author profile, and sentiment analysis.

---

**3. Right Panel — Aggregated Statistics:**

- **Layout Order & Color Mapping**: Both set to “hits” → suggests the heatmap is colored by hit count.

- **Thread / Post Tabs**: Currently “Post” tab active.

- **Forum Breakdown**:
  - Connect.de: 613
  - Del-Tarife: 317
  - Mobil-Talk: 132
  - Mobilfunk-Talk: 2491

- **Provider Breakdown**:
  - E-Plus: 627
  - O2: 1089
  - T-Mobile: 962
  - Vodafone: 875

- **Posts by Range**:
  - 1–1: 1102
  - 2–4: 1239
  - 5–9: 768
  - 10–19: 323
  - 20–186: 121

- **Hits by Range**:
  - 0–99: 27
  - 100–499: 803
  - 500–999: 1104
  - 1000–54805: 1619

- **Activity by Range**:
  - 1.0–1.9: 2167
  - 2.0–4.9: 1238
  - 5.0–16.0:

Figure 6: ForAVis with changed layout ordering (sentiment) and changed colour mapping (starter activity) of the thread applied. Threads with the worst sentiment score are in the lower right corner or in this case also just in the last line. Red threads reflect a high starter activity, whereas the blue ones show a low starter activity. Yellow and green are amongst red and blue. Figure 6: ForAVis with changed layout ordering (sentiment) and changed colour mapping (starter activity) of the thread applied. Threads with the worst sentiment score are in the lower right corner or in this case also just in the last line. Red threads reflect a high starter activity, whereas the blue ones show a low starter activity. Yellow and green are amongstred and blue.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000005_37352c8779491b7c2d0a1f09352cf154a48e25ce8e550f4740dd8c25fe27058e.png)

[Heatmap]: This figure is a heatmap, a type of data visualization used to represent data values as colors in a two-dimensional grid. The image displays a matrix of colored squares, where each square corresponds to a specific data point.

**Visual Analysis:**
- **Structure:** The heatmap consists of numerous rows and columns, forming a grid-like pattern. Each cell in the grid is filled with a distinct color.
- **Color Palette:** The primary colors observed are green, blue, yellow, and red.
    - **Green:** Appears to be the dominant background color, likely representing a baseline or average value.
    - **Blue:** Represents lower values or negative deviations from the baseline.
    - **Yellow:** Represents higher values or positive deviations from the baseline.
    - **Red:** Represents the highest values or extreme positive deviations.
- **Pattern:** There are no discernible patterns or trends visible in the data distribution. The colors appear randomly distributed across the grid, suggesting a lack of correlation or structure in the underlying data.

**Key Takeaways:**
- The heatmap is a visual representation of a dataset, with colors indicating the magnitude of values.
- The absence of clear patterns suggests that the data may be random or uncorrelated.
- The color scheme (green, blue, yellow, red) is commonly used in heatmaps to represent a range of values, with green often being the neutral point, blue indicating lower values, and yellow/red indicating higher values.

## 3.3.2 Filter area

On the right side of the ForAVis screen you can see the filter area in Figure 3. The available filter options depend on the structure level (Figure 3.2). We give the user the choice to explore the forums on the post or on the thread level. An extract of both filter areas is shown in 7. The filters for authors were integrated in the post filter menu. The option to search for authors is practically an extensive possibility we give to the user to search and explore posts. Additionally, we offer a button, to get a list including the ten most actively contributing authors in the forums. In all cases the implemented technique bases upon Elastic Lists which were introduced by Stefaner et al. [36, 37]. This helps the user to gain insight in the data and its structure. Our intention was to give the user the ability and flexibility to to change his search behaviour in an easy way. The combination of filters on thread or post respectively author level can be chosen freely by the user. All filter options show the user how many data objects will be visualized, if a particular feature is selected. All applied filters immediately update the filters and the main visualization and thereby, all data objects which do not contain any selected feature are faded out. Inversely, you can highlight a region in the main visualization and just this region is visualized in the main window. All the labels of the visualization are adjusted and also the list entries are adapted. In general, the list options which would lead to no result are faded out automatically, too.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000006_ce342fe4aa3bb0cc15adcbd214e7aa96db0a77610b2e4e6dfc35a3d8965998ad.png)

[Figure Type]: Data Visualization (Statistical Summary Dashboard)

This figure presents a dual-column statistical summary dashboard, likely derived from a corpus of online forum discussions or user-generated content. The layout is structured into two vertical panels, each containing multiple categorized metrics with corresponding numerical values. All labels and values are in English.

—

LEFT PANEL:

1. **Thread / Post Tabs**  
   - Two tabbed interface elements labeled “Thread ×” and “Post ×”, suggesting filtering or view modes for aggregated data.

2. **Title Field**  
   - A blank input field labeled “Title”, indicating this may be part of an interactive UI where users can filter by title.

3. **Forum**  
   - Lists four forum categories with associated counts:
     - Connect.de: 613
     - Dsl-Tarife: 317
     - Mobil-Talk: 132
     - Mobilfunk-Talk: 2491
   → *Mobilfunk-Talk dominates with nearly 10x more entries than the next highest.*

4. **Provider**  
   - Mobile network providers with post/thread counts:
     - E-Plus: 627
     - O2: 1089
     - T-Mobile: 962
     - Vodafone: 875
   → *O2 leads, followed closely by T-Mobile; Vodafone and E-Plus trail.*

5. **Posts**  
   - Distribution of posts per thread (or similar unit):
     - 1–1: 1102
     - 2–4: 1239
     - 5–9: 768
     - 10–19: 323
     - 20–186: 121
   → *Peak activity in 2–4 posts per thread; long-tail distribution toward higher post counts.*

6. **Hits**  
   - Page view or hit counts per item:
     - 0–99: 27
     - 100–499: 803
     - 500–999: 1104
     - 1000–54805: 1619
   → *Highly skewed: 1619 items received >1000 hits; only 27 had <100 hits.*

7. **Sentiment**  
   - Single sentiment range:
     - -110 to -4: 606
   → *All sentiment values are negative, ranging from moderately to severely negative.*

—

RIGHT PANEL:

1. **Thread / Post Tabs**  
   - Same as left panel: “Thread ×” and “Post ×”.

2. **Author > Button**  
   - Interactive element suggesting author-level filtering or expansion.

3. **Sentiment**  
   - Multiple sentiment ranges with counts:
     - -33 to -5: 224
     - -4 to -2: 1581
     - -1 to 1: 12764 ← *Dominant category*
     - 2 to 4: 2929
     - 5 to 28: 628
   → *Neutral sentiment (-1 to 1) accounts for ~50% of total; strong tail toward positive sentiments (2–4 and 5–28).*

4. **Response Time**  
   - Time intervals (likely seconds or minutes) with counts:
     - 0–0: 3590
     - 1–5: 902
     - 6–60: 3584
     - 61–1440: 6489
     - 1441–2317712: 3561
   → *Bimodal distribution: peak at 0–0 (instant responses) and 61–1440 (moderate delay); extreme outliers up to ~2.3 million units.*

5. **Emoticons**  
   - Count of emoticon usage per range:
     - 0–0: 14746 ← *No emoticons used*
     - 1–2: 3162
     - 3–9: 214
     - 10–17: 4
   → *Overwhelming majority (14746) contain zero emoticons; steep drop-off beyond 2.*

6. **Shouting**  
   - Boolean flag indicating shouting behavior:
     - true

All the introduced techniques guide fast to exploration results. During the exploration process the fast visual feedback supports the user in finding patterns and interesting discussions or articles.

To make the search process more effective we also give the possibility to search for terms in a free text field. On discussion level the search is applied to the titles of discussions, on post level to the content of articles. The result also affects the visualization and the lists in order to give the user fast feedback.

## 3.3.3 Detail area

After clicking an object in the main window the whole thread is displayed in the detail area. In Figure 3 at the lower boundary and in Figure 9 you can see the components of the detail view. It consists of a text field for showing posts and other intersting features belonging to this post. In the text of the post the sentiment words are highlighted. Aditionally, you can see the author, when he registered for the forum, how many publications he has done, how many acitve days he has, his average sentiment. Furthermor, the word count per post and word count per sentence of his postings. Belonging the chosen post the following features are displayed: when it was published, how long the post is and its sentiment.

Also in the detail view we provide a visualization which is closely related to conversation thumbnails [42]. Each rectangle represents a posting coloured in greyscales. The darker the color, the more negative the sentiment of the posting. Since the colormap of the main visualization is not static associated with the sentiment score, we decided to use stati-

· ··

Figure 7: Incomplete filter area of ForAVis: on the left side you can see filters for the thread view, on theright side for post view.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000007_6365bf7a56295cea648afd2cc632335620e97626f1b91c73ce6c9d894a479343.png)

[Figure Type]: Data Visualization (Scatter Plot with Color Mapping)

This figure is a scatter plot visualizing data points distributed across a two-dimensional space, where each point represents an observation or event. The horizontal axis appears to represent time or sequence (implied by the layout order “hits”), while the vertical axis likely represents some metric such as intensity, frequency, or position — though no explicit label or unit is provided.

Key visual elements:

- **Data Points**: Represented as small colored rectangles (mostly yellow-orange, with some red/brown), scattered irregularly across the plot area. Their positions suggest variability in both dimensions.
  
- **Color Mapping**: A legend at the bottom indicates that color corresponds to “sentiment” values. The color bar labeled “sentiment” ranges from -110 to -4, with a gradient from orange (lower sentiment) to blue (higher sentiment). Most points are orange/yellow, indicating predominantly negative sentiment values near the lower end of the scale.

- **Layout Order**: Labeled “hits”, suggesting the horizontal axis may represent hit count, occurrence frequency, or temporal sequence of events.

- **Duration Legend**: A separate legend box labeled “Duration” shows a range of 0.0–1.9 (units unspecified), with a value of 362 associated with this range. This may indicate the total number of observations falling within this duration window, or perhaps a cumulative count.

- **Sentiment Legend**: Shows a range of -110 to -4, with a value of 362 again noted — possibly indicating the total number of data points mapped to this sentiment range, or a sum/aggregation metric.

Quantitative Observations:

- Total data points: Not explicitly counted, but visually numerous and densely clustered in the lower half of the plot.
- Sentiment distribution: Heavily skewed toward negative values (-110 to -4), with very few points approaching neutral or positive sentiment.
- Duration range: Fixed at 0.0–1.9, suggesting all plotted events fall within this narrow temporal or magnitude window.
- No confidence intervals, error bars, or statistical summaries are visible.

Technical Relevance:

This visualization likely originates from a text analysis, social media monitoring, or sentiment tracking system where “hits” refer to user interactions, mentions, or events, and “sentiment” reflects the emotional tone associated with each. The color mapping allows quick identification of sentiment polarity, while the spatial distribution reveals clustering patterns — for example, higher density in certain regions may indicate periods of intense activity or concentrated negative sentiment.

The repeated value “362” under both “Sentiment” and “Duration” legends suggests either:
- A total count of 362 data points analyzed,
- Or a specific aggregate statistic (e.g., total sentiment score or total duration sum) derived from the dataset.

No axis labels with units are present, limiting precise quantitative interpretation without additional context. However, the structure implies a focus on correlating event frequency (“hits”) with sentiment polarity over a constrained duration window.

In summary, this is a sentiment-scatter plot with color-coded sentiment values, showing a predominance of negative sentiment across a set of 362 events occurring within a duration range of 0.0–1.9, with no clear trend or pattern discernible beyond general clustering in the lower-left region of the plot.

Figure 8: Applied Filters in action: 362 threads are shown with bad sentiment and a very short duration (the background colouring of the list entries has nothing in common with the colours in the visualization, but designates the applied filters). The layout ordering shows hits, the color mapping the sentiment of the threads.

Figure 9: The components of the detail view. It consists of a text field, a discussion visualization and line graph to show the activity of the thread measured in postings per day.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000008_e5250b919ca3d9ac2a0cc6921684ed48a669ceaf4edfe41a15783ad0f05a7e65.png)

[Figure Type]: Data Visualization (Bar Chart with Line Overlay)

This figure presents a composite data visualization consisting of six vertical stacked bar charts on the left and a line graph with circular markers overlaid on the right. The entire layout appears to be part of a web-based interface, likely from an early 2000s platform given the design aesthetics and metadata.

Left Section — Stacked Bar Charts:
- There are six distinct vertical bars, each composed of multiple horizontal segments of varying shades of gray (from light to dark).
- The bars vary in total height and segment composition, suggesting they represent categorical or ordinal data grouped into bins.
- No axis labels, units, or legend are visible for these bars; however, their structure implies they may represent frequency distributions, proportions, or time-series aggregations across categories.
- The first bar on the far left has a wider top segment compared to others, possibly indicating a different scale or weighting.

Right Section — Line Graph:
- A single continuous line connects circular data points, forming a jagged trajectory.
- The line begins with a sharp upward spike, followed by several oscillations, then flattens near the baseline before showing minor fluctuations at the end.
- The y-axis is unlabeled but includes tick marks; the x-axis is also unlabeled but spans horizontally across the plot area.
- The highest point occurs early in the sequence, followed by a steep drop, then moderate rebounds.

Metadata Panel (Top Right):
- Published: 2007-06-06 14:38:00.0
- Words: 54
- Sentiment: 4
- Author: QuickNote
- Registered: 27.05.07
- Publications: 21
- Days Active: 15
- Sentiment: 0.0 (contradicts earlier “Sentiment: 4” — possible error or different metric)
- Words_per_Post: 53.333332
- Words_per_Entry: 1.41398

Text Content (Top Left):
- Title: “Erinnerungen: Mobile InternetFlat!”
- Subtitle: “von Vodafone”
- Body text (German): “26 Gerüchte, das ist ja mehr als cool. Für 9,95€/mond, wenn Internet / nicht nur WAP hier auch mal. Da freut sich ja man. Hier, denn mit meinem 105 macht man ja sogar Spass ...”

Interpretation:
- The visualization likely represents sentiment analysis or engagement metrics over time for a mobile internet service promoted by Vodafone.
- The stacked bars may indicate daily or weekly sentiment scores broken down by intensity (e.g., positive/neutral/negative), while the line graph could show cumulative sentiment or activity volume.
- The metadata suggests this is a blog post or forum entry from June 2007, authored by “QuickNote,” discussing rumors about Vodafone’s mobile internet pricing and features.
- The contradiction between “Sentiment: 4” and “Sentiment: 0.0” may reflect different calculation methods or a UI bug.
- The phrase “mit meinem 105 macht man ja sogar Spass” references the Nokia 105, a basic phone model, implying humorous or ironic commentary on the service’s accessibility or limitations.

Key Takeaways:
- The visualization combines categorical (stacked bars) and temporal (line graph) data without explicit labeling, requiring contextual inference.
- Metadata provides critical context: publication date, author, word count, and sentiment metrics — though some values appear inconsistent.
- The content reflects early mobile internet marketing discourse, blending technical specs with user experience commentary.
- The visual design is characteristic of early web analytics dashboards, possibly from a platform like Blogger or a custom CMS.

Note: Due to low resolution and lack of axis labels, exact numerical values for the bars and line cannot be determined. All interpretations are based on structural patterns and accompanying text.

cally greyscales for the sentiment in detail view. The height of the rectangle is proportional to the number of words of the posting. Unlike the representation in the main window, the discussion is visualized vertically in the detail view. Two reasons led us to this design: on the one hand postings in internet forums are displayed in vertical lists, separated on consecutive pages, on the other the user has the possibility to scroll through the entire thread, what improves the interaction with the tool and the usability. A marked posting is drawn to a larger scale.

The second visualization in the detail view shows a line graph. It indicates the frequency of posts in time since the start of the thread. On the x-axis we display the duration of the discussion and on the y-axis the number of posts to illustrate the activity. In addition, the circle size on the graph is also proportional to the sum of postings at this time. Linking &amp; Brushing [21] helps the user to explore the thread in an intuitive way. If the user selects a post in the detailed thread visualization, the corresponding circle on the frequency graph is colored in red. Supplementary, all posts belonging to this day get a red frame. These changes also happens, if the user choose a post item in the main visualization. The content of the accordant post appears in the textfield, where the titel is shown on top.

## 4. SCENARIOS IN MOBILE COMMUNICATION FORUMS

In this section we provide three concrete example scenarios to demonstrate how our application, ForAVis can be used for different analysis tasks. Our dataset consists of the public content of nine mobile communication forums. Since we have real data, we present stakeholder scenarios in these forums. Here we mention users, companies and forum operators respectively forum moderators. Furthmore, we identify another application areas where ForAVis could be used. Although the scenarios are based on real data, they are completely fictitious.

## 4.1 Users Perspective

## Tom wants to have a new mobile phone contract

Tom is searching for a new contract with a mobile communication provider. He is a student and therefore he is able to get special student conditions. Tom started to search for a contract on the various websites of the providers. But it is not that easy to find a suitable contract due to multiple contract options. On some websites he did not even find the possibility for a student contract. This led him to use ForAVis for further exploration of user experiences and for discussions concerning student contracts. First he typed in the phrase 'student' in the search text field on the thread level in the filter area. The result are 28 discussions with respect to 'student' in their title. In the filter area he chose one provider after the other. First he began with the provider E-Plus and sorted the 4 threads according to their sentiment and mapped hits on color. He found quickly one discussion with bad sentiment and many hits which told him, that E-Plus suspended the possibility for students to get a cheaper contract and additional bonuses.

He continued and selected another provider O2, where he found 16 threads having 'student' in the title. Clicking through the discussions quickly he recognized, that O2 obviously still have contracts for students. Taking a look at the lower end of the main visualization (the layout ordering is still sentiment) he found out, that the discussion with the worst sentiment was only about not finding a student option on the website. That does not matter for him, because through ForAVis it was quickly clear for him that O2 offers this product and the discussion did not have poor sentiment regarding O2 or the contract conditions. In addition, he also applied the filter for hits. He only wanted to see discussions with more than 1000 hits. The result set consisted of seven threads. Through this he discovered, that one thread, started on Nov. 10th 2007, discussed a voucher to get 150 SMS instead of 100 SMS, which was obviously good to know.

## 4.2 Companies Perspective

## Do we have trouble...

which we do not know yet? This could be the first question and a starting point for a company using ForAVis. For example, T-Mobile, a German mobile communication provider, could search for threads in the T-Mobile sub-forum. There are 962 threads. The layout ordering and color mapping stay in the default alignment hits. The company is keen to find out new issues for T-Mobile posts and hence the filters are set to include the posts with bad sentiment dedicated (another option can be applying emoticons). Only threads with one author are selected. In the end 45 discussions are found to have been started with a really negative posting. Finally, the hits filter selects only discussions having more than 1000 hits. The outcome of this filtering step is 12 discussions. To use the space more efficiently for the visualization the analyst could arrange the discussions in a sequence filling the whole visualization area. The results could help the company to discover rumors early on and also issues they are not aware of.

## Which product is missing in our portfolio?

What do people like from other providers. What is popular with the community? These are interesting questions for further analysis. Assume that T-Mobile wants to know why people like Vodafone. They apply "Vodafone" in the Provider filter, the best sentiment category in the sentiment filter and discussions having more than 1000 hits. The results are 233 discussions. Both, the layout ordering and color mapping is still in the default alignment hits. The top three threads out of four have 41, 31 and 17 postings. To explore these discussions the analyst uses the detail view, to get an impression of the content: all these threads deal with Vodafone products (Figure 11).

Table 2: 3 discussions with bad sentiment for T-Mobile. These discussions can be also seen at the end of the visualization.

| Title                                               |   Sentiment |   #Hits |   #Authors |
|-----------------------------------------------------|-------------|---------|------------|
| "Withdrawal = mobil more expensive"                 |         -11 |    1183 |          1 |
| "iPhone: 4000 Euro invoice despite Complete-M-Rate" |          -7 |    4611 |          1 |
| "T-mobile discontinue providing t-email"            |          -5 |    3390 |          1 |

Figure 10: Tom is searching for a new contract: the result set of his analysis consists of seven threads.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000009_86677aff3b7cb0681123b037dbb85c0ed75bfef3452be4b8f4868a23c9897e27.png)

[Figure Type]: Data Visualization (Scatter Plot with Metadata Panels)

This figure presents a scatter plot visualization of forum posts, overlaid with metadata panels and legend indicators. The plot maps individual posts as colored rectangular markers in a 2D space, likely representing dimensions such as sentiment (vertical axis) and word count or activity level (horizontal axis). Each marker’s color corresponds to a category defined in the legend at the bottom center: red (54805), yellow (1375), green (631), and gray (0). These numbers likely denote counts of posts or aggregated metrics per category.

The vertical axis is labeled with numerical values ranging from -0.5 to 2.0, suggesting a normalized or scaled metric—possibly sentiment score or normalized frequency. The horizontal axis lacks explicit labels but appears to represent an ordinal or continuous variable, possibly post ID, time index, or another quantitative feature.

Three distinct clusters of markers are visible:
- A single yellow marker near (-0.4, 0.8)
- Two small yellow markers near (0.0, -0.3) and (0.0, -0.5)
- One gray marker near (0.0, 0.2)
- One long horizontal yellow bar near (1.5, 1.8), possibly indicating a high-value outlier or aggregated group
- A large gray rectangular block near (0.0, 0.0) with two vertical gray bars extending downward, suggesting a dense cluster or grouped data point

Below the main plot, a text panel displays metadata for a selected item:
- Published: 2007-11-10 17:35:00.0
- Words: 34
- Sentiment: 0
- Author: null

To the left, a scrollable text box contains German text discussing special conditions for students, soldiers, and party members, mentioning free SMS offers and PDF availability—suggesting this is a forum post about promotional or policy-related content.

On the right side, two vertical panels provide filtering and aggregation controls:
- “Thread” and “Post” tabs indicate view modes.
- Under “Forum,” forums listed include “Connect.de,” “Dol-Tante,” and “Mobilfunk-Talk,” each with associated post counts (1, 1, 5 respectively).
- Under “Provider,” “02” is highlighted in orange with count 7, suggesting provider filtering.
- “Posts” section shows ranges: 1–1 (1 post), 2–4 (2 posts), 5–9 (2 posts), 10–19 (2 posts).
- “Hits” section highlights range “1000–54805” with count 7, likely referring to view counts or engagement metrics.
- “Activity” shows range “1.0–1.9” with count 1.
- “Author Discussion” is partially visible at the bottom.

The interface suggests this is a tool for analyzing online forum discussions, allowing users to filter by forum, provider, post length, sentiment, and activity level, while visualizing distribution patterns via scatter plot.

Key takeaways:
- The visualization enables multi-dimensional exploration of forum data through interactive filtering and spatial mapping.
- Sentiment is quantified on a scale from -0.5 to 2.0, with most posts clustered near zero.
- Word counts vary significantly, with one post having 34 words and others potentially much larger (as suggested by the “1000–54805” hit range).
- The system supports granular analysis by provider, forum, and post activity, useful for identifying trends or anomalies in user-generated content.
- The presence of German text indicates the dataset originates from a German-language forum, possibly related to telecommunications or consumer services.

No speculation beyond visual evidence is made; all elements are directly observable and labeled within the figure.

## 4.3 Forum Operators Perspective

Searching for new moderator candidates

The task of a moderator is to guarantee for the code of conduct in a forum and to pay attention that the community members are on familiar terms in communicating with each other. So the post level is the relevant one here for this task. The analyist is therefore searching for a frequent author with positive sentiment scores in his posts which could indicate friendliness. Also a moderator should not shout, hence shouting has to be false. An interesting observation outside the visualization can bedone: the authorlistin the filter area shows the ten most contributing authors. Within these authors wefound acandidate named"Matzezetel"with the amount of 17 contributions. But the webmaster is leader of the list: 71 posts remain after filtering on the highest sentiment level.

## Detractive posts and authors

When the new moderator is found he can do his job using ForAVis. Ultimately, the task for him is to find detractive posts and their authors. Trying the combination of shouting and sentiment led to no results. In order to make a deeper analysis, the moderator would like tohave more features to solve this task.

## 5. CONCLUSIONS

We presented an interactive visual analysis tool for exploring user generated discussion boards. All the data we used is publicly available. The visualization and the possibility to combine almost all features on different levels give great flexibility to the analyst in different search and exploration tasks. Our fictive scenarios showed application examples for ForAVis. The presented tool could be also helpful in other monitoring tasks, for example with respect to security issues and in other communication applications such as chatrooms. For another applications and tasks and for a deeper analysis of forums e.g. out of topic detection, more advanced features are needed, which take for example linguistic features in account. But also obvious features should be implemented like e.g. the distribution of sentiment on the post level in the main visualization. We have also not considered another structures such as dialog conversations which often occur in forums.

In the future we want to integrate more metrics and data mining methods in the analysis. A user study for further evaluation purposes is considered.

## 6. REFERENCES

[1] Bar code in the light spectrum of a star. Geo Magazin – Is there anyone else?, (6):84–102, June 2010.

....

Figure 11: Why people like Vodafone: applied filter 'Vodafone', the best sentiment category anddiscussions having more than 1000 hits. The results are 233 discussions. Both, the layout ordering and color mapping still display the default alignment hits. The first post of the first thread is shown in the detailed view.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Wanner2011_artifacts/image_000010_16c569ca7de66899f133a9eb61ccf038bc913c6ba81fa00277de9a3a8c0b424b.png)

[Figure Type]: Data Visualization (Interactive Dashboard for Mobile Forum Activity Analysis)

This figure presents a complex, multi-panel interactive dashboard designed to visualize and analyze activity on a mobile internet forum, specifically focusing on Vodafone-related discussions. The interface integrates temporal, categorical, and quantitative data across several synchronized views.

**Panel 1: Main Temporal Activity Map (Top Center)**
- **Layout**: A horizontal timeline (x-axis) overlaid with a vertical axis representing post IDs or thread identifiers (y-axis, labeled numerically from ~100 to ~1600).
- **Data Representation**: Colored rectangular blocks represent individual posts or threads, color-coded by a metric (likely number of hits or activity level), as indicated by the legend below:
  - Red: 54805
  - Yellow: 1375
  - Green: 631
  - Black: 0
- **Trend**: Activity is sparse at the beginning (lower y-values) and becomes denser toward the middle and upper sections, indicating increased posting activity over time or across thread IDs. The distribution is non-uniform, with clusters of high-activity (yellow/red) posts interspersed with low-activity (black/green) ones.

**Panel 2: Thread/Provider Breakdown (Right Sidebar)**
- **Thread Categories**:
  - "Dsl-Talk": 14 posts
  - "Mobil-Talk": 3 posts
  - "Mobilfunk-Talk": 141 posts
- **Provider Filter**: Currently selected is "Vodafone" (highlighted in orange), showing 235 total posts under this provider.
- **Post Distribution by Range**:
  - Posts 1–1: 32
  - Posts 2–4: 78
  - Posts 3–9: 47
  - Posts 10–19: 20
  - Posts 20–196: 0
- **Hits Metric**:
  - Range 1000–54805: 235 (matches Vodafone post count, suggesting these are the most active/high-hit posts)
- **Activity Levels**:
  - 1.0–1.9: 147
  - 2.0–4.9: 77
  - 5.0–16.0: 9
- **Author Dispersion**:
  - 0.1–0.4: 29
  - 0.5–0.7: 54
  - 0.8–1.0: 150

**Panel 3: Detailed Post View (Bottom Left)**
- Displays a single selected post:
  - Title: "EDaumenhochE Mobile InternetFlat!"
  - Author: QuickNick
  - Published: 2007-06-06 14:31:00.0
  - Words: 54
  - Sentiment: 4
  - Registered: 27.05.07
  - Publications: 21
  - Days Active: 15
- Content snippet: German text praising Vodafone’s mobile internet flat rate offer, mentioning cost savings and device compatibility (N95).

**Panel 4: Author Activity Timeline (Bottom Center)**
- Vertical bars represent authors’ activity over time (likely days or weeks).
- Each bar contains segmented colors corresponding to the main legend (red/yellow/green/black), indicating varying levels of activity per author.
- One bar is highlighted in pink, possibly indicating the selected author (QuickNick).

**Panel 5: Author Network/Dispersion Graph (Bottom Right)**
- A circular node-link diagram showing relationships or dispersion among authors.
- Nodes vary in size (possibly representing activity volume or influence).
- One large node connected to smaller nodes via lines, suggesting a central or highly active author influencing others.
- Axis labels suggest numerical scaling (e.g., 0, 100, 200, 400, 600), though exact units are not specified.

**Top Controls**:
- Layout Order: “hits”
- Color Mapping: “hits”
- Thread/Post tabs allow switching between different aggregation views.

**Key Takeaways**:
- The system enables granular analysis of mobile forum activity, filtering by provider (Vodafone), thread type, and temporal ranges.
- High correlation between “hits” and post count for Vodafone (235 posts, 235 hits in top range) suggests strong engagement.
- Author dispersion metrics indicate a skewed distribution: 150 authors fall in the 0.8–1.0 range (

- [2] Mobile communication forum on www.connect.de, 2010. http://community.magnus.de/forum/f353/as retr. in Jan., 2010.
2. treemaps to visualize threaded discussion forums on PDAs. InCHI'05 extended abstracts on Human factors in computing systems, pages 1355–1358. ACM, 2005.
- [3] Mobile communication forum on www.dsl-tarife.de, 2010. http://www.dsl-tarife.de/ as retr. in Jan., 2010.
- [5] Mobile communication forum on www.mobilfunk-talk.de,2010. http://www.mobilfunk-talk.de/as retr. in Jan., 2010.
- [4] Mobile communication forum on www.mobil-talk.de, 2010. http://www.mobil-talk.de/ as retr. in Jan., 2010.
- [6] mobilfunk-talk, 2010. http://www.mobilfunk-talk.de/search.php as retr. on Nov.24, 2010.
- [7] mobilfunk-talk, 2010. http://www.mobilfunk-talk.de as retrieved on Nov. 24, 2010.
- [8] E. Agichtein, C. Castillo, D. Donato, A. Gionis, and G. Mishne. Finding high-quality content in social media. In Proceedings of the international conference on Web search and web data mining, pages 183–194. ACM, 2008.
- [9] C. Ahlberg and B. Shneiderman. Visual information seeking using the filmfinder. In Conference companion on Human factors in computing systems, CHI '94, pages 433–434, New York, NY, USA, 1994. ACM.
- [10] K. Chai, V. Potdar, and T. Dillon. Content Quality Assessment Related Frameworks for Social Media. Computational Science and Its Applications-ICCSA 2009, pages 791–805, 2009.
- [11] S. Eick, J. Steffen, and E. Eric Jr. S. 1992. Seesoft – a tool for visualizing line oriented software statistics. IEEE Transactions on Software Engineering, 18(11):957–968.
- [14] R. Farrell. Summarizing electronic discourse. Intelligent Systems in Accounting, Finance &amp; Management, 11(1):23–38, 2002.
- [15] D. Feng, E. Shaw, J. Kim, and E. Hovy. Learning to detect conversation focus of threaded discussions. In Proceedings of the main conference on Human Language Technology Conference of the North American Chapter of the Association of Computational Linguistics, pages 208–215. Association for Computational Linguistics,2006.
- [16] E. Giguet and N. Lucas. Creating discussion threads graphs with Anagora. In Proceedings of the 9th international conference on Computer supported collaborative learning-Volume 1, pages 616–620. International Society of the Learning Sciences, 2009.
- [17] N. Glance et al. Deriving marketing intelligence from online discussion. In KDD '05: Proceedings of the eleventh ACM SIGKDD international conference on Knowledge discovery in data mining, pages 419–428. ACM, 2005.
- [18] J. Heer, S. Card, and J. Landay. prefuse: a toolkit for interactive information visualization. In CHI '05: Proceedings of the SIGCHI conference on Human factors in computing systems, pages 421–430. ACM, 2005.
- [19] M. Hu, A. Sun, and E. Lim. Comments-oriented blog summarization by sentence extraction. InProceedings of the sixteenth ACM conference on Conference on information and knowledge management, pages 901–904. ACM, 2007.
- [12] J. Elsas and N. Glance. Shopping for Top Forums: Discovering Online Discussion for Product Research. 2010.
- [13] B. Engdahl, M. Köksal, and G. Marsden. Using
- [20] J. Jeon, W. Croft, J. Lee, and S. Park. A framework to predict the quality of answers with non-textual features. In Proceedings of the 29th annual
21. international ACM SIGIR conference on Research and development in information retrieval, pages 228–235. ACM, 2006.
- [21] D. Keim. Information visualization and visual data mining. IEEE transactions on Visualization and Computer Graphics, 8(1):1–8, 2002.
- [22] B. Kim and P. Johnson. Graphical interface for visual exploration of online discussion forums. In SYSTEMICS, CYBERNETICS AND INFORMATICS, volume 4, pages 43–47, 2006.
- [23] M. Klaas. Toward indicative discussion fora summarization. Technical report, University of British Columbia, 2005.
- [24] F. Lam and J. Donath. Seascape and volcano: visualizing online discussions using timeless motion. In CHI'05 extended abstracts on Human factors in computing systemns, pages 1585–1588. ACM, 2005.
- [25] H. Lee, P. Ferguson, N. O'Hare, C. Gurrin, and A. F. Smeaton. Integrating interactivity into visualising sentiment analysis of blogs. 2010.
- [26] N. Li and D. Wu. Using text mining and sentiment analysis for online forums hotspot detection and forecast. Decision Support Systems, 48(2):354–368, 2010.
- [27] X. Li and W. Croft. An information-pattern-based approach to novelty detection. Information Processing Management, 44(3):1159–1188, 2008.
- [28] S. Narayan and C. Cheshire. Not Too Long to Read: The tldr Interface for Exploring and Navigating Large-Scale Discussion Spaces. In System Sciences (HICSS), 2010 43rd Hawaii International Conference on, pages 1–10. IEEE, 2010.
- [29] P. Newman. Exploring discussion lists: steps and directions. In Proceedings of the 2nd ACM/IEEE-CS joint conference on Digital libraries, pages 126–134. ACM, 2002.
- [30] B. Pang and L. Lee. Opinion mining and sentiment analysis. Foundations and Trends in Information Retrieval, 2(1-2):1–135, 2008.
- [31] R. Remus, G. Heyer, and K. Ahmad. Sentiment in German language news and blogs, and the DAX. Text Mining Services 2009, pages149–158, 2009.
- [32] R. Remus, U. Quasthoff, and G. Heyer. SentiWS-a publicly available German-language Resource for Sentiment Analysis, 2010.
- [33] B. Sharifi, M. Hutton, and J. Kalita. Experiments in microblog summarization. In IEEE International Conference on Social Computing / IEEE International Conference on Privacy, Security, Risk and Trust, 2010.
- [34] B. Shneiderman. The eye have it: A task by data type taxonomy of information visualizations. Visual Languages, 2006.
- [35] M. Smith and A. Fiore. Visualization components for persistent conversations. In Proceedings of the SIGCHI conference on Human factors in computing systems, pages 136-143. ACM, 2001.
- [36] M. Stefaner and B. Muller. Elastic lists for facet browsers. In Database and Expert Systems Applications, 2007. DEXA'07. 18th International Conference on, pages 217–221. IEEE, 2007.
- [37] M. Stefaner, T. Urban, and M. Seefelder. Elastic lists
39. for facet browsing and resource analysis in the enterprise. In 19th International Conference on Database and Expert Systems Application, pages 397–401. IEEE, 2008.
- [38] A. Tigelaar, R. OP DEN AKKER, and D. Hiemstra. Automatic summarisation of discussion fora. Natural Language Engineering, 16(02):161–192, 2010.
- [39] T. Turner, M. Smith, D. Fisher, and H. Welser. Picturing Usenet: Mapping computer-mediated collective action. Journal of Computer-Mediated Communication, 10(4):7, 2005.
- [40] N. Wanas, M. El-Saban, H. Ashour, and W. Ammar. Automatic scoring of online discussion posts. In Proceeding of the 2nd ACM workshop on Information credibility on the web, pages 19–26. ACM, 2008.
- [41] N. Wanas, A. Magdy, and H. Ashour. Using automatic keyword extraction to detect off-topic posts in online discussion boards, 2009.
- [42] M. Wattenberg and D. Millen. Conversation thumbnails for large-scale discussions. In CHI'03 extended abstracts on Human factors in computing systems, pages 742–743. ACM, 2003.
- [43] M. Wattenberg, F. Viégas, and K. Hollenbach. Visualizing activity on wikipedia with chromograms. Human-Computer Interaction-INTERACT 2007, pages 272–287, 2010.
- [44] W. Weerkamp and M. De Rijke. Credibility improves topical blog post retrieval. ACL-08: HLT, pages 923-931, 2008.
- [45] M. Weimer and I. Gurevych. Predicting the perceived quality of web forum posts. In Proceedings of the 2007 Conference on Recent Advances in Natural Language Processing, RANLP, volume 2007, 2007.
- [46] K. Yee and M. Hearst. Content-Centered Discussion Mapping. Online Deliberation 2005/DIAC-2005.
- [47] Y. Zhang and F. Tsai. Combining named entities and tags for novel sentence detection. In Proceedings of the WSDM'09 Workshop on Exploiting Semantic Annotations in Information Retrieval, pages 30–34. ACM, 2009.
- [48] L. Zhou and E. Hovy. On the summarization of dynamically introduced information: Online discussions and blogs. In Proceedings of AAAI-2006 Spring Symposium on Computational Approaches to Analyzing Weblogs, Stanford, CA, 2006.