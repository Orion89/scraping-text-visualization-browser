## The Royal Birth of 2013:

## Analysing and Visualising Public Sentiment in the UK Using Twitter

Vu Dung Nguyen, Blesson Varghese a and Adam Barker a

Big Data Laboratory (http://bigdata.cs.st-andrews.ac.uk) School of Computer Science, University of St Andrews St Andrews, Fife, UK KY16 9SX Email: {vdn, varghese, adam.barker}@st-andrews.ac.uk

Abstract-Analysis of information retrieved from microblogging services such as Twitter can provide valuable insight into public sentiment in a geographic region. This insight can be enriched by visualising information in its geographic context. Two underlying approaches for sentiment analysis are dictionarybased and machine learning. The former is popular for public sentiment analysis, and the latter has found limited use for aggregating public sentiment from Twitter data. The research presented in this paper aims to extend the machine learning approach for aggregating public sentiment. To this end, a framework for analysing and visualising public sentiment from a Twitter corpus is developed. A dictionary-based approach and a machine learning approach are implemented within the framework and compared using one UK case study, namely the royal birth of 2013. The case study validates the feasibility of the framework for analysis and rapid visualisation. One observation is that there is good correlation between the results produced by the popular dictionary-based approach and the machine learning approach when large volumes of tweets are analysed. However, for rapid analysis to be possible faster methods need to be developed using big data techniques and parallel methods.

Keywords-sentiment analysis; public opinion; aggregate sentiment; dictionary-based approach; machine learning; Twitter; royal birth

## I. INTRODUCTION

Microblogging services such as Twitter have become an important platform for facilitating social interactions in modern society. As demonstrated by recent events such as the Arab Spring and the Occupy Wall Street movements, these platforms can be used to convey powerful ideas and allow the general population to follow such events in real-time. The information posted on these platforms is a rich resource for obtaining insights into the sentiment of the general public. The retrieval and analysis of such information is often referred to as sentiment analysis or opinion mining.

Traditional methods for understanding public sentiment are questionnaires, surveys and polls which are extremely limited in a number of ways. Firstly, they attract limited participation, and therefore, the sample is not a sufficient representation of the public. Secondly, they are costly to deploy and cannot be used on-the-fly without well laid out logistical plans. Thirdly, they cannot gather the sentiment as an event is unfolding. For example, using traditional methods the sentiment of the people participating in the Occupy Wall Street movement could perhaps be gathered only after the event had finished.

a Corresponding authors

Currently, Twitter with more than half a billion users is being used as a source for retrieving information. Twitter provides free information through an interface in the form of a stream. Analysis of this information has led to a variety of research. Examples include prediction of elections [1], stock market [2], and movie sales [3], notification of events such as earthquakes [4], analysis of natural disasters [5] and public health information [6], estimation of public sentiment during elections [7] and recession [8]. This research along with [9] are exemplars of how correlated the information retrieved from Twitter and the actual events are. Hence, moving forward a question that arises is - 'Why not visualise the information in its geographic context in real-time?'. The research reported in this paper is motivated towards analysing public sentiment related to an event affecting a geographic region in real-time and rapidly visualising it.

The most common approach employed for analysing public sentiment is dictionary-based [1], [2], [3] which is simple to implement. Public sentiment, for example, happy, sad or depressed, is understood by comparing tweets against lexicons from dictionaries. A second possible approach that can be employed is machine learning. This approach is not readily available for understanding public (or aggregate) sentiment [10]. However, it is used in understanding the sentiment of individual tweets with high accuracy [11], [12]. The research in this paper explores how the machine learning approach can be extended for public sentiment analysis. The notable difference between the two approaches is that the dictionary-based approach classifies individual words in tweets while the machine learning approach classifies an entire tweet. The machine learning approach is quantitatively compared to the dictionary-based approach in this paper.

The contributions of the research presented in this paper are: (i) the development of a framework for analysing and visualising public sentiment from a Twitter corpus, (ii) the implementation and comparison of two approaches within the framework for analysing public sentiment, (iii) the investigation of visualisation techniques for public sentiment at multiple geographic levels, and (iv) the analysis and visualisation of a Twitter corpus during the birth of Prince George of Cambridge in 2013 as a case study.

The remainder of this paper is organised as follows. Section II presents a framework for using Twitter to understand public sentiment. Section III employs the framework for understanding public sentiment in the UK at the time of the royal birth of 2013. Section IV concludes this paper by considering future work.

## II. FRAMEWORK

The framework for analysing and visualising public sentiment presented in this paper can be used to understand the shift of public sentiment seen in tweets and graphically display the sentiment across hours or days or weeks. A score that broadly captures public sentiment is estimated based on two indicators. The first indicator is a positive score to rate how positive the sentiment in a geographic region is. The second indicator is a negative score to rate negative public sentiment in an area. The score can also be normalised with lower and upper bounds as zero and one respectively. The score can be visualised in two geographic levels, namely country and county using a number of visualisation techniques.

The framework as shown in Figure 1 consists of six modules, namely the Collector, the Parser, the Database, the Analyser, the Estimator and the Visualiser. The Collector module gathers the Twitter corpus. The Parser ensures that the obtained corpus is in a format that can be used by the subsequent modules in the framework. The Database module is a collection of tables containing Twitter data for time periods ranging from minutes to hours to days. The Analyser module mines through the tweets to analyse sentiment. The Estimator module estimates the scores indicating public sentiment. The visualisation of the scores is facilitated through the Visualiser. The flow of data within the framework is also considered in Figure 1.

## A. Collector

The Collector module is responsible for gathering the Twitter corpus from the Web. The corpus is collected in the JSON format, in real-time, through the Twitter Streaming API 1 . This API not only provides features to select the geographic region of the tweets' origin but also provides options to select parameters such as keywords and language.

## B. Parser

The Parser module is essential to trim the corpus offline. The collection and trimming operations are performed in two different stages since the Twitter Streaming API provides tweets at a fast rate. Parsing the corpus in real-time may cause the tweets that are streamed to be lost if the Parser cannot keep up with the data flow of the Streaming API. The output from the Parser makes the corpus readable for the subsequent modules in the framework.

[1 https://dev.twitter.com/docs/streaming-apis](https://dev.twitter.com/docs/streaming-apis)

Figure 1: Framework for analysing and visualising public sentiment

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Nguyen2013_artifacts/image_000000_1fc5ea184681293dfe0c33c96179a3766dc6fcbee4412a10ccff0ff8f6019a52.png)

[Figure Type]: System Architecture Diagram

This figure illustrates a modular system architecture for processing and analyzing Twitter data, structured around a central DATABASE component that manages three distinct tables (T₁, T₂, T₃). The system comprises six functional modules: COLLECTOR, PARSER, ANALYSER, ESTIMATOR, VISUALISER, and the DATABASE itself. Data flows are unidirectional, indicated by arrows, and follow a logical pipeline from raw data ingestion to final visualization.

Detailed breakdown of components and data flows:

1. **COLLECTOR**  
   - Positioned at the top of the diagram.  
   - Serves as the initial data ingestion point.  
   - Outputs raw Twitter data into the DATABASE, specifically into table T₁.

2. **DATABASE**  
   - Central repository containing three tables:  
     - **T₁: Twitter corpus** — Stores raw, unprocessed Twitter data collected by the COLLECTOR.  
     - **T₂: Trimmed Twitter corpus** — Contains cleaned or filtered data derived from T₁ after processing by the PARSER.  
     - **T₃: Results** — Holds aggregated or computed results generated by the ESTIMATOR.  
   - Acts as an intermediary storage layer connecting all other modules.

3. **PARSER**  
   - Receives input from T₁ (Twitter corpus).  
   - Processes the raw data to produce a “trimmed” version, which is stored in T₂.  
   - Implies text cleaning, normalization, or filtering operations typical in social media data preprocessing.

4. **ANALYSER**  
   - Inputs data from T₂ (Trimmed Twitter corpus).  
   - Performs analytical operations on the cleaned data.  
   - Outputs processed analysis results to the ESTIMATOR module.

5. **ESTIMATOR**  
   - Receives analytical outputs from the ANALYSER.  
   - Computes quantitative estimates or metrics (e.g., sentiment scores, frequency counts, trend indicators).  
   - Stores these computed results in T₃ (Results table) within the DATABASE.

6. **VISUALISER**  
   - Reads data from T₃ (Results).  
   - Generates visual representations (charts, graphs, dashboards) of the estimated results for human interpretation.  
   - Positioned at the bottom of the flow, indicating it is the final output stage.

Directional Data Flow Summary:
- COLLECTOR → DATABASE (T₁)
- DATABASE (T₁) → PARSER
- PARSER → DATABASE (T₂)
- DATABASE (T₂) → ANALYSER
- ANALYSER → ESTIMATOR
- ESTIMATOR → DATABASE (T₃)
- DATABASE (T₃) → VISUALISER

Legend of Tables (as provided in the figure):
- T₁: Twitter corpus — Raw collected tweets.
- T₂: Trimmed Twitter corpus — Preprocessed tweets after parsing.
- T₃: Results — Final computed metrics or insights ready for visualization.

Key Takeaways:
- The architecture follows a linear, stage-gated pipeline: Collection → Parsing → Analysis → Estimation → Visualization.
- Each module has a single, well-defined input and output, promoting modularity and maintainability.
- The DATABASE serves as both storage and routing hub, enabling decoupling between processing stages.
- No feedback loops or iterative refinement steps are depicted; the system is designed for one-pass processing from raw data to visual output.
- The design suggests scalability: each module can be independently scaled or replaced without affecting others, assuming the DATABASE interface remains stable.

This architecture is typical of big data analytics pipelines applied to social media, where volume, velocity, and variety require structured, modular processing stages to manage complexity and ensure data integrity at each transformation step.

## C. Database

The Database module consists of three tables shown as T1, T2 and T3 in Figure 1. T1 is the tweet corpus gathered by the Collector. T1 is then parsed to produce T2, a trimmed readable table. The Analyser retrieves data from T2 for analysis and the Estimator writes T3 containing the public sentiment scores and associated geographic and time information.

## D. Analyser

This module performs sentiment analysis to extract the sentiment of the tweets. Two approaches are explored in this paper for performing sentiment analysis, namely the dictionary-based and machine learning approaches. The aim of both the approaches is to estimate a score that captures the degree of 'positive' or 'negative' public sentiment of a geographic region in a time frame by evaluating a collection of tweets or individual tweets. The dictionary-based approach considers the entire collection of tweets for a given time period to aggregate the public sentiment across the collection. However, in the machine learning approach each tweet in the collection is assigned a sentiment score and then the public sentiment is aggregated from individual scores.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Nguyen2013_artifacts/image_000001_c2fd5bd108fee40fb05788ba3a693a119b84762adf3f7fa258ced7faa4a61bff.png)

[Flowchart]: The figure depicts a sequential data processing pipeline composed of four distinct stages, with two external inputs feeding into the workflow. The process begins with an input labeled “T₂” (likely representing a text or token stream) entering the first stage, “Tokenizing.” This stage processes T₂ and passes its output to the next stage, “Matching,” which also receives a second input from a document icon labeled “Dictionary” — indicating a reference corpus or lexical resource used for comparison. The Matching stage compares tokenized elements against the Dictionary and forwards the result to the final processing stage, “Aggregating.” The output of Aggregating is labeled “T₃,” suggesting a transformed, summarized, or enriched version of the original input T₂. All directional flows are unidirectional and vertically aligned, implying a linear, non-branching workflow. No mathematical operations, numerical values, or quantitative metrics are shown; the diagram focuses solely on structural data transformation steps. Key takeaways include: (1) the pipeline transforms input T₂ through tokenization, dictionary-based matching, and aggregation to produce output T₃; (2) the Dictionary serves as a static reference input influencing the Matching stage; (3) no feedback loops or parallel paths are depicted, indicating a feedforward architecture.

(a) Dictionary-based

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Nguyen2013_artifacts/image_000002_300f68f75902845c7c9b217287045120c24d712f490a7e772d526828224fdc30.png)

[Figure Type]: System Architecture Diagram

This figure illustrates a two-phase machine learning pipeline, structured into a "Training Phase" and a "Deployment Phase," with an additional output stage labeled "Estimation." The diagram uses standardized flowchart symbols to represent data processing steps and directional arrows to indicate the flow of information between stages.

**Detailed Breakdown:**

1. **Training Phase (Top Section):**
   - **Input:** A document icon (representing raw data or training dataset) serves as the initial input.
   - **Feature Extraction:** The document icon feeds into a rounded rectangle labeled "Feature Extraction," indicating that features are extracted from the raw data.
   - **Machine Learning:** The output of Feature Extraction flows into a rounded rectangle labeled "Machine Learning," suggesting that a machine learning model is trained using the extracted features.
   - **Output from Training:** An arrow extends downward from the "Machine Learning" block, implying that the result of this phase (e.g., a trained model or classifier parameters) is passed to the next phase.

2. **Deployment Phase (Middle Section):**
   - **Input (T₂):** A square box labeled "T₂" represents the input data during deployment (possibly test or real-time data).
   - **Feature Extraction:** T₂ feeds into another "Feature Extraction" block, indicating that the same feature extraction process used in training is applied to deployment data.
   - **Classifier:** The output of Feature Extraction flows into a rectangular block labeled "Classifier," which receives the trained model (from the Training Phase) as input (indicated by the downward arrow from Machine Learning). This suggests that the classifier uses the pre-trained model to process the extracted features from T₂.
   - **Output from Classifier:** An arrow extends downward from the Classifier block, leading to the Estimation stage.

3. **Estimation Stage (Bottom Section):**
   - **Estimation:** A rounded rectangle labeled "Estimation" receives input from the Classifier. This likely represents the final prediction or score generation step.
   - **Output (T₃):** The output of Estimation flows into a square box labeled "T₃," representing the final result (e.g., predicted class, probability, or decision).

**Key Takeaways:**
- The diagram clearly separates the model development (Training Phase) from the model application (Deployment Phase), adhering to standard machine learning workflows.
- Feature extraction is performed in both phases, ensuring consistency between training and deployment data representations.
- The Classifier block acts as the core inference engine, combining the trained model with deployment-time feature vectors.
- The final output T₃ is derived through an Estimation step, which may involve post-processing or thresholding of the classifier’s output.
- No mathematical operations, numerical values, or units are depicted; the diagram is purely structural and conceptual.

**Note:** The labels T₂ and T₃ likely denote specific data instances or datasets (e.g., test set T₂, output T₃), but their exact meaning is not defined within the figure. Similarly, the document icon in the Training Phase implies textual or structured data as input, but no further specification is provided.

(b) Machine learning

Figure 2: Sentiment analysis appraoches

The public sentiment score generated by both the approaches is independent of the number of tweets.

1) Approach 1 - Dictionary-based: Figure 2a shows the dictionary-based approach. The input is a data set selected for a time period from a specified geographic region (for example, country or county). The tweets of the selected data set are tokenised using a lexical analyser. For this the Stanford tokeniser [13], [14] which incorporates the Penn Treebank 3 (PTB) tokenisation algorithm [15] is employed. The tokens are then matched against a dictionary; the Emotional Lookup Table provided by SentiStrength [16], [17] is used as the dictionary. While matching, the number of positive sentiment and negative sentiment words in the entire set of tokens are counted. Then the public sentiment is aggregated by calculating the ratio of the positive sentiment to negative sentiment words.

2) Approach 2 - Machine Learning: Figure 2b shows the machine learning approach. In contrast to the dictionarybased approach in which 'prior linguistic knowledge' in the form of dictionaries were used, the machine learning approach implemented in this paper considers a supervised training technique. The machine learning approach is presented in three phases - firstly, the training phase, secondly, the testing phase, and finally, the deployment phase.

In the training phase, the training data was collected using the approach presented in [18] which relies on the Distant Supervisor technique [19]. The training data set contains 23,000 tweets which are labelled as positive or negative. This approach is in contrast to the manual approach reported in [20], [21] which requires human intervention for labelling tweets. Unigram features are extracted from the training data set to train the classifier model; the Naive Bayes Classifier model is used.

After training the model, in the testing phase, the approach is tested using the data set available from [22]. The test results indicate over 70% accuracy in labelling tweets and a similar finding is reported in [18], [23].

In the deployment phase, the tweets for a geographic region are selected from the table containing parsed tweets, T2. These tweets are labelled using the Classifier obtained from the training phase. The number of positive sentiment and negative sentiment tweets in the entire collection of tweets is counted, and public sentiment is then aggregated by calculating the ratio of the positive sentiment to negative sentiment tweets.

## E. Estimator

The Estimator module computes a score that captures public sentiment. The estimation technique employed in the dictionary-based approach is subtly different from the machine learning approach and is considered in this section.

1) Estimation in the dictionary-based approach: Consider a geographic region defined by g = 1 and 2, where g = 1 for a country and g = 2 for a county and time frame t. The public sentiment score is defined as:

$$P S S _ { ( g , t ) } = \frac { c o u n t _ { ( g , t ) } \left ( \text {positive words} \right ) } { c o u n t _ { ( g , t ) } \left ( \text {negative words} \right ) }$$

The example illustrated in Figure 3 for a geographic region has one country, mycountry with two counties happycounty and sadcounty. The tweets for the region are selected from the table containing parsed tweets, T2, for a time frame denoted as t, starting at tstart and ending at tend. The selected data during the time frame is represented in the figure as a collection of nine tweets, five from happycounty and four from sadcounty. The tweets are then matched against a dictionary which results in the recognition of positive and negative words. In the figure, the positive words are represented in blue and the negative words in red. The number of positive words in the tweets is twelve (ten from happycounty and two from sadcounty) and the number of negative words is five (two from happycounty and three from sadcounty). Therefore, the public sentiment score for time t at country level for mycountry is 2.4, and the public sentiment score at the county level for happycounty is 5.0 and sadcounty is 0.66. The scores for the counties can be normalised between 0 and 1, and so the normalised public sentiment score is 1.0 for happycounty and is 0.132 for sadcounty. Geographic distinctions (counties) can highlight the finer level of detail which can be lost when aggregated to higher geographic level (country).

Figure 3: Illustration of an example using dictionary-based approach

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Nguyen2013_artifacts/image_000003_9c3017840adefda809c8422c19a6af5ed86b4fc462985b9b1bcbaca0c0f63ef7.png)

[Figure Type]: System Architecture Diagram illustrating a sentiment analysis pipeline using lexicon-based classification.

The diagram depicts a three-stage process for transforming raw text into sentiment-labeled output, structured as follows:

**Stage 1: Input Text (T₂)**
- A block labeled “T₂” represents the input corpus of social media posts or user-generated text.
- The content includes multiple bullet points with mixed sentiment expressions:
  - Positive: “Congratulations on scoring your first goal for Swansea yesterday,” “waking up to a Niners win,” “loves the Lakers,” “Birthday September, 15th &amp;gt; she loves her black boys!”
  - Negative: “I’m sorry, I Heart Paris is no longer available,” “Napoleon Dynamite may be the most awkward person ever,” “you ain’t gone do shit tomorrow we gone see chicken shit.”
  - Neutral/Contextual: “Here in the Philippines, Its November 2 and I was like where’s my phone?! What is the time in LONDON?!”

**Stage 2: Lexicon Dictionary**
- A central module labeled “DICTIONARY” contains two columns:
  - **POSITIVE LEXICONS**: Includes words such as “birthday,” “congratulations,” “excited,” “great,” “like,” “loves,” “plays,” “thanks,” and emoji “☺”.
  - **NEGATIVE LEXICONS**: Includes words such as “awkward,” “shit,” “sorry,” and emoji “☹”.
- This dictionary serves as the rule-based mapping mechanism for assigning sentiment polarity to tokens within the input text.

**Stage 3: Output Classification (mycountry)**
- The final stage produces two categorized outputs based on the presence of positive or negative lexicons:
  - **sadcounty**: Contains text segments associated with negative sentiment. Examples include:
    - “There’s something coming but that’s AGES away.” (with red “AGES”)
    - “I’m sorry, I Heart Paris is no longer available...” (with red “sorry”)
    - “Napoleon Dynamite may be the most awkward person ever” (with red “awkward”)
    - “you ain’t gone do shit tomorrow we gone see chicken shit” (with red “shit”)
  - **happycounty**: Contains text segments associated with positive sentiment. Examples include:
    - “Congratulations on scoring your first goal for Swansea yesterday...” (with blue “Congratulations”)
    - “waking up to a Niners win... makes Tuesday get off to a great start!” (with blue “great”)
    - “loves the Lakers, she’s a LA girl, Junior, Birthday September, 15th &amp;gt; she loves her black boys!” (with blue “loves”, “Birthday”)
    - “GREAT GAME GIRLS!!! On to districts Monday at Fox!! Thanks to the fans for coming out ☺” (with blue “GREAT”, “Thanks”, and blue “☺”)

**Mathematical Operation:**
- The diagram uses a “+” symbol between T₂ and DICTIONARY, indicating concatenation or combination of input text with lexical rules.
- An “=” symbol leads to the output, implying transformation or classification based on the dictionary lookup.

**Data Flow:**
- Directional arrows indicate flow from left to right: T₂ → DICTIONARY → mycountry (split into sadcounty and happycounty).
- Within the output boxes, specific phrases are highlighted in color (red for negative, blue for positive) to visually reinforce the sentiment assignment.

**Key Takeaways:**
- The system is a rule-based sentiment classifier that maps predefined positive/negative lexicons to input text.
- It does not use machine learning or contextual understanding beyond token matching; e.g., “sorry” is always negative regardless of context.
- The output is binary (positive/negative), though some neutral or ambiguous phrases may be misclassified if they contain lexicon matches.
- The diagram demonstrates a foundational approach to sentiment analysis, useful for educational or baseline modeling purposes.

This architecture reflects early NLP techniques predating deep learning models, relying on static word lists rather than semantic or syntactic context.

2) Estimation in the Machine Learning approach: Consider a geographic region defined by g = 1 and 2, where g = 1 for a country and g = 2 for a county and time frame t. The public sentiment score is defined as:

$$P S S _ { ( g , t ) } = \frac { c o u n t _ { ( g , t ) } \left ( \text {positive tweets} \right ) } { c o u n t _ { ( g , t ) } \left ( \text {negative tweets} \right ) } \quad ( 2 ) \quad N P i n g t a l l e s$$

The example illustrated in Figure 4 for a geographic region has one country, mycountry with two counties happycounty and sadcounty. The tweets for the region are selected from the table containing parsed tweets, T2, for a time frame denoted as t, starting at tstart and ending at tend. The selected data during the time frame is represented in the figure as a collection of nine tweets, five from happycounty and four from sadcounty. The classifier labels the tweets as positive sentiment and negative sentiment. In the figure, the positive tweets are represented in blue and the negative tweets in red. The number of positive tweets is five (four from happycounty and one from sadcounty) and the number of negative tweets is four (one from happycounty and three from sadcounty). Therefore, the public sentiment score for time t at country level for mycountry is 1.25, and the public sentiment scores at the county levels for happycounty and sadcounty are 4 and 0.33 respectively. The normalised public sentiment score between 0 and 1 for the counties are 1.0 for happycounty and 0.0825 for sadcounty.

Figure 4: Illustration of an example using machine learning approach

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Nguyen2013_artifacts/image_000004_8f96efc06a2d93c205293f1e6d46b1bfb12ec61a2f5282bc137a14c6155b880d.png)

[Figure Type]: System Architecture Diagram illustrating a text classification pipeline.

The diagram depicts a two-stage process for classifying short text messages (labeled T₂) into sentiment categories. The architecture consists of three main components:

1.  **Input Module (Left):** A vertical rectangular block labeled "T₂" represents the input dataset. This block contains a list of 10 distinct text messages (tweets or social media posts). These messages are visually connected via lines to the output modules, indicating they serve as the source data for the classification task.

2.  **Processing Module (Center):** A large black arrow labeled "LABELLING by the CLASSIFIER" points from the input module to the output modules. This signifies the core operation: a machine learning classifier applies labels to the input texts based on their content.

3.  **Output Modules (Right):** Two distinct output boxes represent the classified results, grouped by sentiment category:
    *   **sadcounty:** This box contains four text messages that the classifier has assigned to the "sad" category. The text within this box is rendered in red font.
        *   Message 1: "@Duffy_Louise Nooooooo this Sunday is the last episode of Downton Abbey. ☺ There's a Christmas special coming but that's AGES away."
        *   Message 2: "@jacquelinemegan I'm sorry, I Heart Paris is no longer available at the Rockwell branch! You may call 8587000 to get a copy transferred! ☺"
        *   Message 3: "Napoleon Dynamite may be the most awkward person ever"
        *   Message 4: "Here in the Philippines, its November 2 and I was like where's my phone?! What is the time in LONDON?! #Excited #LittleThings NialOfficial Congratulations on scoring your first goal for Swansea yesterday. May I say that you look exactly like Jonas Gutierrez !@ChicoFlores12"
    *   **happycounty:** This box contains the remaining six text messages assigned to the "happy" category. The text within this box is rendered in blue font.
        *   Message 1: "Congratulations on scoring your first goal for Swansea yesterday. May I say that you look exactly like Jonas Gutierrez !@ChicoFlores12"
        *   Message 2: "waking up to a Niners win, makes Tuesday get off to a great start! 21-3 over the cards and 2 games clear in the NFC West."
        *   Message 3: "#7FactsAboutMyBestFriend 17, plays softball, loves the Lakers, she's a LA girl, Junior, Birthday September, 15th &amp; she loves her black boys!"
        *   Message 4: "GREAT GAME GIRLS!! On to districts Monday at Fox!! Thanks to the fans for coming out ☺"
        *   Message 5: "@TatCuteAs you ain't gonna do shit tomorrow we gone see chicken shit"
        *   Message 6: (Note: The original image shows 10 input messages. The output boxes contain 4 in "sadcounty" and 6 in "happycounty", totaling 10. However, upon close inspection of the input list, the last message "@TatCuteAs..." appears in both the input list and the "happycounty" output list, but it is highlighted in red in the "happycounty" box, which contradicts the blue font rule for happy messages. This suggests a potential inconsistency or specific highlighting rule not fully explained by the diagram's legend.)

**Key Takeaways:**
*   The system performs sentiment analysis on a set of short texts (T₂).
*   The classifier outputs two distinct groups: "sadcounty" (negative sentiment) and "happycounty" (positive sentiment).
*   Visual encoding is used to distinguish the groups: red text for "sadcounty" and blue text for "happycounty".
*   The diagram demonstrates a basic supervised learning workflow where raw text is transformed into labeled categories.

The P SS score from both approaches are normalised to NP SS to be able to compare the public sentiment trend estimated by the approaches.

## F. Visualiser

The Visualiser module facilitates the graphical display of public sentiment using three visualisation techniques. The first technique is choropleth visualisation of public sentiment on a geo-browser. In the research reported in this paper, Google Earth 2 is employed as the geo-browser. The Thematic Mapping Engine (TME) [24] is used for generating .kml files [25] in which public sentiment data overlays geographic data. Choropleth is useful for presenting public sentiment as a gradient of colours, and in this framework the public sentiment of a country is presented using choropleth. For example, the public sentiment of England, Scotland, Wales and N. Ireland is represented by overlaying colours indicative of public sentiment in each country over the geographic region on Google Earth. Public sentiment of counties are not best represented using choropleths since it would be visually difficult to distinguish between colours overlaid on small geographic regions. While multiple dimensions of data can be represented using distinct gradient scales it may be visually challenging to distinguish between the scales.

[2 http://earth.google.co.uk/](http://earth.google.co.uk/%C3%A2%E2%80%A2%E2%80%9D)

The second technique using tile-maps is independent of a geo-browser. A geographic region is represented as a tile and the public sentiment of the region can be visually distinguished not only based on the colour of the tile but also on its size. Google Charts API 3 is used for obtaining tilemaps in the framework. For example, the public sentiments of all the counties in the UK are represented using tiles.

The third technique using line graph visualisation is again independent of a geo-browser. This technique is useful to understand the relative performance of the two sentiment analysis approaches over the dimension of time. For example, the public sentiment in England in the hour following the announcement of Prince George's birth, estimated using the dictionary-based approach and the machine learning approach, can be compared and represented using line graphs.

## III. CASE STUDY: UK ROYAL BIRTH, 2013

The royal birth of Prince George of Cambridge on Monday, 22 July, 2013 at 16:24 BST to the Duke and Duchess of Cambridge is considered in the framework for analysing and visualising public sentiment. The first Twitter announcement on the day of birth that the arrival of the baby was soon expected was made at 07.37 BST. This attracted a lot of attention from Twitter users in the UK and across the world. Nearly 487 million users accessed tweets related to the birth 4 . This section considers the pipeline of activities to analyse the tweet corpus, followed by visualising the results obtained from the analysis, and finally, summarises the key observations from the case study.

## A. Analysing the tweets

The Twitter corpus was being collected for the UK by the Collector module using the Twitter Streaming API from Sunday, July 21 2013, 00:00:01 BST until Tuesday, 23 July, 2013, 23:59:59 BST. Nearly one million tweets were collected from over 150,000 Twitter users. The case study is used to compare the dictionary-based and machine learning approaches. The geographic area taken into account is the UK.

The Parser module trimmed the corpus, and the fine level of geographic details, namely latitude and longitude, was used to map the tweets onto the county and the country of origin using the Global Administrative Areas (GADM) spatial database 5 as shapefiles (.shp) [26]. The dictionarybased and machine learning approaches were used for sentiment analysis and the aggregation of public sentiment was performed. The results obtained at the country level for July 21, July 22 and July 23 are summarised in Table I, where PSS is the Public Sentiment Score and NPSS is the normalised PSS.

[3 https://developers.google.com/chart/](https://developers.google.com/chart/)

[4 http://www.dailymail.co.uk/news/article-2374252/Royal-babys-birth-\ news-sends-Twitter-meltdown-487m-congratulate-Duchess-Cambridge. html](http://www.dailymail.co.uk/news/article-2374252/Royal-babys-birth-/news-sends-Twitter-meltdown-487m-congratulate-Duchess-Cambridge.html)

[5 http://www.gadm.org](http://www.gadm.org/)

## B. Visualisation

Three techniques presented in Section II are considered for visualising the public sentiment in the UK. They are firstly, the choropleth visualisation technique is overlaid on Google Earth for the country level, secondly the tile-map visualisation technique for the county level, and thirdly, the line graph visualisation technique on a hourly basis at the country level.

1) Visualisation on geo-browser: Figure 5 shows screenshots of PSS using choropleth visualisation on Google Earth for July 21, July 22 and July 23 based on Table I. The highest volume of tweets was obtained from England, followed by Wales and then Scotland. The smallest number of tweets during the three day period was from N. Ireland. On July 22 and July 23 the dictionary-based approach estimates England to have had the highest PSS compared to the other countries. Surprisingly, on the day after the birth, England dropped to the third place. On the other hand, the machine learning approach places England consistently in third place. The machine learning approach estimates Wales to have the highest PSS on all three days.

Further, a correlation analysis between the PSS obtained from both the approaches was performed. The results obtained are summarised in Table II, where the correlation ratio indicates the closeness of the PSS scores estimated by the dictionary-based and machine learning approaches. Given the large volume of tweets analysed for England, there is a large correlation of over 80% between the results produced by both the approaches. The two approaches produce least correlated results for Wales, and the correlation ratios for Scotland and N. Ireland are not high. This is perhaps because the analysis on larger volumes of tweets can produce higher quality of results.

2) Visualisation using tile-maps: Figure 6 shows the tilemap representation of the NPSS corresponding to all UK counties using the dictionary-based approach and machine learning approach. Each tile represents a county, and the size of each tile is relative to the volume of tweets that originated from the county. The colour of the tile is indicative of the normalised PSS varying from shades of red (lowest NPSS score) to green (highest NPSS score). The largest volume of tweets is from Manchester, West Yorkshire, West Midlands, Lancashire, Essex all in England, and the lowest volume is from Strabane, Larne and Moyle in N. Ireland, Rhonndda in Wales, Orkney Islands and Shetland Islands. Using the dictionary-based approach the public sentiment score is highest for the Greater London area that includes London, Sutton, Westiminster, Kensington and Chelsea, Tower Hamlets and Islington, and is the lowest for Shetland Islands, Public Sentinent Score

(PSS) - Dictionary

Country

England

N.Ireland

Scotland

Uales Approach

PSS

1.56

1.66

1,39

1.44

Tweets

315683

7889

22347

39258

Statistics fron Tuitter

Collected by V. D. Nguyen

21/07/2013

1,66

1.61

1,55

1,50

1.44

1.39

Isle of Many

Ireland Dublin

Irish Sea

United Kingdom

Cambrian Mountains

ZMuir CheilteachSt George's Channel

London

English Chansio

Guernsey Stng - (r

(a) Dictionary-based Approach - 21 July, 2013

Country

England

Scotland

N.Ireland

Wales

Public Sentinent Score

Approach

PSS

1.74

1.73

1.29

1.53

Tueets

323579

8056

10336

22929

Statistics fron Twitter

Collected by V. D. Nguyen

22/07/2013

1.74

1.67

(Ptng  (r

Country

N.Ireland

Eu nd

Scotland

Wales

Public Sentinent Score

Approach

PSS

1.55

1.77

1.38

1.45

Tueets

351226

8274

15460

24528

Statistics from Twitter

Collected by V. D. Nguyen

23/07/2013

1.6W

1.65

1.60

1.53

1.46

1.39

npian Mounta

Isle of Man/

Irish Sea

Dublin United Kingdom

Cambrian Mountains

St George's Channel

London

English Channel :

(b) Dictionary-based Approach - 22 July, 2013

1.5m

1.58

United Kingdom

Cambrian Mountains

1.40

1.38

St George's Channel London

English Channel

(c) Dictionary-based Approach - 23 July, 2013

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Nguyen2013_artifacts/image_000005_b5fe2ed11e809056a380f01b12316ba8a69dba489c31fb5dcf77d5c7f68525b4.png)

[Figure Type]: Data Visualization (Choropleth Map with Tabular Data Overlay)

This figure is a choropleth map of the British Isles, overlaid with a tabular data panel and a vertical color scale legend. It visualizes “Public Sentiment Score (PSS)” derived from a machine learning approach applied to Twitter data collected on 21/07/2013 by V. C. Nguyen.

—

**Title & Subtitle:**
- Main Title: “Public Sentiment Score (PSS) – Machine Learning Approach”
- Subtitle: “Statistics from Twitter Collected by V. C. Nguyen”
- Date: “21/07/2013”

—

**Legend Categories (Vertical Color Scale on Left):**
The vertical color bar on the left maps PSS values to colors:
- Orange (top): 1.15
- Light Orange: 1.12
- Yellow-Orange: 1.09
- Pale Yellow: 1.05
- Very Pale Yellow: 1.02
- Lightest Yellow (bottom): 0.98

—

**Tabular Data Panel (Top Left):**
Lists PSS and tweet counts for four countries:

| Country   | PSS    | Tweets |
|-----------|--------|--------|
| England   | 1.09   | 325682 |
| N.Ireland | 1.11   | 7889   |
| Scotland  | 0.99   | 39258  |
| Wales     | 1.15   | 22947  |

—

**Geographic Regions Mapped:**
- **England**: Colored pale yellow → corresponds to PSS ≈ 1.09 (matches table)
- **Northern Ireland**: Colored orange → corresponds to PSS ≈ 1.11 (matches table)
- **Scotland**: Colored very pale yellow → corresponds to PSS ≈ 0.99 (matches table)
- **Wales**: Colored orange → corresponds to PSS ≈ 1.15 (matches table)
- **Ireland (Republic)**: Colored dark green → no PSS value assigned; not included in table or legend range
- **Isle of Man**: Labeled but no color assigned; not in table
- **United Kingdom label**: Overlays England/Wales/Scotland/N.Ireland — not a separate region
- **London**: Marked with red star in England
- **Dublin**: Marked with red star in Ireland
- **St George’s Channel**, **Irish Sea**, **North Sea**, **English Channel**, **Guernsey**, **Netherlands**, **Muir Chollaich**, **Cambrian Mountains**, **Ring of Kerry** (inferred from “Ring of Kerry” text near Ireland) — labeled geographically but not part of PSS mapping

—

**Quantitative Trends:**
- Highest PSS: Wales (1.15), followed by Northern Ireland (1.11)
- Lowest PSS among mapped regions: Scotland (0.99)
- England: 1.09 (intermediate)
- Tweet volume varies widely: England dominates (325,682 tweets), while Northern Ireland has only 7,889 tweets despite higher PSS — suggesting sentiment intensity per tweet may be higher in smaller populations
- No data provided for Republic of Ireland or Isle of Man — they are geographically present but excluded from analysis

—

**Technical Relevance:**
This visualization uses machine learning to derive a composite public sentiment score from social media (Twitter) activity across UK nations. The color-coded map allows spatial comparison of sentiment intensity, while the table provides exact numerical backing. The exclusion of Ireland (Republic) and Isle of Man suggests the dataset was limited to constituent countries of the United Kingdom at the time (2013). The use of Twitter as a proxy for public sentiment implies reliance on geotagged or location-inferred tweets, though no filtering criteria are specified.

—

**Key Takeaways:**
- Wales exhibits the highest public sentiment score (1.15) among the four analyzed regions.
- Scotland shows the lowest score (0.99), indicating relatively more negative or neutral sentiment in its Twitter discourse.
- England, despite having the largest sample size, scores moderately (1.09).
- Northern Ireland, with minimal tweet volume, shows high sentiment (1.11), possibly indicating concentrated or polarized discourse.
- The visualization does not account for demographic, linguistic, or cultural variables — it is purely algorithmic output based on textual sentiment analysis.
- The date (21/07/2013) anchors the data temporally, limiting generalizability to that period

(PSS) - Machine Learning

Country

England

Scot1and

N.Ireland

uales

Public Sentinent Score

Approach

PSS

1.10

1.02

0.97

Tueets

322579

8056

10336

Statistics fron Twitter

1.14

22929

Collected by V. D. Nguyen

22/07/2013

1.18

1.12

1.09

1.0日

1.08

0.99

Celtic Sea

roe IslandsTorshavn

Isle of Man

IrelandDublin

ui donm

Cambrian Mountains

Muir CheilteactSt George's Channel North Sea

0

Netherlands

London

English Channel

Jersey Belgi

US

Paris

(PSS) - Machine Learning

Country

N.Ireland

Scotland

Wales

Public Sentinent Score

Approach

PSS

0.98

1.10

0.95

1.15

Tueets

8247

351226

15450

249528

Statistics from Twitter

Collected by V. D. Nguyen

23/07/2013

1.10

1.12

1.09

1.00

1.08

0.90

ampian Mountains

Isle of Man

Ireland Dublin United Kingdom

Cambrian Mountains

Muir Cheilteach St George's Channel North Sea

Nether

London

English Channel

Guernsey

(d) Machine Learning Approach - 21 July, 2013 (e) Machine Learning Approach - 22 July, 2013 (f) Machine Learning Approach - 23 July, 2013

Figure 5: Public Sentiment Score of England, Wales, Scotland and N. Ireland for case study

| Country      | No. of Tweets   | Dictionary-based Approach - NPSS   | Dictionary-based Approach - PSS   | Dictionary-based Approach - No. of Positive Words   | Dictionary-based Approach - No. of Negative Words   | Machine Learning Approach - NPSS   | Machine Learning Approach - PSS   | Machine Learning Approach - No. of Positive Tweets   | Machine Learning Approach - No. of Negative Tweets   |
|--------------|-----------------|------------------------------------|-----------------------------------|-----------------------------------------------------|-----------------------------------------------------|------------------------------------|-----------------------------------|------------------------------------------------------|------------------------------------------------------|
| 21 July 2013 | 21 July 2013    | 21 July 2013                       | 21 July 2013                      | 21 July 2013                                        | 21 July 2013                                        | 21 July 2013                       | 21 July 2013                      | 21 July 2013                                         | 21 July 2013                                         |
| England      | 315,658         | 1.0000                             | 1.6620                            | 166,607                                             | 100,244                                             | 0.8925                             | 1.0270                            | 159,928                                              | 155,730                                              |
| Scotland     | 39,233          | 0.8351                             | 1.3880                            | 20,384                                              | 14,685                                              | 0.8630                             | 0.9930                            | 19,548                                               | 19,685                                               |
| Wales        | 22,322          | 0.8688                             | 1.4439                            | 11,379                                              | 7,881                                               | 1.0000                             | 1.1507                            | 11,943                                               | 10,379                                               |
| N. Ireland   | 7,864           | 0.9401                             | 1.5625                            | 4,389                                               | 2,809                                               | 0.9666                             | 1.1123                            | 4,141                                                | 3,723                                                |
| 22 July 2013 | 22 July 2013    | 22 July 2013                       | 22 July 2013                      | 22 July 2013                                        | 22 July 2013                                        | 22 July 2013                       | 22 July 2013                      | 22 July 2013                                         | 22 July 2013                                         |
| England      | 322,554         | 1.0000                             | 1.7398                            | 176,784                                             | 102,189                                             | 0.9648                             | 1.0992                            | 162,986                                              | 159,568                                              |
| Scotland     | 10,312          | 0.7980                             | 1.3884                            | 5,247                                               | 3,779                                               | 0.8502                             | 0.9686                            | 5,074                                                | 5,238                                                |
| Wales        | 22,904          | 0.8794                             | 1.5301                            | 12,522                                              | 8,184                                               | 1.0000                             | 1.1392                            | 12,197                                               | 10,707                                               |
| N. Ireland   | 8,031           | 0.9943                             | 1.7299                            | 4,755                                               | 2,733                                               | 0.8966                             | 1.0214                            | 4,205                                                | 3,826                                                |
| 23 July 2013 | 23 July 2013    | 23 July 2013                       | 23 July 2013                      | 23 July 2013                                        | 23 July 2013                                        | 23 July 2013                       | 23 July 2013                      | 23 July 2013                                         | 23 July 2013                                         |
| England      | 351,201         | 0.8801                             | 1.5621                            | 188,931                                             | 120,948                                             | 0.8535                             | 0.9824                            | 174,045                                              | 177,156                                              |
| Scotland     | 13,816          | 0.7771                             | 1.3793                            | 7,509                                               | 5,444                                               | 0.8460                             | 0.9734                            | 6,815                                                | 7,001                                                |
| Wales        | 24,233          | 0.8166                             | 1.4493                            | 13,039                                              | 8,997                                               | 1.0000                             | 1.1510                            | 12,967                                               | 11,266                                               |
| N. Ireland   | 8,222           | 1.0000                             | 1.7749                            | 4,755                                               | 2,679                                               | 0.9581                             | 1.1028                            | 4,312                                                | 3,910                                                |

Table I: Summary of results from case study

Irish Sea

Guernsey

IrishiSea

Muir Cheilteach

Nort Scre

Sentinent Ireland North Grampian Mountains

Isle of Man

Ireland Dublin

Irish Sea

Muir.Cheilteach North

USI

0

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Nguyen2013_artifacts/image_000006_86bf3f058bd087546d25ed9af553a74698c3310bb0d4ab86200d7c7578b1095b.png)

[Figure Type]: Treemap Visualization of NPSS Scores Across UK Regions and Local Authorities

This figure presents two side-by-side treemaps visualizing the distribution of NPSS (National Performance Score System) scores across administrative regions and local authorities in the United Kingdom. The left panel displays the raw or baseline NPSS values, while the right panel appears to show a normalized or adjusted version—possibly after weighting, scaling, or transformation—as indicated by the color gradient shift from red (low) to green (high).

---

**Left Panel (Baseline NPSS):**

- **Structure**: Hierarchical treemap where area size corresponds to population or weight of each region/local authority.
- **Color Scale**: Horizontal bar at top labeled “NPSS” ranges from 0 (red) to 1 (green), indicating performance score.
- **Top-Level Regions**: Major UK regions are grouped: Manchester, West Midlands, Lancashire, South Yorkshire, Essex, West Yorkshire, Hertfordshire, Hampshire, Gloucestershire, Tyne and Wear, Surrey, Norfolk, Derbyshire, Staffordshire, Nottinghamshire, Suffolk, Northamptonshire, Leicestershire, Oxfordshire, Cheshire, Worcestershire, Fife, Edinburgh, Berks, Cambridgeshire, Por..., Leicester, Falkirk, Ric..., Ne..., Pe..., D..., N..., A..., Af..., M..., B..., Car..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C..., Gwy..., Renfr..., Barking..., Luton..., Plymouth..., Milto..., North So..., Torf..., Ha..., He..., N..., D..., Lisb..., Cla..., Po..., Bath..., S..., T..., N..., C...,

(a) Dictionary-based approach

(b) Machine learning approach

Figure 6: Tile-map representation of Public Sentiment Score in UK counties

Armagh in N. Ireland and Rhondda in Wales. There is a predominance of the red shade and this is largely because there are relatively few high PSS values. Therefore, when the lower PSS values are normalised using the approach presented in Section II they diminish greatly.

The trends seen in the dictionary-based approach are quite comparable to the trends seen in the machine learning approach. Using the machine learning approach Strabane, Shetland Islands and Rhondda have very high PSS scores which are notable exceptions. This is so because a very small number of tweets are analysed for these counties. Surprisingly, Rhondda falls under the exception though there is a reasonably large volume of tweets. Similar to the dictionary-based approach, Larne has the a low NPSS in the machine learning approach. The regions that had a high NPSS score in the dictionary-based approach are also found to have a high NPSS score using machine learning.

3) Visualisation using line graphs: Figure 7 shows the visualisation of the trend of public sentiment in England, Wales, N. Ireland and Scotland from 21 July 2013 to 23 July 2013. The tweet corpus for Scotland after 10:00 BST was not obtained on 22 July 2013. The number of tweets used to analyse the sentiment for England was nearly one million, for Wales was over 69,000, for N. Ireland was over 24,000, and for Scotland was nearly 65,000. In general, both the dictionary-based and machine learning approaches produce the same trend though several exceptions can be noted; in the case of England, there seems to be fewer exceptions and is likely to be because a large number of tweets are analysed. For Wales the exceptions are seen for two time periods, firstly, between 00:00 and 07:00, and secondly, between 17:00 to 20:00. Though the dictionarybased approach estimates an increasing positive trend in the sentiment score after the birth of the Prince, the machine learning approach fails to capture this. In the case of N. Ireland there is a close similarity in the trend between 22 July 12:00 BST and 23 July 12:00 BST when there was a high volume of tweets regarding the birth. Similarity in the increasing and decreasing trends of PSS across the days are also noted for Scotland.

Table II: Correlation ratio between the dictionary-based and the machine learning approaches

| Country    | No. of Tweets   |   Correlation Ratio |
|------------|-----------------|---------------------|
| England    | 989,413         |              0.8192 |
| Scotland   | 64,980          |              0.6110 |
| Wales      | 69,459          |              0.3146 |
| N. Ireland | 24,117          |              0.5485 |

## C. Discussion

In the case of England, during the announcement of the birth on July 22 and for a few hours later the PSS has

NPSS

Figure 7: Variation of public sentiment in the UK from 21-23 July 2013

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Nguyen2013_artifacts/image_000007_5826b7fbb91b1071e7ba9f760a754dc00a3e09e1d87399335b7d720effe43b44.png)

[Figure Type]: Chart (Time-series line plots)

This figure comprises four vertically stacked time-series line charts, labeled (a) through (d), each depicting the evolution of a metric named “PSS” over a continuous 24-hour period from 21/7 - 00:00 to 24/7 - 00:00. Each chart corresponds to a distinct geographic region: England, Wales, N. Ireland, and Scotland.

Each subplot contains two overlaid lines representing two different computational approaches:
- Blue line: “Dictionary Approach”
- Red line: “Machine Learning Approach”

The vertical axis (y-axis) is labeled “PSS for [Region]”, with units not explicitly stated but implied to be a normalized or scaled score ranging between 0.2 and 1.6 depending on the region. The horizontal axis (x-axis) represents time in 12-hour intervals across three days (July 21, 22, and 23).

Key quantitative observations per subplot:

(a) England:
- PSS values range approximately from 0.6 to 0.95.
- Both lines show multiple peaks and troughs; the Dictionary Approach (blue) dips below 0.6 around 23/7 - 00:00, while the Machine Learning Approach (red) remains above 0.7 during that interval.
- A notable divergence occurs near 23/7 - 00:00, where blue drops sharply and red rises slightly.

(b) Wales:
- PSS values span from ~0.3 to 1.1.
- The Machine Learning Approach (red) exhibits higher volatility early in the period, peaking above 1.0 around 21/7 - 12:00.
- The Dictionary Approach (blue) shows a sharp dip to ~0.3 around 22/7 - 00:00 and another to ~0.25 around 23/7 - 00:00.
- After 23/7 - 12:00, both lines converge and fluctuate closely together.

(c) N. Ireland:
- PSS values range from ~0.3 to 1.0.
- High-frequency oscillations are evident throughout the period for both lines.
- The Dictionary Approach (blue) reaches its maximum (~1.0) around 22/7 - 12:00 and again near 23/7 - 12:00.
- The Machine Learning Approach (red) peaks around 21/7 - 12:00 and again near 23/7 - 00:00.
- Divergence is most pronounced around 22/7 - 00:00, where blue dips to ~0.3 while red stays above 0.5.

(d) Scotland:
- PSS values range from ~0.6 to 1.6.
- The Dictionary Approach (blue) maintains a relatively stable high level (~1.4–1.6) after 22/7 - 12:00, with a sharp drop to ~0.8 around 22/7 - 00:00.
- The Machine Learning Approach (red) remains consistently lower, fluctuating between 0.6 and 1.2, with a peak around 21/7 - 12:00.
- A significant divergence occurs after 22/7 - 12:00, where blue plateaus near 1.6 while red declines steadily to ~0.8 by 23/7 - 00:00.

Primary trends across all regions:
- Both approaches exhibit cyclical behavior aligned with daily patterns (likely reflecting temporal dynamics such as user activity or system load).
- The magnitude and frequency of fluctuations vary significantly by region, suggesting regional heterogeneity in the underlying phenomenon being measured.
- The relative performance (i.e., which approach yields higher PSS) varies temporally and geographically — no single approach dominates uniformly across all regions and times.
- In Scotland, the Dictionary Approach achieves substantially higher PSS values in the latter half of the observation window compared to the Machine Learning Approach.

No confidence intervals, error bars, or statistical annotations are provided. All values are point estimates derived from the plotted lines.

[Figure Type]: Chart (Time-series line plots)

This figure comprises four vertically stacked time-series line charts, labeled (a) through (d), each depicting the evolution of a metric named “PSS” over a continuous 24-hour period from 21/7 - 00:00 to 24/7 - 00:00. Each chart corresponds to

a steady trend at an average of 0.7. This indicates that the tweets posted during this time have nearly 30% more negative sentiments than positive sentiments. However, after 20:00 BST on July 22 there is a quick spike in the PSS lasting a couple of hours which is again noted on July 21 and July 23. This is perhaps due to the increase in the volume of tweets posted during these hours. Interestingly, for Wales and N. Ireland an increasing trend with higher PSS scores are noted. For example, using the dictionarybased approach in Wales a steady rise of the PSS from less than 0.5 to over 1.0 is noted during and after the birth. Since this trend is not observed the previous day or the day after the birth it can be inferred that the people of Wales were more positive during the time of the birth than the people in England. A progressively steady decrease is noted in the public sentiment of Scotland, though the PSS during and after the time of the birth is higher than that of England.

In summary, inspite of the fact that there is strong correlation between the two approaches for England, the dictionary approach places England in the first place for July 21 and July 22 and then in the third place for July 23, and the machine learning approach places England in the third place in the UK from 21-23 July for positive public sentiment. Therefore, 'Does England react quickly to events unlike other member countries?' This is a pointer to further investigation and is beyond the scope of this paper.

To conclude, the case study indicates that the public sentiment scores estimated by the machine learning approach is highly correlated to the dictionary-based approach when large volumes of tweets are analysed for a time period. Nonetheless, several exceptions are noted and will require a closer investigation. While the current implementation of the machine learning approach is slow it is possible to be employed for offline estimation, particularly when an analysis of a past event is being performed. Case studies to validate the use of the framework for analysing past events will be reported elsewhere.

## IV. CONCLUSIONS

This paper presented a framework for the analysis and visualisation of public sentiment. The framework comprises modules to collect, parse, analyse, estimate and visualise the estimated public sentiment. A Public Sentiment Score (PSS) and a normalised PSS based on positive and negative indices that broadly capture public sentiment of geographic regions was used in this research. The scores were graphically visualised on a geo-browser, as tile-maps and as time graphs. The two underlying approaches employed in the framework are dictionary-based and machine learning. While the former approach is commonly employed the latter is not used for aggregating public sentiment. In this framework we explored how the machine learning approach can be used like the dictionary-based approach for analysing public sentiment. One case study, namely the Royal Birth of 2013 in the UK, was considered to compare the public sentiment scores estimated by the two approaches. Preliminary efforts indicate that there is a reasonable correlation between scores produced by the two approaches and indicate the feasibility of the machine learning approach for analysing public sentiment.

A key observation from the case study is that the problem of managing and visualising tweets for events that span across days cannot be maintained and analysed using traditional databases and data management techniques. For example, the tweet corpus for a two day period contained nearly one million tweets resulting in approximately five gigabytes of data. Such large amounts of data will require 'big data' techniques, such as the use of Hadoop to address the data processing challenge. Faster methods will need to be developed to facilitate real-time analysis and visualisation of public sentiment. The machine learning approach is a slow method compared to the dictionary-based approach and in this research could not be employed for real-time visualisation as an event was unfolding. While the framework is capable of rapidly ingesting data, it cannot process data rapidly. Again fast and parallel methods for processing will need to be explored.

Looking forward, this research aims to progress in the direction of employing big data techniques and parallel methods to develop a framework for real-time analysis and visualisation of public sentiment. Methods will be pursued to analyse tweets for capturing a broader spectrum of sentiments. Efforts will also be made towards developing a distributed framework available for public use.

## REFERENCES

- [1] A. Tumasjan, T. O. Sprenger, P. G. Sandner and I. M. Welpe, "Election Forecasts With Twitter: How 140 Characters Reflect the Political Landscape," Social Science Computer Review, Vol. 29, No. 4, 2011, pp. 402-418.
- [2] J. Bollen, H. Mao and X. Zeng, "Twitter Mood Predicts the Stock Market," Journal of Computational Science, Vol. 2, Issue 1, 2011, pp. 1-8.
- [3] S. Asur and B. A. Huberman, "Predicting the Future with Social Media," Proceedings of the International Conference on Web Intelligence, 2010.
- [4] T. Sakaki, M. Okazaki and Y. Matsuo, "Earthquake Shakes Twitter Users: Real-time Event Detection by Social Sensors," Proceedings of the 19th international conference on World Wide Web, 2010, pp. 851-860.
- [5] S. Doan, B. -K. H. Vo and N. Collier, "An Analysis of Twitter Messages in the 2011 Tohoku Earthquake," Lecture Notes of the Institute for Computer Sciences, Social Informatics and Telecommunications Engineering, Vol. 91, 2012, pp 58-66.
- [6] M. J. Paul and M. Dredze, "You Are What You Tweet: Analysing Twitter for Public Health," Proceedings of the 5th International AAAI Conference on Weblogs and Social Media, 2011.
- [7] B. OConnory, R. Balasubramanyan, B. R. Routledge and N. A. Smithy, "From Tweets to Polls: Linking Text Sentiment to Public Opinion Time Series," Proceedings of the 4th International AAAI Conference on Weblogs and Social Media, 2010.
- [8] T. L. -Welfare, V. Lampos and N. Cristianini, "Effects of the Recession on Public Mood in the UK," Proceedings of the 21st International Conference Companion on World Wide Web, 2012, pp. 1221-1226.
- [9] S. Petrovic, M. Osborne, R. Mccreadie, C. Macdonald and I. Ounis, "Can Twitter Replace Newswire for Breaking News?" Proceedings of the 7th International AAAI Conference on Weblogs and Social Media, 2013.
- [10] D. J. Hopkin and G. King, "A Method of Automated Nonparametric Content Analysis for Social Science," American Journal of Political Science, Vol. 54, Issue 1, 2010, pp. 229-247.
- [11] A. Agarwal, B. Xie, I. Vovsha, O. Rambow and R. Passonneau, "Sentiment Analysis of Twitter Data," Proceedings of the Workshop on Language in Social Media, 2011, pp. 30-38.
- [12] H. Saif, Y. He and H. Alani, "Semantic Sentiment Analysis of Twitter," Proceedings of the 11th international Semantic Web Conference, 2012.
- [13] D. Klein and C. D. Manning, "Parsing with Treebank Grammars: Empirical Bounds, Theoretical Models, and the Structure of the Penn Treebank," Proceedings of the 39th Annual Meeting on Association for Computational Linguistics, 2001, pp. 338-345.
- [14] M. -C. de Marneffe, B. MacCartney and C. D. Manning, "Generating Typed Dependency Parses from Phrase Structure Parses," Proceedings of the International Conference on Language Resources and Evaluation, 2006.
- [15] M. P. Marcus, M. A. Marcinkiewicz and B. Santorini, "Building a Large Annotated Corpus of English: The Penn Treebank," Journal Computational Linguistics, Vol 19, Issue 2, 1993, pp. 313-330.
- [16] M. Thelwall, K. Buckley, G. Paltoglou, D. Cai and A. Kappas, "Sentiment Strength Detection in Short Informal Text," Journal of the American Society for Information Science and Technology, Vol 61, No. 12, 2010, pp. 25442558.
- [17] M. Thelwall, K. Buckley and G. Paltoglou, "Sentiment Strength Detection for the Social Web," Journal of the American Society for Information Science and Technology, Vol. 63, No. 1, 2012, pp. 163-173.
- [18] A. Go, R. Bhayani and L. Huang, "Twitter Sentiment Classification using Distant Supervision," Technical report, Stanford Digital Library, Stanford University, 2009.
- [19] M. Mintz, S. Bills, R. Snow and D. Jurafsky, "Distant Supervision for Relation Extraction Without Labeled Data," Proceedings of the Joint Conference of the 47th Annual Meeting of the ACL and the 4th International Joint Conference on Natural Language Processing of the AFNLP, Vol. 2, 2009, pp. 1003-1011.
- [20] M. De Choudhury, M. Gamon, S. Counts and E Horvitz, "Predicting Depression via Social Media," Proceedings of the 7th International AAAI Conference on Weblogs and Social Media, 2013.
- [21] M. Park, C. Cha and M. Cha, "Depressive Moods of Users Portrayed in Online Social Networks," ACM SIGKDD Workshop on Health Informatics, 2012.
- [22] Sentiment140 website: http://help.sentiment140.com/ for-students [Last accessed: 6 August 2013]
- [23] B. Pang, L. Lee and S. Vaithyanathan, "Thumbs up? Sentiment Classification Using Machine Learning Techniques," Proceedings of the ACL-02 Conference on Empirical Methods in Natural Language Processing, Vol. 10, 2002, pp. 79-86.
- [24] B. Sandvik, "Thematic Mapping Engine," MSc dissertation in Geographical Information Science, Institute of Geography, School of Geosciences, University of Edinburgh, 2008.
- [25] J. Wernecke, "The KML Handbook: Geographic Visualisation for the Web," Addison-Wesley Professional, 1 st Edition, 2008.
- [26] ESRI Shapefile Technical Description, An ESRI White Paper, July 1998, 34 pages. Available from: http://www.esri.com/ library/whitepapers/pdf/shapefile.pdf [Last accessed: 6 August 2013]