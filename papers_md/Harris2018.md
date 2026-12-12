## Searching for Diverse Perspectives in News Articles: Using an LSTM Network to Classify Sentiment

## Christopher Harris

Department of Computer Science University of Northern Colorado Greeley, CO 80639

elections. However, there are ways to evaluate and categorize this variation in reporting. Sentiment analysis, which has been widely applied to classifying movie and product reviews, could also be applied to the sentiment used in reporting news articles, particularly those that focus on a specific named entity. Although early approaches in sentiment analysis suffered from poor accuracy, recent advances - particularly applying deep learning techniques such as Recurrent Neural Networks (RNNs) - have increased its accuracy and can even distinguish the sentiment between different named entities when an article contains references to more than one entity.

It is important for search systems to work with named entities containing both informal text (i.e., blog posts) and formal text (i.e., news articles). To this end, it is also important to distinguish these different types of sources to the user. When information on a named entity appears from a verified news source, it carries a different weight (in terms of authenticity) from a blog posting from a non-expert; the user should be made aware of this provenance in the search results and be able to filter the search results based on the verifiability of the news.

With the rise in social media as a user's primary news source [9], misleading news articles called fake news have clouded many users' ability to determine if a news article has merit or if it is a deliberate attempt to misinform and spread a hoax. Recently, more attention from the NLP community has been placed on identifying fake news, which we define as propaganda disguised as real news that is created to mislead readers and damage a person's, an agency's, or an entity's reputation.

A study conducted following the 2016 election found 64% of adults indicated that fake news articles caused a great deal of confusion and 23% said they had shared fabricated articles themselves - sometimes by mistake and sometimes intentionally [3]. We believe that sentiment analysis, when done properly, can be used to separate news from genuine news sources from fake news. We explore this concept briefly in this paper.

## BACKGROUND AND MOTIVATION

Performing queries and obtaining news articles are tasks that rank only behind sending email as the most common internet activities, with 91% and 76% of users reportedly engaging in these activities, respectively [10]. Overall, the internet has grown in importance as a source of information and news on

## ABSTRACT

When searching for emerging news on named entities, many users wish to find articles containing a variety of perspectives. Advances in sentiment analysis, particularly by tools that use Recurrent Neural Networks (RNNs), have made impressive gains in their accuracy handling NLP tasks such as sentiment analysis. Here we describe and implement a special type of RNN called a Long Short Term Memory (LSTM) network to detect and classify sentiment in a collection of news articles. Using an interactive query interface created expressly for this purpose, we conduct an empirical study in which we ask users to classify sentiment on named entities in articles and then we compare these sentiment classifications with those obtained from our LSTM network. We compare this sentiment in articles that mention the named entity in a collection of news articles. Last, we discuss how this analysis can identify outliers and help detect fake news articles.

## Author Keywords

Sentiment analysis; RNN; LSTM; named entities; artificial neural networks; news analysis; fake news.

## ACM Classification Keywords

I.5.1 [Pattern Recognition]: Models → Neural nets; I.2.7 [Artificial Intelligence] → Natural Language Processing. H.3.3 [Information systems] → Information retrieval diversity

## INTRODUCTION

Named entities, which we define as information units such as person, organization and location names, are extremely popular components of user queries. For example, Yin and Shah found that nearly 30% of searches on the Bing search engine were simply a named entity and 71% of searches contained a named entity as part of the query string [13]. Thus, the proper identification and handling of named entities is essential to provide an excellent search experience.

There has been a growing number of voices who claim bias in reporting from media sources, particularly (but not limited to) named entities in politics and entertainment. News articles covering the same named entity can be reported from a variety of perspectives, some sympathetic to the subject while others are far less so - a phenomenon widely noted during two 2016 events: the U.K. Brexit vote and U.S.

© 2018. Copyright for the individual papers remains with the authors. Copying permitted for private and academic purposes.

ESIDA '18, March 11, Tokyo, Japan.

named entities. As of August 2017, 43% of Americans report often obtaining their news online, quickly approaching the 50% who often obtain news by television. This 7% gap has narrowed considerably from the 19% gap between the two sources found only 18 months earlier [6].

## The Role of Social Media

Social media platforms such as Facebook and Twitter have transformed how news is created and disseminated. News content on any named entity can be spread among users without substantial third-party filtering, fact-checking, or editorial judgment on this information. It is now possible for a non-expert user with no prior reputation on a news topic to reach as many readers as the verified sources such as the Washington Post, CNN, or the BBC [1].

With social media, unsurprisingly, users tend to communicate with others having a similar political ideology, affecting the ability for them to gain a balanced perspective. Of the Facebook articles involving national news, politics, or world affairs, only 24% of liberals and 35% of conservatives have exposure to other perspectives through shares on social media [2]. Therefore, most social media users who wish to gain a different perspective on a named entity require a convenient yet customizable interface to search these articles and view information on these different perspectives. Although websites like Allsides 1 use a bias rating system to illustrate the spectrum of reporting on a liberal-conservative bias, to our knowledge, no search interface has been created to classify news articles based on the sentiment used in the text.

Figure 1: An example illustrating the vector representation of terms in the phrase "She was excellent at helping others but found the task boring" illustrating the polarity along the x-axis and subjectivity along the y-axis. Magnitude is represented as the length of the vector. Vertical blue lines represent the boundaries between sentiment classes, with a tighter range for terms labeled subjective as compared with those labeled as objective.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000000_9239fb687eec03262a1d0689897bb523bc47398b999ec7a3c42ef71f3d831476.png)

[Figure Type]: Conceptual diagram illustrating a two-dimensional semantic space for evaluating subjective/objective qualities, with directional vectors and emoji-based affective markers.

Detailed explanation:

The figure presents a Cartesian coordinate system centered at the origin (0,0), with horizontal and vertical axes labeled “negative” to “positive” (x-axis) and “objective” to “subjective” (y-axis). The x-axis spans from -1.0 to 1.0, marked at intervals of 0.2: -1.0, -0.6, -0.2, 0.0 (implied center), 0.2, 0.6, 1.0. The y-axis also spans from -1.0 to 1.0, labeled “objective” at the bottom and “subjective” at the top.

Three colored directional vectors originate from the origin:
- A green vector labeled “excellent” points into the first quadrant (positive x, positive y), indicating high positivity and high subjectivity.
- A yellow vector labeled “boring” points into the second quadrant (negative x, positive y), indicating low positivity and high subjectivity.
- A light green vector labeled “helping” points into the fourth quadrant (positive x, negative y), indicating moderate-to-high positivity and low subjectivity (i.e., more objective).

Below the x-axis, five emoji icons are aligned horizontally, each positioned approximately under specific x-values:
- At x ≈ -1.0: red sad face (frowning, downturned mouth)
- At x ≈ -0.6: yellow sad face (frowning, downturned mouth)
- At x ≈ 0.0: yellow neutral face (straight mouth)
- At x ≈ 0.4: green happy face (smiling, curved upward mouth)
- At x ≈ 1.0: green very happy face (wide smile, closed eyes)

These emojis visually map affective valence along the x-axis: from strongly negative (red) to strongly positive (green).

Two faint blue diagonal lines frame the plot area, sloping inward toward the center — possibly representing boundaries or thresholds for acceptable ranges, though no legend or annotation defines their meaning.

Key takeaways:
- The diagram models evaluation dimensions where “subjective” and “objective” are orthogonal axes, and “positive/negative” is the primary valence axis.
- “Excellent” combines high positivity and high subjectivity; “boring” combines low positivity and high subjectivity; “helping” combines moderate-to-high positivity with lower subjectivity (more objective utility).
- The emoji row provides an intuitive, affective calibration of the x-axis, mapping numerical values to emotional responses.
- No units are specified; all values appear normalized between -1.0 and 1.0.
- The figure likely originates from a psychometric, UX research, or AI evaluation context where human perception (subjective) and functional outcome (objective) are jointly modeled.

No speculation beyond visual elements is included. All descriptions are grounded in visible labels, positions, colors, and shapes.

1 https://www.allsides.com/unbiased-balanced-news

## Sentiment Analysis

News articles shared on social media are often used to incite affective behavior in readers [7] and are ideal for sentiment classification. Sentiment analysis is an area of Natural Language Processing (NLP) that examines and classifies the affective states and subjective information about a topic or entity. The research question we wish to examine is how well machine classified sentiment analysis is correlated with the sentiment as determined by users (which we set as our ground truth). We do this by looking at the subjectivity/objectivity, the polarity, and the magnitude of sentiment in the text of the article at the sentence level while keeping track of contextual issues such as anaphora resolution. By creating a two-dimensional vector to represent the sentiment for each named entity in each sentence (see Figure 1), we can create an overall vector to match this to the overall sentiment of the article. In Figure 1, the blue lines represent the boundaries between the classifications of sentiment, from very negative to very positive. Note that some of the boundary lines between sentiment ratings (the blue lines) are not strictly vertical; if a word is more objective, the threshold for it to be at the extremes (either very positive or very negative) is lower than that when the term is denoted as subjective. We discuss how we classify these terms in the next section.

## Long Short Term Memory (LSTM) Models

We use the LSTM model introduced by Hochreiter and Schmidhuber [8], and subsequently modified to include forget gates as implemented by Gers, Schmidhuber, Cummins in [4] and by Graves in [5]. LSTMs have been traditionally applied to machine translation efforts, but here we apply them to classifying sentiment.

With RNNs, a weight matrix is associated with the connections between the neurons of the recurrent hidden layer. The purpose of this weight matrix is to model the synapse between two neurons. During the gradient backpropagation phase of a traditional neural network, the gradient signal can be multiplied many times by this weight matrix, which means it have a disproportionately strong influence on the learning process.

When weights in this matrix are small (i.e., the leading eigenvalue of the weight matrix &lt; 1.0), a situation called vanishing gradients can occur. In this situation, the gradient signal gets so small that learning either becomes very slow or may stop completely. This has a negative impact on learning the long-term dependencies in the data. However, when the weights in this matrix are large (i.e., the leading eigenvalue of the weight matrix &gt; 1.0), the gradient signal can become so large that learning will diverge, which is often referred to as exploding gradients.

Minimizing the vanishing and exploding gradients is the primary motivation behind the LSTM model. This model introduces a new structure called a memory cell (see Figure 2). A memory cell is comprised of four main elements: (a) an input gate, (b) a neuron with a self-recurrent connection, (c) a forget gate, and (d) an output gate. The self-recurrent connection maintains a weight very close to 1.0. Its purpose is to ensure that from one timestep to the next, barring any outside interference, the state of a memory cell will remain constant. The gates serve to modulate the interactions between the memory cell itself and its environment. The input gate can allow incoming signal to alter the state of the memory cell or block it. On the other hand, the output gate can allow the state of the memory cell to affect other neurons. Last, the forget gate modulates the memory cell's selfrecurrent connection, allowing the cell to remember to ignore, or forget, its previous state.

Figure 2: Illustration of an LSTM memory cell.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000001_0358dfe317b9776c550dc23f8422d002f731243ec2ffe7989571582c43912d00.png)

[Figure Type]: System Architecture Diagram

This figure illustrates the internal structure and data flow of a single memory cell unit, commonly referred to as a "memory cell" in neural network architectures—specifically, it depicts the canonical structure of a Gated Recurrent Unit (GRU) or a simplified Long Short-Term Memory (LSTM) cell. The diagram is schematic and functional, not quantitative.

**Modules and Components:**
- **Memory Cell Input**: An external input signal entering from the left side of the gray rectangular block.
- **Input Gate**: A control mechanism (gate) that regulates how much of the new input is allowed to update the internal state. It receives the memory cell input and modulates its passage into the core memory unit.
- **Output Gate**: A control mechanism that regulates how much of the current internal state is exposed as output. It sits between the core memory unit and the memory cell output.
- **Forget Gate**: A control mechanism that determines how much of the previous internal state should be retained or discarded before updating. It receives feedback from the self-recurrent connection and modulates the retention of prior information.
- **Self-Recurrent Connection**: A dotted line looping back from the output of the memory cell (or its internal state) to the forget gate. This represents the feedback loop essential for maintaining temporal dependencies across time steps in recurrent networks.
- **Core Memory Unit**: Represented by the white rectangle inside the gray block. This is where the hidden state (internal memory) is updated and stored. It receives input from the input gate and is influenced by the forget gate’s decision on what to retain.
- **Memory Cell Output**: The final output signal exiting to the right, determined by the output gate’s modulation of the core memory unit’s state.

**Directional Data Flows:**
1. External input enters via “memory cell input” → passes through “input gate” → feeds into core memory unit.
2. Previous state (via “self-recurrent connection”) → feeds into “forget gate” → modulates how much of the previous state is retained in the core memory unit.
3. Core memory unit → passes through “output gate” → produces “memory cell output”.
4. “Memory cell output” also feeds back via “self-recurrent connection” to influence the “forget gate” at the next time step (implied by the loop).

**Technical Relevance:**
This architecture enables the memory cell to selectively retain, update, and output information over time, making it suitable for sequence modeling tasks such as language modeling, speech recognition, and time-series prediction. The gating mechanisms allow the network to learn when to remember or forget information, mitigating the vanishing gradient problem common in vanilla RNNs.

**Key Takeaways:**
- The diagram represents a gated recurrent memory unit with three distinct gates: input, forget, and output.
- Feedback via the self-recurrent connection enables temporal dependency modeling.
- All components are logically interconnected to regulate information flow into, within, and out of the memory state.
- No numerical values or axes are present; this is purely a structural representation.

The following equations illustrate how a layer of memory cells is updated at timestep t. We define xt and ht as the input and output, respectively, to the memory cell layer at time t, Wi, Wf, Wc, Wo, hidden-state-to-hidden-state matrices Ui, Uf, Uc, Uo, are the weight matrices, and bi, bf, bc and bo are the bias vectors. First, we determine the values for the input gate, it, and the candidate values for the states of the memory cells at time t, �� t:

$$( 1 ) \, \mathbf i _ { t } = \sigma ( W _ { \mathbf i } x _ { t } + \mathbf U _ { \mathbf i } h _ { ( t - 1 ) } + \mathbf b _ { \mathbf i } )$$

$$( 2 ) \, \tilde { C } _ { \ddagger } = \tanh ( W _ { e } x _ { i } + U _ { e } h _ { ( t - 1 ) } + b _ { c } )$$

Next, we compute the value for ft, the activation of the memory cells' forget gates, at time t:

$$( 3 ) \, f _ { t } = \sigma ( W _ { f } x _ { t } + U _ { f } h _ { ( t - 1 ) } + b _ { f } )$$

Given the value of the input gate activation it, the forget gate activation, ft, and the candidate state value, �� t, we can compute Ct, the memory cells' new state, at time t:

$$( 4 ) \, C _ { t } = i _ { t } \ast \tilde { C } _ { t } + f _ { t } \ast C _ { ( t - 1 ) }$$

where * denotes a point-wise (Hadamard) multiplication operator. Once we obtain the new state of the memory cells, we can compute the value of their output gates, ot, and their outputs, ht:

$$( 5 ) \, 0 _ { \uparrow } = \sigma \, ( W _ { o } x _ { t } + U _ { o } h _ { ( t - 1 ) } + b _ { o } )$$

$$( 6 ) \, h _ { t } = 0 \mathbf { \mathbf { t } } ^ { * } \tanh ( C _ { t } )$$

Our model is a variation of the standard LSTM model; here the activation of a cell's output gate is independent of the memory cell's state �� t.

This variation allows us to compute equations (1), (2), (3), and (5) in parallel, improving computational efficiency. This is possible because none of these four equations rely on a result produced by any of the other three. We achieve this by concatenating the four matrices �∗ into a single weight matrix W, performing the same concatenation on the four weight matrices �∗ to produce the matrix �, and the four bias vectors �∗ to produce the vector b. Then, the pre-nonlinearity activations can be computed with:

$$( 7 ) \ z = W x _ { t } + U h _ { ( t - 1 ) } + b$$

The result is then sliced to obtain the pre-nonlinearity activations for i, f, �� t, and o. These non-linearity activations are then applied independently to their respective cells.

Our model is composed of a single LSTM layer followed by an average pooling and a logistic regression layer as illustrated in Figure 3. From an input sequence x0, x1, x2, ..., xn, the memory cells in the LSTM layer will produce a representation sequence h0, h1, h2, ..., hn. This representation sequence is then averaged over all n timesteps resulting in representation, h. Last, this representation is fed to a logistic regression layer whose target is the class label associated with the input sequence, which is the five ordinal levels of sentiment, ranging from very positive to very negative. To map these vectorized terms (as seen in Figure 1) to an ordinal value for sentiment, we take the cosine of the term vector.

Figure 3: It is composed of a single LSTM layer followed by mean pooling over time and logistic regression.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000002_7f18de78fb56da3a7031628a2af5b1eb8442df47e5343166d4a0d1a9dcdd38a4.png)

[Figure Type]: System Architecture Diagram

This figure illustrates a deep learning model architecture composed of sequential layers for processing input data through recurrent neural networks and aggregating outputs for classification.

1. **Modules and Layers:**
   - **Input Layer:** The model begins with an input layer that receives a sequence of inputs denoted as \( X_0, X_1, \ldots, X_n \).
   - **LSTM Layers:** The inputs are processed through a series of Long Short-Term Memory (LSTM) layers. Each LSTM layer produces a hidden state output, labeled as \( h_0, h_1, \ldots, h_n \).
   - **Mean Pooling Layer:** The hidden states from the LSTM layers are aggregated using a mean pooling operation. This layer computes the average of the hidden states \( h_0, h_1, \ldots, h_n \) to produce a single vector \( h \).
   - **Logistic Regression Layer:** The pooled vector \( h \) is then fed into a logistic regression layer, which performs the final classification.

2. **Directional Data Flows:**
   - **Input to LSTM:** Arrows indicate that each input \( X_i \) flows into the corresponding LSTM layer.
   - **LSTM to Mean Pooling:** Arrows show that the hidden states \( h_i \) from each LSTM layer flow into the mean pooling layer.
   - **Mean Pooling to Logistic Regression:** An arrow indicates that the pooled vector \( h \) flows into the logistic regression layer.

3. **Mathematical Operations:**
   - **LSTM Operation:** Each LSTM layer processes its input and produces a hidden state \( h_i \). The exact mathematical operation within the LSTM is not specified but typically involves gating mechanisms to control the flow of information.
   - **Mean Pooling Operation:** The mean pooling layer computes the average of the hidden states:
     \[
     h = \frac{1}{n+1} \sum_{i=0}^{n} h_i
     \]
   - **Logistic Regression Operation:** The logistic regression layer applies a logistic function to the pooled vector \( h \) to produce a probability distribution over the classes.

4. **Key Takeaways:**
   - The architecture is designed to handle sequential data by leveraging the capabilities of LSTM layers to capture temporal dependencies.
   - Mean pooling is used to aggregate the information from all time steps into a single representation.
   - Logistic regression is employed as the final classifier, suggesting a binary or multi-class classification task.

This structured explanation provides a comprehensive overview of the system architecture depicted in the figure, detailing the modules, data flows, and mathematical operations involved.

## INTERFACE COMPONENTS

Figure 4 illustrates the flow of a user query involving a named entity on our interactive query interface. In this section, we describe the major steps and related interfaces.

## Data Collection

We use a collection of 433,175 news articles scraped from 211 formal and informal news sources. Of the 211 news sources, 109 of these are from verified sources. We determine verified sources as those from Media Bias/Fact Check that indicate a factual reporting score of "high". The articles in our collection are on a variety of topics, but all are written in English, have publication dates from 2012-2017, and are available on the internet (although some are available only through paywalls). Figure 5 illustrates the distribution of news articles, news sources, and verified sources for each year in our collection.

Figure 4: Flow diagram showing the major components of the search system.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000003_e9b8157eb53e8adfd192ebdbc2d7872782f1de401f9f3751d3088da9e97e688e.png)

[Flowchart]: This diagram illustrates a multi-stage system architecture for processing user queries related to named entities, integrating external knowledge sources and sentiment analysis. The process begins with a user (represented by a silhouette at the left) initiating a “Query” via a laptop interface.

The workflow proceeds sequentially through five main modules:

1. **Query** → User input is captured and passed to the next stage.
2. **Identify Named Entities** → The system extracts potential named entities (e.g., persons, organizations, locations) from the query text.
3. **Named Entity Disambiguation** → Resolves ambiguity among identified entities using information from **Wikipedia**, which is shown as an external knowledge base connected bidirectionally to this module (indicating both retrieval and possibly feedback or refinement).
4. **Detect News on Named Entities** → Searches news sources for articles or reports pertaining to the disambiguated entities. This step receives input from **News Sources**, depicted as a rounded rectangle feeding into the detection module.
5. **Filter/Sort Results** → Applies filtering and sorting logic to the detected news items. This module interacts bidirectionally with **Sentiment Analysis**, suggesting that sentiment scores influence how results are filtered or ranked — and conversely, filtering may affect which sentiments are considered.

A feedback loop exists from the final output (after Filter/Sort Results) back to the user, indicating that processed results are returned for review or further interaction.

Key technical takeaways:
- The system integrates structured NLP tasks (entity identification, disambiguation) with external knowledge bases (Wikipedia) and dynamic data streams (news sources).
- Sentiment analysis is not merely post-processing but actively influences result ranking/filtering, implying a relevance-weighted output based on public opinion.
- Bidirectional connections suggest iterative refinement: e.g., Wikipedia may be queried again after initial disambiguation; sentiment analysis may adjust filters based on emerging sentiment patterns.
- The architecture supports real-time or near-real-time information retrieval and contextualization for users seeking entity-specific news with sentiment-aware prioritization.

This flowchart represents a sophisticated pipeline combining natural language processing, knowledge integration, and opinion mining for intelligent news aggregation around named entities.

The processing of the data in the collection was designed to be done quickly. Using a single server, we were able to index, detect and classify sentiment for the entire collection of 433,175 articles in approximately 4 minutes, allowing us to handle emergent stream data (i.e. Twitter) with only a minor delay.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000004_9f2fcac4d27dffd7977b2e56ab30250138042b2dc79d2675c356e51e6fd4ec65.png)

[Figure Type]: Bar Chart

The figure is a grouped bar chart titled “Number of Articles in the Collection by Year.” It displays two categories of data across six consecutive years (2012–2017):

- **Legend Categories**:
  - Blue bars: “No. of Articles”
  - Orange bars: “No. of Verified Articles”

- **Axis Labels and Units**:
  - Horizontal axis (x-axis): Years, labeled as 2012, 2013, 2014, 2015, 2016, 2017.
  - Vertical axis (y-axis): Number of articles, scaled from 0 to 120,000 in increments of 20,000. No explicit unit (e.g., “articles”) is stated on the axis label, but context implies count.

- **Exact Numerical Values (Estimated from Visual Scale)**:
  - **2012**:
    - No. of Articles: ~39,000
    - No. of Verified Articles: ~30,000
  - **2013**:
    - No. of Articles: ~52,000
    - No. of Verified Articles: ~43,000
  - **2014**:
    - No. of Articles: ~58,000
    - No. of Verified Articles: ~47,000
  - **2015**:
    - No. of Articles: ~77,000
    - No. of Verified Articles: ~63,000
  - **2016**:
    - No. of Articles: ~99,000
    - No. of Verified Articles: ~86,000
  - **2017**:
    - No. of Articles: ~110,000
    - No. of Verified Articles: ~95,000

- **Primary Quantitative Trends**:
  - Both “No. of Articles” and “No. of Verified Articles” show consistent year-over-year growth from 2012 to 2017.
  - The absolute difference between total articles and verified articles remains relatively stable (~9,000–15,000), though the percentage of verified articles increases slightly over time (from ~77% in 2012 to ~86% in 2017).
  - The largest absolute increase occurs between 2015 and 2016 for both categories (~22,000 for total articles, ~23,000 for verified articles).
  - In 2017, the collection reaches its peak with approximately 110,000 total articles and 95,000 verified articles.

- **Confidence Intervals / Precision**:
  - Values are estimated visually based on grid lines; exact figures are not provided in the chart. Confidence in estimates is moderate due to lack of precise labeling or error bars.

- **Key Takeaways**:
  - The dataset reflects steady expansion of an article collection over six years, with verification processes keeping pace with growth.
  - The ratio of verified to total articles improves over time, suggesting increasing quality control or curation efficiency.
  - The chart does not indicate any anomalies, plateaus, or declines — it is a monotonic upward trend for both metrics.

No speculation beyond visual data is included. All observations are grounded in the plotted bars and axis scales.

Figure 5: Number of articles (top) and number of unique sources (bottom) in our collection, by publication date of the article.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000005_598ffb3ac1684d40ec4887e65c875c15ae4304c496fc7a12a6b0a0cbbc036503.png)

[Figure Type]: Bar Chart

The figure is a grouped bar chart titled “Number of Sources in the Collection by Year.” It displays two categories of data across six consecutive years (2012–2017):

- **Legend Categories**:
  - Green bars: “No. of Unique Sources”
  - Yellow bars: “No. of Unique Verified Sources”

- **Axis Labels and Units**:
  - Vertical (Y) axis: Labeled “Number of Sources,” with numerical scale from 0 to 180 in increments of 20. No explicit unit (e.g., “sources”) is specified beyond the label itself.
  - Horizontal (X) axis: Represents calendar years from 2012 to 2017.

- **Exact Numerical Values (Estimated from Visual Alignment with Gridlines)**:

  *2012*:
  - Unique Sources (green): ~87
  - Unique Verified Sources (yellow): ~53

  *2013*:
  - Unique Sources: ~94
  - Unique Verified Sources: ~68

  *2014*:
  - Unique Sources: ~100
  - Unique Verified Sources: ~76

  *2015*:
  - Unique Sources: ~124
  - Unique Verified Sources: ~95

  *2016*:
  - Unique Sources: ~140
  - Unique Verified Sources: ~101

  *2017*:
  - Unique Sources: ~165
  - Unique Verified Sources: ~120

- **Primary Quantitative Trends**:
  - Both metrics show consistent year-over-year growth from 2012 to 2017.
  - The number of unique sources grows more rapidly than verified sources, maintaining a persistent gap (~35–45 units) throughout the period.
  - In 2017, unique sources reach their maximum observed value (~165), while verified sources peak at ~120 — still approximately 27% lower than total unique sources.
  - The ratio of verified to unique sources increases over time: from ~61% in 2012 (53/87) to ~73% in 2017 (120/165), indicating improving verification coverage relative to collection size.

- **Confidence Intervals / Uncertainty**:
  - No error bars or confidence intervals are provided; values are estimated visually based on alignment with horizontal gridlines. Precision is limited to ±2–3 units depending on bar height interpolation.

- **Key Takeaways**:
  - The collection has expanded significantly over six years, with both raw and verified source counts growing steadily.
  - Verification efforts have kept pace with collection growth, though a residual unverified portion remains substantial.
  - The data suggests an active curation process where new sources are added annually, and a subset undergoes verification — possibly for quality control, reliability, or metadata enrichment.

This visualization supports longitudinal analysis of source accumulation and validation efficacy within a digital or bibliographic collection system.

## Training of the LSTM Network

The dataset used for training is the recently proposed Stanford Sentiment Treebank [11], which includes fine grained sentiment labels for 215,154 phrases in the parse trees of 11,855 sentences. In our experiment, we focus in sentiment prediction of complete sentences with respect to the named entities contained within each sentence.

For our LSTM, we use a use the softsign activation function over tanh; it is faster than softmax and there is a smaller probability of saturation (i.e., having a gradient that approaches 0). We evaluated our training set over 20 epochs,

(which was empirically determined). We use a learning rate of 10 -5 , an L2 regularization weight of 0.009, and dropout value of 1.0.

## Interactive Query Interface

Figure 6 shows the interactive query interface used in our study. The query interface is designed to give users as much information to refine their search based on the sentiment of the search results. The interface is divided into two columns. The left column contains an area to enter and refine queries, a checkbox for the user to only have results from verified sources returned, several checkboxes to determine the types of sentiments to include, from very negative to very positive. At the bottom of the left-hand column, the most popular search terms not used in the user query appear in the results, with color coding to indicate the sentiment of the term.

In the right-hand column, we have a display of the article counts by sentiment, and the top-ranked search results. Users are also given the ability to sort the search results based on relevance, date, sentiment, or verified source.

Next to each search result, users can see the sentiment our approach has indicated for that article, as well as an indication if the article is from a verified source.

We implemented searches on our collection using Indri, a scalable open-source search engine [12]. Indri works well with smaller queries, which are typically used in searches on named entities.

Figure 6: The Interactive Query Interface for searching our collection, showing an example query. The sentiment we derive from each article is represented as the sentiment of the article.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000006_c897075d3598831a10668519c8eba49858c16255bd27fe44d30252fc91a816ed.png)

[Figure Type]: System Interface / Search Tool UI

This figure displays the user interface of “NewsTone,” a news search tool that categorizes articles by emotional tone (positive, neutral, negative) using emoji-based indicators. The interface is structured into three main functional areas: search configuration, tone distribution visualization, and ranked search results.

—

1. SEARCH CONFIGURATION PANEL (Left Side)

- Title: “NewsTone — searching news with attitude”
- Search Bar:
  - Query: “roy moore +alabama +election”
  - Magnifying glass icon indicates search execution.
  - Result count: “1305 articles found (571 by verified sources)”
- Checkbox: “use verified sources (✓) only” — currently checked.
- Tone Filter Section:
  - Label: “include in search results?”
  - Five emoji icons representing tones:
    - Red frowning face (negative) — unchecked
    - Yellow neutral face — unchecked
    - Yellow smiling face — unchecked
    - Green smiling face — unchecked
    - Dark green smiling face — unchecked
  - All tone filters are currently unselected, meaning all tones are included in results.
- Additional Search Terms Panel:
  - Label: “additional search terms (click to add)”
  - Clickable tags with pre-defined keywords:
    - Green tag: “judge”
    - Yellow tag: “wife”
    - Orange tag: “underage”
    - Orange tag: “senate”
    - Red tag: “sexual misconduct”
  - These appear to be clickable filters or expandable terms for refining searches.

—

2. TONE DISTRIBUTION VISUALIZATION (Top Right)

- Title: “article counts, by tone”
- Horizontal bar chart with five color-coded segments corresponding to emoji tones:
  - Red (negative): 491 articles
  - Yellow-orange (neutral): 503 articles
  - Yellow (slightly positive): 120 articles
  - Light green (positive): 124 articles
  - Dark green (very positive): 67 articles
- Each segment has an associated emoji above it:
  - Red: frowning face 😠
  - Yellow-orange: neutral face 😐
  - Yellow: slightly smiling face 🙂
  - Light green: smiling face 😊
  - Dark green: very happy face 😄
- Quantitative trend: Neutral tone dominates (503), followed closely by negative (491). Positive tones are significantly fewer, with “very positive” being the least represented (67).

—

3. SEARCH RESULTS PANEL (Bottom Right)

- Title: “search results, ordered by relevance”
- Dropdown menu: “relevance” (currently selected; other options not visible)
- List of 5 article snippets, each with:
  - Emoji indicating article tone:
    - First result: yellow neutral face 😐
    - Second result: yellow neutral face 😐
    - Third result: red frowning face 😠
    - Fourth result: yellow neutral face 😐
    - Fifth result: yellow neutral face 😐
  - Headline (hyperlinked):
    1. “Steve Bannon to rally with Roy Moore again on eve of Alabama special election” — Washington Examiner ✓
    2. “Roy Moore vs. Doug Jones latest Alabama Senate race poll: Moore up by 7 points; Can Jones win?” — AL.com ✓
    3. “We now wait to see if the people of Alabama really can justify voting for Roy Moore” — The Independent ✓
    4. “Alabama voters struggle with whether to support Roy Moore” — CNN ✓
  - Source name followed by a green checkmark icon (indicating “verified source”)
- Scrollbar on right edge suggests more results below.

—

Key Takeaways:

- NewsTone is designed to allow users to filter and analyze news articles based on emotional tone, which may be useful for sentiment analysis, media bias assessment, or public opinion tracking.
- The current search focuses on Roy Moore’s candidacy in Alabama’s special election, yielding 1,305 articles, half of which are from verified sources.
- Tone distribution reveals a near-even split between negative and neutral coverage, with minimal positive framing — suggesting polarized or critical media coverage.
- The interface supports granular filtering via tone selection and keyword tagging, enabling targeted research or monitoring.
- Verified sources are prominently marked, implying trustworthiness weighting in the ranking algorithm.
- The system appears to be a prototype or early-stage tool, given its simple UI and limited result display.

—

No mathematical operations or directional data flows are depicted beyond implicit filtering and sorting logic. No confidence intervals or statistical measures are provided. The figure is

## Detecting Ambiguous Named Entities

To ensure we are tracking the correct named entity, when appropriate, we need to disambiguate potentially confounding entities. We use an API from Wikipedia to check for a disambiguation page on that user-provided named entity. If one is found, we obtain the different categories, if any, that are provided by Wikipedia. Figure 7 shows an example of a search on "Michael Jackson" and the categories containing entities named "Michael Jackson". This allows users to narrow their search to the correct entity, reducing the possibility of confounding results from mistakenly grouping disparate entities together.

Figure 7: The disambiguation page for Michael Jackson. Categories are pulled from Wikipedia through their API, allowing the user to find the correct Michael Jackson. Note the shortcut in the upper right-hand side linking to the most popular named entity.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000007_720330174a80dd895785fc628a1a10c56e45eb9721e182b45fcd7063498cb68b.png)

[Figure Type]: User Interface Screenshot of a News Search System with Disambiguation Feature

This figure displays a screenshot of a web-based news search interface named “NewsTone,” with the tagline “searching news with attitude.” The interface is designed to handle ambiguous search queries by prompting users to disambiguate between multiple entities sharing the same name.

Key components and their functions:

1. **Search Bar and Query Input**:
   - A text input field contains the query: “Michael Jackson”.
   - Adjacent to it is a magnifying glass icon, indicating a search function.
   - Below the search bar, a status message reads: “2921 articles found (2077 by verified sources)”, indicating the volume of results returned for the query.

2. **Verification Filter**:
   - A checkbox labeled “use verified sources only” is present. It is checked (indicated by a green checkmark inside a box), meaning the system is currently filtering results to include only content from verified sources.

3. **Disambiguation Prompt Box (Right Panel)**:
   - Titled: “Is this what you are looking for?”
   - Contains an image of Michael Jackson performing on stage.
   - Text below the image states: “This Michael Jackson appears in 91% of all news articles. Click to select.”
   - This suggests the system has identified a dominant entity (the entertainer) and offers it as a likely candidate for user selection.

4. **Ambiguity Resolution Panel (Main Content Area)**:
   - Headline: “We found too many Michael Jacksons!”
   - Instruction: “Please indicate which categories the Michael Jackson you are seeking is related to”
   - Six mutually exclusive category checkboxes are provided:
     - Music and Songs
     - Film, television, books, radio, and other media
     - Politics, officials, military
     - Science
     - Sports
     - Other uses
   - These categories allow the user to specify the context of the entity they intend to search for, enabling the system to refine results accordingly.

Technical Relevance and Design Intent:
- The interface demonstrates a named entity disambiguation (NED) system integrated into a news retrieval platform.
- It addresses the common problem of homonyms in information retrieval — where multiple distinct entities share the same name.
- The system uses statistical prevalence (“appears in 91% of all news articles”) to suggest the most probable entity, while still allowing user override via categorical selection.
- The inclusion of “verified sources” indicates a focus on credibility and source reliability, which is critical in news aggregation systems.
- The UI design prioritizes clarity and user guidance, using visual hierarchy (bold text, icons, color-coded checks) to direct attention to key actions.

Key Takeaways:
- The system successfully detects ambiguity in the query “Michael Jackson” and responds with a structured disambiguation workflow.
- It leverages metadata (source verification, article frequency) to assist users without requiring manual refinement upfront.
- The interface supports both automated inference (via the 91% statistic) and explicit user control (via category selection), balancing efficiency with precision.
- The presence of “verified sources” implies a backend mechanism for source authentication, enhancing trustworthiness of retrieved content.

No numerical trends, confidence intervals, or mathematical operations are depicted beyond the stated percentages and counts. No directional data flows or layered architecture are visible — this is a static UI snapshot, not a system diagram. The image serves as evidence of a user-centered design approach to resolving semantic ambiguity in real-time search environments.

## Detecting Verified Sources

As described earlier, we allow users to search on only verified news sources or all sources. This allows users to examine both informal and formal sources. We describe how we verify sources in the Data Collection section. Figure 8 shows search results without the verified sources only checkbox checked, allowing unverified sources.

Figure 8: The Interactive Query Interface for searching our collection, showing search results containing unverified sources

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000008_5cc0044769d37382056ddfa608870d77231035168b869c63ce2595f845b5209a.png)

[Figure Type]: System Interface / Search Tool UI

This figure displays the user interface of “NewsTone,” a news search tool designed to filter and rank articles by emotional tone (attitude). The interface is structured into functional zones for input, filtering, and result display.

—

**1. Header Section:**
- Title: “NewsTone” in red and green text.
- Subtitle: “searching news with attitude” — indicating the tool’s purpose is sentiment-based filtering.
- Search bar: Contains query “Andrea Merkel +election”.
- Magnifying glass icon next to search bar — standard search trigger.
- Below search bar: “704 articles found (263 by verified sources)” — total results and subset from verified outlets.

—

**2. Filtering Controls:**
- Checkbox: “use verified sources (✓) only” — currently checked, limiting results to 263 verified-source articles.
- “include in search results?” section: Horizontal row of six emoji icons representing tone categories:
  - Red frowning face (negative)
  - Orange frowning face (somewhat negative)
  - Yellow neutral face (neutral)
  - Light green smiling face (somewhat positive)
  - Dark green smiling face (positive)
  - Grayed-out X icon (exclude all tones? or placeholder — likely “exclude all” or “no filter”)
  These allow users to toggle inclusion/exclusion of specific sentiment categories.

—

**3. Additional Search Terms Panel:**
- Label: “additional search terms (click to add)”
- Grid of clickable tags with color-coded sentiment indicators:
  - Green tags: “Germany”, “talks”, “Europe” → associated with positive/neutral sentiment?
  - Yellow tags: “government”, “CDU”, “CSU”, “SPD”, “FDP”, “Grand Coalition” → possibly neutral or context-dependent; “Grand Coalition” may be politically significant but not inherently positive/negative.
  Note: Color coding here does not directly map to the tone scale above — it may indicate topic relevance or pre-tagged sentiment associations within the system.

—

**4. Tone Distribution Bar (Top Right):**
- Title: “article counts, by tone”
- Horizontal bar divided into five segments, each labeled with count and emoji:
  - Red (negative): 117
  - Orange (somewhat negative): 144
  - Yellow (neutral): 290
  - Light green (somewhat positive): 137
  - Dark green (positive): 16
- Total matches search result count (117+144+290+137+16 = 704).
- Visual trend: Neutral tone dominates (290), followed by somewhat negative (144) and negative (117); positive tones are minimal (16).

—

**5. Search Results Panel (Bottom Right):**
- Header: “search results, ordered by” → dropdown set to “relevance” (highlighted in red).
- Scrollable list of article snippets with:
  - Emoji icon indicating article’s tone (matches distribution bar).
  - Headline (hyperlinked).
  - Source name (e.g., Washington Post, Deutsche Welle, Modern Ghana, The Hindu, Herald-Whig).
  - Verified source indicator: green checkmark in box next to source name (for Washington Post, Deutsche Welle).

Sample results:
1. [Orange emoji] “In Germany, Merkel’s center-right party may be trying to form a government with the center-left. That could be a problem.” — Washington Post ✓
2. [Yellow emoji] “SPD votes to enter Grand Coalition talks with Angela Merkel” — Deutsche Welle ✓
3. [Yellow emoji] “Angela Merkel To Launch Coalition Talks Wednesday” — Modern Ghana
4. [Red emoji] “The country without a government” — The Hindu
5. [Green emoji] “The Latest: German Social Democrats back talks on government” — Herald-Whig

—

**Key Takeaways:**
- NewsTone is a sentiment-aware news aggregator that allows users to filter articles by emotional tone using emoji-coded categories.
- It supports verification filtering (“verified sources only”) and additional keyword/tagging for refinement.
- Results are ranked by relevance (default), but tone distribution is visually summarized for quick assessment.
- The tool appears tailored for political/news analysis, especially around German elections and coalition negotiations involving Angela Merkel.
- Sentiment distribution shows high neutrality and moderate negativity, with very low positivity — reflecting cautious or uncertain political discourse at the time of search.
- Verified sources are marked with a green check, suggesting credibility weighting in the system.

—

**Technical Relevance:**

## Applying Sentiment Analysis

We use the LSTM method to detect and classify sentiment analysis for each major named entity in each article as well as the main keywords associated with that article. We provide five classes of sentiment, from very negative to very positive. We display this information to the user as the sentiment of the article.

## EXPERIMENT DESIGN

Sentiment analysis is primarily associated with a named entity, so if multiple entities are described in the article text, each with a different sentiment, this can convolute the true sentiment around each entity if not properly handled. Also, the sentiment of the article is a relative concept - if all articles are negative about a named entity, even a slightly positive article can look very positive in comparison. Our research question is to evaluate if machine generated sentiment analysis is a strong predictor of article sentiment from a user's perspective. We accomplish this by evaluating feedback on the sentiment rating the users provide.

## Evaluating Sentiment

As with determining relevance in information retrieval, humans widely known to be better than machines at determining the correctness of article sentiment. We hired 293 crowdworkers from Amazon Mechanical Turk. These crowdworkers performed 600 separate tasks (HITs) to evaluate 1500 articles (approximately 0.35% of our collection) by searching on 150 named entities. Each article was evaluated by at least 3 different crowdworkers (crowdworkers could not evaluate an article more than once). The distribution of ratings made by crowdworkers is given in Figure 9. Most raters evaluated 5 articles and the mean number of articles rated was 15.

## Distribution of Number of Articles Rated, by Number of Raters

Figure 9: The number of articles rated (x-axis) by the number of raters evaluating that number of articles (y-axis).

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000009_e60d737ee579176a3b34c534630b13ad558f47aaf4ead36345d2818a21ec17c4.png)

[Figure Type]: Bar Chart

This is a vertical bar chart displaying the distribution of raters across different numbers of articles rated. The chart contains no explicit title or subtitle, but the axes are clearly labeled.

**Axis Labels and Units:**
- **X-axis (horizontal):** Labeled “NUMBER OF ARTICLES RATED”, with discrete integer categories ranging from 1 to 21+. Each bar corresponds to one category (e.g., 1, 2, 3, ..., 20, 21+).
- **Y-axis (vertical):** Labeled “NUMBER OF RATERS”, with numerical scale from 0 to 50 in increments of 5.

**Quantitative Trends and Extremes:**
- The highest number of raters (peak) occurs at “5” articles rated, with approximately 50 raters.
- The second-highest peak is at “6” articles rated, with approximately 48 raters.
- The third-highest is at “4” articles rated, with approximately 49 raters.
- A notable secondary peak occurs at “21+” articles rated, with approximately 36 raters — significantly higher than adjacent categories (19: ~8, 20: ~4).
- The lowest values occur at “20” articles rated (~4 raters) and “19” articles rated (~8 raters), indicating a local minimum before the final spike.
- From “1” to “3”, the number of raters fluctuates between ~38 and ~42.
- From “7” to “12”, there is a general downward trend from ~39 to ~24 raters.
- From “13” to “17”, values remain relatively low and stable, mostly between 18–21 raters.
- The “21+” category stands out as an outlier, suggesting a small group of highly active raters who evaluated many more articles than the median.

**Primary Quantitative Trends:**
- The distribution is multimodal, with three major peaks: at 4, 5, and 6 articles rated; and a distinct outlier at 21+.
- The majority of raters (over 10 categories) fall within the range of 1 to 12 articles rated, with most falling between 2 and 12.
- There is a long tail toward higher numbers of articles rated, culminating in the 21+ category, which may indicate a subset of power users or experts.
- No confidence intervals or error bars are shown; all values are point estimates based on bar heights.

**Key Takeaways:**
- Most raters evaluated between 4 and 6 articles, indicating a central tendency around moderate engagement.
- A small but significant group (≈36 raters) evaluated 21 or more articles, suggesting high engagement or specialization.
- The distribution is not unimodal or normal; it reflects heterogeneous user behavior with multiple modes and a heavy right tail.
- The chart provides insight into participation patterns without implying causality or temporal dynamics.

No speculation beyond visual data is included. All values are estimated from bar heights relative to the y-axis gridlines.

Figure 10: The interface used to evaluate the article's relevance and classification of the article's sentiment.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Harris2018_artifacts/image_000010_0f2c48dace29ab21378c1a1c6842b29d90dcee24580970e276ca593cb184fc69.png)

[Figure Type]: System Interface Screenshot with User Feedback Mechanism

This figure displays a screenshot of a web-based news aggregation or search interface, specifically from “NewsTone,” overlaid on a Deutsche Welle (DW) news article page. The primary purpose of the overlay is to collect user feedback on the relevance and tone of the displayed article relative to a prior search query.

**Interface Components:**

1. **Search Bar (Top Center):**
   - Contains the query: “Andrea Merkel +election”
   - Includes a magnifying glass icon (search trigger)
   - Adjacent button: “back to results” (with left-pointing arrow)
   - Rightmost button: “feedback” (with green smiley face icon), which triggers the feedback popup shown below.

2. **Feedback Popup (Overlay):**
   - Title: “This article is relevant to my search”
   - Dropdown selector: Set to “yes” (in red text), indicating current selection.
   - Instructional text: “Please click on the face to the right that best reflects the tone of this article”
   - Five emoji-style faces arranged horizontally:
     - Red frowning face (negative tone)
     - Yellow sad face (somewhat negative)
     - Yellow neutral face (neutral tone)
     - Green smiling face (positive tone)
     - Bright green very happy face (very positive tone)
   - This mechanism allows users to rate both relevance (via dropdown) and sentiment/tone (via emoji selection).

3. **Underlying Web Page (DW News Site):**
   - Header: DW logo (“DW Made for minds.”)
   - Navigation tabs: “TOP STORIES”, “MEDIA CENTER”, “TV”, “RADIO”, “LEARN GERMAN”
   - Secondary navigation: “GERMANY”, “WORLD”, “BUSINESS”, “SCIENCE”, “ENVIRONMENT”, “CULTURE”, “SPORTS”
   - Article headline: “Martin Schulz defends SPD ahead of coalition talks with CDU/CSU”
   - Subheading/summary: “The SPD leader has denied that his party has been ‘sulking’ since its historically bad election result. The SPD, CDU and CSU are to meet on Wednesday for preliminary talks over a renewal of their ‘grand coalition.’”
   - Metadata sidebar:
     - Date: 09.12.2017
     - Related Subjects: Angela Merkel, Sigmar Gabriel, Frank-Walter Steinmeier, Social Democratic Party (SPD), Christian Social Union (CSU), Martin Schulz, CDU, Christian Democratic Union
     - Keywords: SPD, CDU, CSU, CDU/CSU, Martin Schulz, Alexander Dobrindt, grand coalition, party convention

**Technical Relevance:**

This interface exemplifies a human-in-the-loop system for training or refining natural language processing (NLP) models — particularly those focused on sentiment analysis, topic relevance, or news classification. The dual-feedback mechanism (relevance + tone) enables multi-dimensional annotation of textual content, which can be used to:

- Train classifiers to distinguish between factual reporting and opinionated tone.
- Improve search result ranking by incorporating user-perceived relevance.
- Build datasets for cross-lingual or domain-specific sentiment modeling (e.g., German political discourse).

The use of emoji-based tone selection suggests an effort to simplify subjective judgment into discrete, quantifiable categories suitable for machine learning label generation.

**Key Takeaways:**

- The system integrates real-time user feedback directly into the browsing experience to annotate content dynamically.
- Feedback targets two distinct dimensions: relevance (binary/ordinal via dropdown) and tone (categorical via emoji).
- The underlying content is politically sensitive (German federal election aftermath, coalition negotiations), making it valuable for training models in high-stakes domains.
- The interface design prioritizes usability: minimal clicks, visual cues (emoji), and contextual placement (overlaying the article being evaluated).

No speculative elements are included; all descriptions are grounded strictly in visible UI elements and textual content within the image.

## Instructions to Users

Each user (crowdworker) is asked to determine if the article retrieved by their query is relevant to the search criteria. This is used to help refine the search criteria parameters provided in Indri. More importantly, the user is asked to evaluate the sentiment assigned to the article on a five-point scale (see Figure 10). Users were also asked to take a survey on usability of the interface and the perceived accuracy of the LSTM classified sentiment.

## Intra-Rater Reliability

To evaluate intra-rater reliability, we kept track of each crowdworker's ratings and the articles they rated without identifying them personally. When the articles were presented to the crowdworker to rate, they were not made aware of the overall rating previously made by our sentiment analysis model. We also kept track so that a single user could not evaluate any article more than once.

We understand that the raters' personal bias can influence their perspective on an article's sentiment. Although we did not attempt to recalibrate each crowdworker's ratings based on the pattern of their ratings, we did see if any crowdworker consistently selected the sentiment to be very positive or very negative, implying they were rushing through the task instead of evaluating each article thoroughly. Of the 600 tasks, only 3 tasks needed to be repeated due to this behavior.

## Fake News

We also wish to determine if outliers in sentiment on a named entity were good predictors of fake news. For example, if a large percentage of articles for an entity are slightly positive or very positive, those articles with sentiments rated very negative (particularly from unverified sources) are candidates to be fake news articles. To examine the details further, we look at the most negative quotations or facts provided in these articles using a separate process, and look at the overlap between these sources and other articles in our collection. We briefly report and analyze these findings.

## RESULTS AND ANALYSIS

Our primary research question was to examine how well the sentiment analysis provided by our LSTM model correlates with the sentiment rating made by users. Since each of the articles was evaluated at least 3 times, we took the average rating of the users (rounded to the nearest integer) to be the correct article sentiment.

We performed a Pearson correlation coefficient, r, on the 5 sentiment classes determined by our LSTM network with the 5 sentiment classes provided by the users. There was a positive correlation between the two variables [r = 0.823, n = 1500, p &lt; 0.001]. Therefore, based on the sample of 1500 news articles evaluated, we believe the sentiment analysis provided by the LSTM model is a reasonably good predictor of an article's sentiment. Table 1 shows the correlation between the two sets of ratings.

To evaluate fake news articles, we examine named entities where the sentiment is skewed heavily in one direction

(either very positive or very negative) and looked at those articles which were extreme outliers, or a difference in ratings of 3 or more on our 5-point scale. Of the 150 named entities examined in our study, we found 14 that had one or more articles meeting this condition. These 14 named entity searches yielded 29 articles, of which 28 were unverified news articles.

We ran a separate analysis of any quotations and facts raised in each of these 28 articles. We then tried to find these facts mentioned in the other articles. Of the 31 quotations in these articles about the named entity in question, we found 20 instances where the quotations did not exist in any other article in our collection and 11 instances where these quotations were mentioned, but convoluted in a way to contort its context. Of the 89 facts raised in these articles, 77 of these were not mentioned in any other article, and 12 that were mentioned but taken out of context with respect to the other articles in our collection. While we cannot confidently conclude that these articles represent fake news, we believe this approach can help identify articles that have a distinctly different sentiment from other articles and bring up quotations and facts not mentioned in other articles. We plan to explore this relationship in a future study.

Last, we asked the crowdworkers to provide optional feedback on the interface both in terms of usability and in terms of accuracy of sentiment classification on a five-point Likert scale. Of the 293 crowdworkers, we received feedback from 177 (60.4%). Survey takers scored the interface as 3.28 for usability (5 = best), with many providing comments that more work needs to be done to reduce its complexity. The survey takers scored the LSTM model's sentiment classification accuracy as 4.54, with many providing feedback indicating they concurred with the LSTM model's overall accuracy.

Table 1: Correlation of Ratings between the average supplied by the users and those obtained by sentiment analysis model.

| Correlation of Ratings between - Users and the LSTM Model   |   Correlation of Ratings between - Users and the LSTM Model |   Rating Obtained by the LSTM Sentiment Analysis Model - 1 |   Rating Obtained by the LSTM Sentiment Analysis Model - 2 |   Rating Obtained by the LSTM Sentiment Analysis Model - 3 |   Rating Obtained by the LSTM Sentiment Analysis Model - 4 |   Rating Obtained by the LSTM Sentiment Analysis Model - 5 |
|-------------------------------------------------------------|-------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------|
| Average of User Ratings (min of 3 Ratings per Article)      |                                                           1 |                                                        122 |                                                         70 |                                                          6 |                                                          3 |                                                          0 |
| Average of User Ratings (min of 3 Ratings per Article)      |                                                           2 |                                                         67 |                                                        242 |                                                         77 |                                                          5 |                                                          0 |
| Average of User Ratings (min of 3 Ratings per Article)      |                                                           3 |                                                          4 |                                                         84 |                                                        192 |                                                         79 |                                                          5 |
| Average of User Ratings (min of 3 Ratings per Article)      |                                                           4 |                                                          0 |                                                         10 |                                                         73 |                                                        250 |                                                         74 |
| Average of User Ratings (min of 3 Ratings per Article)      |                                                           5 |                                                          0 |                                                          2 |                                                         11 |                                                         45 |                                                         79 |

## CONCLUSION AND FUTURE WORK

In this paper, we describe an interactive query interface that makes use of sentiment analysis. This allows users performing a named entity search to receive information on the sentiment of the article and therefore find a wide diversity of opinions on a named entity search quickly and easily.

We describe the LSTM model we used, and how this can be used to classify sentiment of the news article text into five classes, ranging from very negative to very positive. The advantage of this model is that even when multiple entities are mentioned in an article it can match the sentiment for the named entity in question. We have shown that this technique can process news articles quickly, allowing emergent news to be covered quickly.

We conducted a user study with 293 unique participants to answer a research question. They were instructed to classify the sentiment of 1500 articles and indicate how this sentiment correlates with the sentiment obtained from our model. Each article was evaluated by at least 3 users. With a Pearson correlation coefficient, r=0.823, we found the classification of article sentiment and the classification from the LSTM sentiment analysis tool are strongly correlated.

Combining the sentiment classification techniques with some additional analysis allows us to identify potentially fake news articles. We identified news articles where the ratings were outliers from a majority of the other relevant articles using the same named entity search. We find that 28 of the 29 articles identified using this approach were suspicious news articles and would need further investigation. We leave this for a future study.

There are some limitations to our work. First, out study only looks at queries on named entities, which are easier to retrieve and analyze semantically than general concepts. Second, the study worked with a collection of 433,175 articles, with 84.1% of these being pulled from verified sources. With exposure to more unverified sources our correlation may be lower, which we leave for future work.

Another limitation has to do with the sentence complexity. Our model evaluated sentiment at the sentence level. We found proximity to the named entity played a role; if more than one named entity was mentioned in a sentence, such as "In the 1938 movie Carefree, Fred Astaire performed well but Ralph Bellamy was forgettable.", we would expect our model to provide a positive sentiment for Fred Astaire, a neutral sentiment for "Carefree" and a negative sentiment for "Ralph Bellamy"; instead it provided a positive sentiment for "Fred Astaire" and "Carefree" and a neutral sentiment for "Ralph Bellamy". Evaluating at the phrase level instead of the sentence level will improve the accuracy of our results.

In other future work, we plan to examine the role of images in articles and how this can be analyzed for sentiment as well. We also plan to examine the choice of photos used to represent named entities in news articles. We plan to examine searches that don't contain named entities and evaluate if our methods are as accurate as they are with named entities.

## REFERENCES

1. Allcott, H., &amp; Gentzkow, M. (2017). Social media and fake news in the 2016 election (No. w23089). National Bureau of Economic Research.
2. Bakshy, E., Messing, S., &amp; Adamic, L. A. (2015). Exposure to ideologically diverse news and opinion on Facebook. Science, 348(6239), 1130-1132.
3. Barthel, M., Michell, A, and Holcomb, J. (2016). Many Americans Believe Fake News Is Sowing Confusion. Pew Research Center. Available at: http://www.journalism.org/2016/12/15/manyamericans-believe-fake-news-is-sowing-confusion/
4. Gers, F. A., Schmidhuber, J., &amp; Cummins, F. (1999). Learning to forget: Continual prediction with LSTM. Neural Computation, vol. 12, 2451-2471
5. Gottfried, J, and Shearer, E. (2017) Americans' online news use is closing in on TV news use. 2017. Pew Research Center. Available at: http://www.pewresearch.org/fact-tank/2017/09/07/ americans-online-news-use-vs-tv-news-use/
6. Graves, A. (2012). Supervised sequence labelling with recurrent neural networks (Vol. 385). Heidelberg: Springer. Chicago
7. Hasell, A., &amp; Weeks, B. E. (2016). Partisan provocation: The role of partisan news use and emotional responses in political information sharing in social media. Human Communication Research, 42(4), 641-661.
8. Hochreiter, S., &amp; Schmidhuber, J. (1997). Long shortterm memory. Neural computation, 9(8), 1735-1780.
9. Kwak, H., Lee, C., Park, H., &amp; Moon, S. (2010). What is Twitter, a social network or a news media? In Proceedings of the 19th international conference on World wide web (pp. 591-600). ACM.
10. Purcell, K., Brenner, J., &amp; Rainie, L. (2012). Search engine use. 2012. Pew Research Center. Available at: http://www.pewinternet.org/files/oldmedia/Files/Reports/2012/PIP\_Search\_Engine\_Use\_20 12.pdf
11. Socher, R., Perelygin, A., Wu, J., Chuang, J., Manning, C. D., Ng, A., &amp; Potts, C. (2013). Recursive deep models for semantic compositionality over a sentiment treebank. In Proceedings of the 2013 conference on empirical methods in natural language processing (pp. 1631-1642).
12. Strohman, T., Metzler, D., Turtle, H., &amp; Croft, W. B. (2005, May). Indri: A language model-based search engine for complex queries. In Proceedings of the International Conference on Intelligent Analysis (Vol. 2, No. 6, pp. 2-6).
13. Yin, X., &amp; Shah, S. (2010). Building taxonomy of web search intents for name entity queries. In Proceedings of the 19th international conference on World wide web (pp. 1001-1010). ACM.