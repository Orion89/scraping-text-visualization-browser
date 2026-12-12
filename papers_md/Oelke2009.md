## Visual Opinion Analysis of Customer Feedback Data

Daniela Oelke², Ming Hao 1 , Christian Rohrdantz², Daniel A. Keim², Umeshwar Dayal 1 , Lars-Erik Haug 1 , Halldór Janetzko² 1 Hewlett Packard Laboratories, Palo Alto, CA ²University of Konstanz, Germany

## ABSTRACT

Today, online stores collect a lot of customer feedback in the form of surveys, reviews, and comments. This feedback is categorized and in some cases responded to, but in general it is underutilized - even though customer satisfaction is essential to the success of their business. In this paper, we introduce several new techniques to interactively analyze customer comments and ratings to determine the positive and negative opinions expressed by the customers. First, we introduce a new discrimination-based technique to automatically extract the terms that are the subject of the positive or negative opinion (such as price or customer service) and that are frequently commented on. Second, we derive a Reverse-Distance-Weighting method to map the attributes to the related positive and negative opinions in the text. Third, the resulting high-dimensional feature vectors are visualized in a new summary representation that provides a quick overview. We also cluster the reviews according to the similarity of the comments. Special thumbnails are used to provide insight into the composition of the clusters and their relationship. In addition, an interactive circular correlation map is provided to allow analysts to detect the relationships of the comments to other important attributes and the scores. We have applied these techniques to customer comments from real-world online stores and product reviews from web sites to identify the strength and problems of different products and services, and show the potential of our technique.

KEYWORDS: Visual Opinion Analysis, Visual Sentiment Analysis, Visual Document Analysis, Attribute Extraction

INDEX TERMS: I.7.5 [Document and Text Processing]: Document Capture - Document Analysis; I.5.2 [Pattern Recognition]: Design Methodology - Feature evaluation and selection

## 1 INTRODUCTION

## 1.1 Motivation

With the rapid growth of Internet technologies, there are large numbers of customer reviews on the websites. [9] reports that "81% of Internet users (or 60% of Americans) have done online research on a product at least once". Furthermore, they state that customers are willing to invest significantly more for a 5-starrated product than a 4-star-rated product. Therefore, reviews can have a large impact on the profit margin that a company is able to realize with a specific product. While the internet users were generally satisfied with their online product research, "at the same time, 58% also report that online information was missing, impossible to find, confusing, and/or overwhelming". [9]

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

e-mail: {oelke, rohrdant, keim, janetzko}@inf.uni-konstanz.de e-mail: {lars-erik.haug, umeshwar.dayal, ming.hao}@hp.com Over the years, manufacturers and retailers alike have collected vast amounts of reviews from their customers. This feedback is a valuable source of information for a company to improve the quality of the products, correct service failures, and guide their customers. On the other hand, as the above cited surveys show, the customers themselves are also interested in this source of information to find the product that fits best to their needs. However, the feedback is unstructured by nature; there are too many customer comments to read them all sequentially. It is timeconsuming to uncover the "golden nuggets". As a result, actionable insight is not readily available and much of the feedback is ignored.

Often customers are asked to give a total score (see e.g. the webpage of amazon.com). Yet, this score does not necessarily reveal the product's true quality and may provide misleading recommendations. An attribute of a product that was important for customer A and thus had an important impact on the total score that this customer gave might be irrelevant for customer B. Thus, the latter does not mind if this feature is not available in the product or is deficient. Similarly, it is not enough for a company to know which of their products customers liked best or least. In order to learn from the feedback and be able to improve the products they need to know which attributes of the product their customers liked and disliked. Also, for marketing purposes it is interesting to see which subgroups of customers with similar opinions exist.

## 1.2 Our goals and Contributions

In this paper we present an approach to automatically analyze large volumes of customer reviews with respect to what was commented on positively or negatively. To achieve our goal, we developed a novel discrimination-based technique that detects automatically which product attributes were frequently commented on. We then analyze for each attribute if it was mentioned positively or negatively. In contrast to other approaches, we determine an overall score for each attribute and each review since we are not only interested in a list of sentences that comment on a specific attribute positively or negatively but want to know the specific opinion of the customer.

Furthermore, we present several novel visualization techniques that help the analyst to make use of the resulting structured but still large amount of data. Our summary report visualization provides a quick overview. In contrast to other visual summarization techniques it is scalable both with respect to the number of attributes and the number of products that are compared. In addition, we also developed a technique to analyze clusters of similar opinions in the data set. Key to the detection of meaningful clusters is our distance function that is able to group reviews with similar patterns together. The clusters themselves are visualized with special thumbnails that show what the reviews in the particular cluster have in common. Finally, our interactive circular correlation map allows analysts to detect relationships between the attributes and the user given scores.

The paper is structured as follows: In section 2 we give an overview of the whole visual analytics process. Section 3 introduces the automatic techniques that are necessary to extract

the opinions from reviews. In section 4, we present our three visualization techniques. This section also includes an application part in which real-world data is used to demonstrate the effectiveness of our technique. An evaluation of the attribute extraction step and an analysis of the strengths and weaknesses of our approach are then presented in section 5. We end with a review of related work in section 6 and the conclusions.

## 2 OVERVIEW OF THE PROCESS

A schematic overview of our approach is given in Figure 1. The illustrated process can be subdivided into two main tasks: (a) The fully automatic analysis of the opinions mentioned in the reviews and (b) the visual analysis of the feature vectors that were generated based on these automatically extracted opinions.

The process is designed as a pipeline. This allows us to easily exchange single steps of the complex process. Task (a) is done in three steps: the extraction of the attributes that have been frequently commented on, the detection of opinion signal words, and finally the mapping of the attributes and opinions to find out which opinion words refer to a specific attribute. Note that with "attributes" in this case we refer to the components or aspects of a specific product or type of product that are crucial when customers judge it. At the end of task (a) a feature vector is generated for each review which has one entry per attribute that can either be larger than 0 (if the attribute has been positively commented on), smaller than 0 (if it was negatively mentioned) or 0 (if no opinion was expressed on the attribute in this review). Task (b) deals with the analysis of the extracted feature vectors. As we will show, a combination of visual and automatic techniques is key to finding trends and patterns in the data.

## 3 AUTOMATIC EXTRACTION OF ATTRIBUTES AND OPINIONS

Given a collection of reviews our technique allows to automatically create one feature vector per review that reflects the opinion given in the review in a detailed, differentiated and comparable way. The opinion of any significant product attribute is represented by one feature dimension.

The approach includes some data preprocessing steps outlined in section 3.1 and a novel technique for attribute extraction described in section 3.2. Then, section 3.3 deals with the detection of opinion signal word and section 3.4 describes the mapping between attributes and opinion signal words.

## 3.1 Data Preprocessing

The attributes have to be extracted from plain text natural language reviews. As a preprocessing step we apply a base form reduction algorithm to all words in order to get e.g. singular forms for nouns and infinitive forms for verbs. In addition we use a sentence splitter and POS-tagger ([13]) as well as a NP-chunker Figure 2. 40 most frequent terms (top) compared to the Top-40 discriminating terms. It can easily be seen that the list of discriminating terms contains more terms which are relevant with respect to the question what the customers frequently comment on whereas the list of the most frequent terms also contains many terms that are typically used in reviews but do not convey the desired information (e.g. need, like, good, etc).

Figure 1. The consecutive steps of our visual opinion analysis process.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2009_artifacts/image_000000_baebed29edb50d54f3ca0565aad2304a29f956c54e3a9f82f8b4cb6dd1d3083c.png)

[Figure Type]: System Architecture / Flowchart

This figure illustrates a structured pipeline for opinion mining or sentiment analysis, organized into sequential and parallel processing stages with clear directional data flows. The architecture is color-coded to denote functional groupings:

- **Input Layer (Green)**: A stack of documents (represented by paper icons) serves as the raw input data source.
- **Preprocessing Stage (Light Blue)**: “Data Preprocessing” receives input from the document stack and outputs to the next stage.
- **Attribute Extraction Stage (Medium Blue)**: Receives preprocessed data and performs attribute extraction; its output feeds into both “Feature Extraction” and “Detection of opinion words”.
- **Opinion Word Detection Stage (Medium Blue)**: Operates in parallel with Attribute Extraction, receiving input from Data Preprocessing and feeding its output into Feature Extraction.
- **Feature Extraction Stage (Red)**: Aggregates outputs from both Attribute Extraction and Detection of opinion words, serving as a convergence point before visualization.
- **Visual Analysis Layer (Dark Green)**: Contains three sub-modules that receive input from Feature Extraction:
  - “Summary Representation”
  - “Visual Cluster Analysis”
  - “Visual Correlation Analysis”

Directional arrows indicate unidirectional data flow:
- From Input → Data Preprocessing → Attribute Extraction → Feature Extraction → Visual Analysis
- From Input → Data Preprocessing → Detection of opinion words → Feature Extraction → Visual Analysis
- From Attribute Extraction → Feature Extraction (direct feed)
- From Detection of opinion words → Feature Extraction (direct feed)

No mathematical operations, numerical values, confidence intervals, or quantitative trends are depicted. The diagram is purely structural and procedural, outlining the logical sequence and dependencies among components in an opinion mining system designed to culminate in visual analytical outputs.

Key takeaways:
- The system integrates multiple NLP tasks (preprocessing, attribute extraction, opinion word detection) before feature synthesis.
- Feature Extraction acts as a central hub combining outputs from two upstream branches.
- Final outputs are exclusively visual analyses, suggesting the system’s purpose is interpretive and exploratory rather than predictive or classification-based.
- No feedback loops or iterative refinement steps are shown — the architecture is linear and feedforward.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2009_artifacts/image_000001_9b33cc34f3e7092fd1b180b2b9ded559127c694eb33d60933ba23e2fbee23b1b.png)

[Figure Type]: Textual Data List with Two Categorized Term Sets

This figure presents two distinct lists of English terms, each labeled with a specific analytical purpose. The content is structured as plain text within a light blue rectangular background, with bold headings for each category. Stopwords (common words like "the", "and", etc.) have been explicitly removed from the first list, as noted in parentheses under its heading.

**First Category: “40 terms with highest frequencies”**
- This list contains 40 terms that appear most frequently in the source corpus after removing stopwords.
- Terms include: printer, print, use, good, work, scan, buy, problem, install, software, great, time, easy, like, need, try, machine, ink cartridge, fax, ink, set, purchase, make, hp printer, copy, paper, run, product, come, price, look, say, want, photo, new, quality, real, page, wireless, think.
- Notable observations:
  - “hp printer” appears as a compound term, indicating brand-specific usage.
  - “ink cartridge” also appears as a compound term.
  - Several terms relate to functionality (print, scan, copy, fax), user experience (good, great, easy, like), and product attributes (quality, new, real).
  - Verbs such as “use”, “work”, “buy”, “install”, “make”, “run”, “come”, “look”, “say”, “want”, “think” suggest action-oriented or evaluative language.
  - Nouns include hardware components (printer, machine, scanner implied via “scan”), consumables (ink, paper, photo), and abstract concepts (problem, time, quality).

**Second Category: “40 discriminating terms”**
- This list contains 40 terms that are statistically discriminative — likely meaning they differentiate between categories, contexts, or user segments in the source data.
- Terms include: network, product, ink cartridge, fax, jam, paper, scan, print quality, print, download, printer, cartridge, software, mac, unit, function, month, all-in-one, installation, machine, scanner, install, box, model, use, hp, feature, replace, easy, black, document, fix, support, driver, ink, color, wireless, photo, expensive, hp printer.
- Notable observations:
  - Technical specifications and features dominate: “network”, “download”, “mac”, “all-in-one”, “installation”, “driver”, “color”, “wireless”, “black”, “document”.
  - Brand references: “hp”, “hp printer”, “mac”.
  - Problem-related terms: “jam”, “fix”, “support”, “replace”, “expensive”.
  - Product variants: “model”, “unit”, “box”, “function”.
  - Compound terms again: “ink cartridge”, “print quality”, “all-in-one”, “hp printer”.
  - Some overlap with the first list (e.g., “printer”, “scan”, “print”, “ink”, “wireless”, “photo”, “hp printer”), but with different contextual emphasis — here more technical or diagnostic.

**Key Takeaways:**
- The figure serves as a lexical analysis output, likely from a topic modeling, keyword extraction, or sentiment analysis pipeline applied to technical documentation or user reviews about printers.
- The “highest frequency” list reflects general vocabulary usage, while the “discriminating” list highlights terms that carry higher informational value or distinguish subtopics (e.g., troubleshooting vs. general use).
- Both lists contain 40 terms each, suggesting a fixed-size output for comparison or downstream processing.
- The presence of brand names (“hp”, “mac”) and specific features (“all-in-one”, “wireless”, “color”) indicates the domain is consumer electronics, specifically multifunction printers.
- The removal of stopwords in the first list implies preprocessing for meaningful term ranking, while the second list may be derived using statistical measures like chi-square, mutual information, or TF-IDF weighting to identify discriminative power.

No charts, plots, diagrams, or visualizations are present — only structured textual data with categorical labels.

([11]) in order to identify noun phrases. This allows us to consider noun phrases that consist of several consecutive words (tokens). Numbers and short strings with less than 3 characters are deleted in the preprocessing step since they often correspond to punctuation marks or special characters that do not need to be considered.

## 3.2 Attribute Extraction

The first step of our opinion analysis method is the extraction of attributes. With attributes we refer to certain characteristics of the entity of interest which are frequently mentioned when this entity is evaluated. For a product those attributes may be components, properties or parameters that are important for customers when evaluating it. In our scenario, it is important to automatically detect a list of all relevant product attributes, since it allows us to analyze customer reviews not only with respect to their general evaluation, but look in detail at the particular attributes that customers were satisfied with or complained about.

A straightforward way to automatically extract these attributes out of textual data sources (such as reviews) would be to take the most frequent words and filter out stop words according to a given stop word list. For our printer reviews from amazon.com this results in the list of the 40 most frequent terms that is shown in the upper part of Figure 2. The problem that comes along with this approach is that not only words describing product attributes like "print" or "software" are frequent but also typical review terms like "great", "like" or "need".

Widely used stop word lists contain only very general terms like conjunctions, determiners, pronouns etc. and thus are not suitable to separate the printer terms from the rest. We have to apply a special term filtering that extracts the printer terms while it does not consider the review terms.

For this purpose, we developed a novel discrimination-based term extraction method: We consider the set of printer reviews to be a special class of text documents ("printer review class") and compare it to a set of reviews from amazon.com (e.g. book reviews) which we consider to be the counter-balance class ("book review class"). Now, the aim is to find the terms that are much more important within the class of printer reviews than within the class of book reviews. We make use of the fact that both classes share the review-related vocabulary and extract the terms that discriminate the printer review class against the counter-balance class of book reviews. By our definition a term discriminates one class from another if it is much more important within this class than within the other one. In order to measure the importance of terms for a class, we weight terms according to a novel extension of the TFIDF-measure, our "Term Frequency Inverse Class Frequency" (TFICF). We determine then the set of terms that discriminate the printer review class against the counter-balance class considering the TFICF term scores.

## TFICF - Our Importance Measure

The most popular approach for term scoring, TFIDF [12], is not suitable in this case. This is due to the fact that the TFIDF value determines an importance value for a certain term with respect to a document within a document collection. What we need is an importance value for a certain term with respect to a document class. Therefore, we introduce the TFICF, which is an extension of the classic TFIDF measure. The formula for TFICF is composed of two factors: a term frequency value (tf) and an inverse class frequency value (icf).

The tf value reflects the relative frequency of a term within a class as in the TFIDF measure. The icf value takes into account in how many classes the term is present. In contrast to the standard idf formula our icf formula has to operate on multiple classes of documents instead of a single class. A straightforward application of the icf formula would be to say that a term t is an element of a class c, if it occurs in at least one of the corresponding documents. However, that means that outlier documents get a high influence on the result. Therefore, we propose to define that term t is only considered element of a class c if at least X percent of the documents D (where X is a user-defined parameter) contain the term (see equation 1).

$$\i c f ( t ) = & \log ( \frac { | C | } { | \{ c \in C \colon \frac { | \{ d \in c \colon t \in C \} | } { | \{ d \in c \} | } > X \} | } ) \\$$

## Extracting Discriminating Terms

The TFICF measure provides a term weight that is comparable among several classes. For each term we get one value per class that allows us to compare the importance of the term in the two classes. We now define that a term is discriminating for one of these classes if its score is significantly higher for this class than its scores for the other classes. To determine the discriminating terms for a class, we use a threshold called discrimination factor by which a score for one class must outnumber the scores of all other classes (see definition 1).

## Definition 1: Discriminating terms

A term t is discriminating for a single class Ck if:

∀i ∈ {1...n}\k: tficf(t, Ck) &gt; discrimination-factor · tficf (t, Ci).

## Extracting printer attributes

As mentioned before, for our scenario we used a counterbalance class containing book reviews and discriminated the printer review class against it. As both classes shared the review specific terms, only printer related terms were discriminating the printer class and hence got extracted. Figure 2 compares the approach that just extracts the 40 most frequent terms after filtering stop words (top) with the result of our technique using the book reviews as a counter-balance class (bottom). It is easy to see that the quality of the second list is much higher since more product-related attributes are present. Thus, our approach allows us to do domain-specific term filtering without the usage of an ontology or a specialized knowledge base, just by providing a set of documents as counter-balance class.

## 3.3 Detection of opinion signal words

Once the attributes that were commented on have been identified, the aim is to find out what opinions were expressed on these attributes, respectively if the attribute was mentioned negatively or positively. To this end it is crucial to determine so called opinion signal words connoted with an attribute. These opinion signal words can have a positive polarity, e.g. "wonderful" or "to like", or they can express a negative connotation as for example "bad" or "problem". In order to find opinion signal words we used a freely available dictionary [1] listing words that evoke positive or negative associations. All other words that were not contained in the word list were considered as neutral words. In addition, it is important to deal with the occurrence of negations. While the term "good" for instance is clearly positive, the expression "not good" is negative although it contains a positive opinion signal word. For the purpose of avoiding such misinterpretations a simple heuristic was introduced that inverts the polarity of an opinion signal word if a negation word is preceding within a short range of tokens.

## 3.4 Mapping of attributes and opinion signal words

Given the attribute terms and the opinion words next we determine for each attribute in a sentence which opinion word(s) refer to it. We developed a novel statistical method that detects the opinion that has been expressed on an attribute by taking the polarity of the opinion signal words (os-words) around it into account. We call our method Reverse-Distance-Weighting (RDW). The basic assumption of RDW is that the closer an osword is to an attribute the higher is the probability that it refers to that attribute. Please note that we constrain the search for oswords to the same sentence that the attribute is in.

Within a sentence a higher influence is given to closer os-words according to the reverse-distance weight (see equation 2).

$$r d \text {weight} ( A , o ) = \begin{cases} 1 & \text {if} \, d i s t ( A , o ) \leq c u t o f f / 2 , \\ 0 . 5 & \text {if} \, c u t o f f / 2 < d i s t ( A , o ) \leq c u t o f f , \ ( 2 ) \\ 0 & \text {else} . \end{cases}$$

A cutoff value is used to define how many words before and after the attribute are taken into account. In our application the cutoff threshold was set to 4. Experiments showed that this cutoff value is especially important in long sentences, because it prevents errors that are caused by very distant os-words that are incorrectly mapped to the attribute.

In order to get an opinion value for an attribute A and a sentence S equation 3 is applied. The weighted polarity values for each osword o within S are summed up. The polarity value of an os-word is either +1 or -1 depending on whether it is contained in the positive or negative word list.

$$\sigma _ { \sigma } = \sum _ { o \in S } r d { - w } { i e g h t ( A , o ) } \cdot p o l a r i t y ( o ) \quad ( 3 )$$

If an attribute A gets a positive opinion score, the sentence is interpreted as talking positively about the attribute. Likewise, if this sum is negative, the sentence is supposed to talk in a negative manner about the attribute. If the sum is equal to 0, the polarity of the closest os-word is decisive.

Our application is special in the sense that we do not only want to know whether an attribute was mentioned positively or negatively in a specific sentence. Instead we are interested in the overall opinion that was expressed about the attribute in the review. To get the opinion value for an attribute on the reviewlevel the majority vote of the sentence polarities for this attribute is determined.

As a result for every review we get a feature vector that summarizes the expressed opinions on the individual attributes. For each attribute there is one feature dimension in the vector. The corresponding value of the vector for a particular attribute's dimension indicates whether the attribute was mentioned positively (+1), negatively (-1) or neutrally / not at all (0).

Figure 3. Summary Report of printers: Each row shows the attribute performances of a specific printer. Blue color represents comparatively positive user opinions and red color comparatively negative ones (see color scale). The size of an inner rectangle indicates the amount of customers that commented on an attribute. The larger the rectangle the more comments have been provided by the customers.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2009_artifacts/image_000002_9142a4df556090e8a3e8898feb1a716a12d7ced45a47e83902cb44046e087b60.png)

[Figure Type]: Heatmap (Data Visualization)

This figure is a heatmap visualizing the relative importance or correlation of various printer-related terms across five different printer models (Printer 1, Printer 1 Type 1, Printer 1 Type 2, Printer 2, and Printer 3). The heatmap uses a color scale to represent quantiles of values, ranging from negative (light pink) to positive (dark blue), with specific quantile ranges provided in the legend.

### Title and Legend:
- **Title**: "Color Scale"
- **Legend Categories**:
  - **Negative**: Light pink shades representing lower quantiles (0.0 - 0.25, 0.25 - 0.5).
  - **Quantile**: Intermediate shades representing mid-range quantiles (0.5 - 0.75).
  - **Positive**: Dark blue shades representing higher quantiles (0.75 - 1.0).

### Axis Labels:
- **Rows**: Printer models (Printer 1, Printer 1 Type 1, Printer 1 Type 2, Printer 2, Printer 3).
- **Columns**: Various printer-related terms (all-in-one, cartridge, color, copy, document, fax, feature, ink, machine, month, paper, photo, price, print, printer, product, quality, scanner, software, unit).

### Detailed Explanation:
The heatmap displays the distribution of term importance or correlation across different printer models. Each cell in the heatmap represents the quantile value for a specific term within a specific printer model. The color intensity and shade indicate the quantile range, with darker blue indicating higher quantiles (more positive) and lighter pink indicating lower quantiles (more negative).

### Key Takeaways:
1. **Printer 1**:
   - High importance (dark blue) for terms like "copy," "document," "fax," "print," and "printer."
   - Moderate importance (light blue) for terms like "color," "photo," "quality," and "scanner."
   - Low importance (light pink) for terms like "all-in-one," "cartridge," "ink," "machine," "month," "paper," "price," "product," "software," and "unit."

2. **Printer 1 Type 1**:
   - Similar to Printer 1 but with slightly different intensities.
   - High importance for "copy," "document," "fax," "print," and "printer."
   - Moderate importance for "color," "photo," "quality," and "scanner."
   - Low importance for "all-in-one," "cartridge," "ink," "machine," "month," "paper," "price," "product," "software," and "unit."

3. **Printer 1 Type 2**:
   - High importance for "print" and "printer."
   - Moderate importance for "photo," "quality," and "scanner."
   - Low importance for "all-in-one," "cartridge," "color," "copy," "document," "fax," "feature," "ink," "machine," "month," "paper," "price," "product," "software," and "unit."

4. **Printer 2**:
   - High importance for "all-in-one," "copy," "document," "feature," "print," and "printer."
   - Moderate importance for "photo," "quality," and "scanner."
   - Low importance for "cartridge," "color," "fax," "ink," "machine," "month," "paper," "price," "product," "software," and "unit."

5. **Printer 3**:
   - High importance for "copy," "document," "fax," "feature," "ink," "machine," "month," "paper," "print," and "printer."
   - Moderate importance for "photo," "quality," and "scanner."
   - Low importance for "all-in-one," "cartridge," "color," "price," "product," "software," and "unit."

### Summary:
The heatmap provides a clear visual representation of the relative importance or correlation of various printer-related terms across different printer models. The color scale effectively highlights the differences in term importance, with darker blue indicating higher importance and lighter pink indicating lower importance. This visualization can be useful for understanding the specific features and functionalities emphasized by each printer model.

## 4 APPLICATIONS AND VISUAL ANALYTICS METHODS

The resulting multi-dimensional feature vectors are applied to real-world customer comments from an online store and product reviews from amazon.com to identify the strength and problems of different products and services. We have introduced three new visual analytics techniques: (1) summary reports that provide a quick overview of the customer reviews without the need to read them, (2) a visualization of the clusters of reviews in which similar opinions are expressed and finally (3) circular correlation maps to uncover correlations between the user-given score and different attributes.

## 4.1 Visual Summary Reports

Visual summary reports provide a quick overview of the customer feedback data set. They show for each attribute extracted by our automatic algorithm whether it belongs to the category of attributes with a positive tendency (blue) or the category with a negative tendency (red). The size of the inner rectangles is determined by the percentage of reviews that commented on the attribute signaling the importance that the analyst should give to this attribute in his or her evaluation. Color is mapped to the percentage of positive or negative opinions, respectively. Using our automatic analysis method, we calculate the average percentage of positive comments per attribute and use this as a threshold. Attributes whose percentage of positive comments is above that threshold exhibit a positive tendency compared to the other attributes (color = blue), the ones that are below the threshold show a negative tendency (color = red). The stronger the positive or negative tendency is the darker the color value becomes. The intervals for the four shades of blue / red tones are determined by the quantiles of the set of positive or negative attributes.

By recalculating the threshold value for each data set instead of using a fixed one we compensate for the shift that is caused by the fact that some products are generally commented on more positively than others. Please note that the basis for the calculation of the threshold and the quantiles is always the whole set of product reviews that are displayed to ensure comparability across the different lines.

Figure 3 shows a visual summary report of reviews from amazon.com on three different printers (in total 1876 reviews were analyzed). For printer 1 we additionally show the result for two different printer types separately. This allows a detailed analysis of strength and weaknesses of specific printer families. It can be seen that there are some attributes that the customers are generally satisfied with. This is true for the general attribute

Figure 4. Scatterplot of customer reviews on printers: Seven main opinion clusters have been identified and mapped in a 2D space, each represented by one thumbnail. The more reviews a cluster contains, the larger its thumbnail is displayed. Positive opinions are highlighted in shades blue, the negative ones accordingly in red. The color brightness is mapped to the percentage of reviews within a cluster that share a certain opinion.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2009_artifacts/image_000003_72f46ff7612d24a37a04361c3552a5ab4a39e850020c702e7da333916797c99d.png)

[Figure Type]: Data Visualization (Voronoi Partitioning with Attribute Classification Tables)

This figure presents a spatial partitioning of a feature space using a Voronoi diagram, where each region (labeled 1 through 7) corresponds to a cluster or prototype. Within each region, a small embedded table displays the classification performance — specifically, the percentage of samples labeled as “POSITIVE” or “NEGATIVE” for six attributes: document, fax, ink cartridge, machine, photo, and scanner. The background shading in each cell of the tables reflects the magnitude of the percentage (darker shades indicate higher values), and the regions are separated by straight-line boundaries typical of Voronoi tessellation.

Key observations:

- Region 1 (top right) shows high positive rates for “fax” (32.3%), “ink cartridge” (27.52%), “machine” (25.84%), “photo” (24.15%), and “scanner” (20.22%), while “document” is at 16.01%. All negative values are 0.0%, indicating this region is strongly associated with positive classifications across all attributes.

- Region 2 (bottom left) has 0.0% positive for all attributes but high negative values: “ink cartridge” (33.87%), “machine” (32.25%), “fax” (17.74%), “photo” (11.29%), “scanner” (9.67%), and “document” (8.06%). This suggests it represents a cluster where all attributes are predominantly misclassified as negative.

- Region 3 (middle right) shows mixed results: “fax” (60.0% positive), “ink cartridge” (50.0% positive), “machine” (30.0% positive), “photo” (30.0% positive), “document” (10.0% positive/negative), and “scanner” (80.0% negative). This indicates a transitional or ambiguous region.

- Region 4 (top center) has “ink cartridge” (54.54% positive), “machine” (36.36% positive), “scanner” (9.09% positive), and “document” (45.45% negative), “photo” (36.36% negative). It appears to be a moderate-positive region for hardware-related attributes.

- Region 5 (center) shows “fax” (40.0% positive), “ink cartridge” (50.0% negative), “machine” (40.0% negative), “scanner” (40.0% positive), “document” (10.0% negative), “photo” (20.0% positive). Mixed signals suggest intermediate behavior.

- Region 6 (left center) has “machine” (100.0% positive), “document” (33.33% negative), “fax” (16.66% negative), “ink cartridge” (66.66% negative), “photo” (16.66% negative), “scanner” (16.66% negative). Strongly dominated by “machine” as positive, others as negative.

- Region 7 (bottom center) shows “document” (71.42% positive), “scanner” (42.85% positive), “fax” (14.28% positive), “ink cartridge” (14.28% negative), “machine” (71.42% negative), “photo” (14.28% positive/negative). Dominated by “document” and “machine” as opposites.

Quantitative extremes:
- Highest positive: “machine” in Region 6 (100.0%)
- Highest negative: “scanner” in Region 3 (80.0%) and “machine” in Region 7 (71.42%)
- Zero-positive regions: Region 2 (all attributes 0.0% positive)
- Zero-negative regions: Region 1 (all attributes 0.0% negative)

Primary trends:
- Regions 1, 4, 5, 7 show varying degrees of positive association with hardware attributes (fax, ink cartridge, machine, photo, scanner).
- Region 2 is uniquely characterized by universal negative classification.
- Region 6 is an outlier with perfect positive classification for “machine”.
- Region 3 and 5 exhibit balanced or conflicting signals, possibly representing boundary cases or noise.

The visualization likely serves to illustrate how different clusters (regions) behave under a binary classification task for office equipment attributes, potentially for model interpretability, error analysis, or feature space exploration. The use

"printer" but also for other attributes such as "copy, photo, print or quality". The latter ones suggest the assumption that the quality of the prints is not that much of a distinguishing factor between the different brands. On the other hand we found that there is a lot of negative feedback for the attributes "cartridge", "ink", "month", "software" and "unit".

Of course, such attribute terms can only be considered as hints that point at certain problems that the analyst should have a closer look at. This is especially true for terms such as "month" or "unit" which are not self-explanatory. In analyzing the data set, the size of the inner rectangle in combination with the color gives an idea to the analyst of how severe the problem might be. For example, in Figure 3 the "software" column sticks out because of the large size of the inner rectangles (signaling that many customers commented on it) in combination with the dark red colors (which means that a relatively large number of customers was dissatisfied with this aspect). For a customer it will be of special interest to observe the differences in the evaluation of the three printers. Strength and weaknesses of the specific printers as seen by other customers become easily visible in the summary report visualization.

## 4.2 Cluster Analysis

Our second visualization shows groups of customers with a similar opinion. Thus, this kind of visualization is important for companies that would like to learn about different groups of customers.

To find the different groups of customer opinions we apply a hierarchical clustering algorithm (Complete Linkage) and then project each cluster representative (on a user-selected hierarchy level) in 2D space using multi-dimensional scaling as a dimensionality reduction method. Each cluster is then visualized using a thumbnail image that depicts for each attribute the percentage of reviews in the cluster that commented on it, split up into negative and positive comments. The number of reviews that the cluster contains is mapped (non-linear) to the size of the thumbnails and to the grey tone of the corresponding voronoi cell.

Figure 4 shows an example in which clusters of customers of printer 1 are shown. The largest cluster is the one that summarizes all the reviews that did not criticize any attribute but were satisfied with the printer. On the other hand there is also a group of customers that disliked most attributes (cluster 2). More interesting however are the clusters that summarize the reviews with a rather differentiated opinion. For example cluster 3 aggregates the reviews that had an overall positive tone but in which also some critical aspects (mostly because of the scanner) are mentioned. Finally, clusters 4-6 show user groups with a clearly differentiated opinion about the product.

Key for the detection of expressive clusters is the use of a meaningful distance function that is able to measure the similarity of reviews. In the following we derive a special distance function that satisfies our needs.

Given a feature vector r = (i1, i2, …, in) for each review as described in section 3 we need a distance function that is able to discern the similarity of two reviews with respect to the opinion that is expressed in them. The similarity between two reviews is increased if they both comment on an attribute and both agree in their opinion about this attribute. Likewise, if an opposite opinion is expressed about an attribute in two reviews, the similarity value between those two reviews has to decrease. This leads us to the first part of our distance function that counts how often the two reviews state opposing opinions on an attribute (see equation 4):

$$f ( r _ { 1 } , r _ { 2 } ) = \sum _ { k \in K } g ( i _ { k } ^ { ( r _ { 1 } ) } , i _ { k } ^ { ( r _ { 2 } ) } ) ,$$

$$w h e r e \, K & = \{ i \colon i ^ { ( r _ { 1 } ) } \neq 0 \ \wedge \ i ^ { ( r _ { 2 } ) } \neq 0 \} , \\ \text {and } g ( i _ { k } ^ { ( r _ { 1 } ) } , i _ { k } ^ { ( r _ { 2 } ) } ) ) = \begin{cases} 1 & \text {if } s i g n ( i _ { k } ^ { ( r _ { 1 } ) } ) \neq s i g n ( i _ { k } ^ { ( r _ { 2 } ) } ) , \\ 0 & \text {else.} \end{cases}$$

$$f ( r _ { 1 } , r _ { 2 } ) = & \sum _ { k \in K } g ( i _ { k } ^ { ( r _ { 1 } ) } , i _ { k } ^ { ( r _ { 2 } ) } ) , \\ & \text {where } K = \{ i \colon i ^ { ( r _ { 1 } ) } \neq 0 \ \wedge \ i ^ { ( r _ { 2 } ) } \neq 0 \} ,$$

So far the positions in the feature vectors in which at least one of the reviews does not comment on the attribute do not contribute to the distance. Can they be ignored? Consider the following two feature vectors:

$$\begin{smallmatrix} R 1 \colon & [ & + 1 & 0 & + 1 & 0 & + 1 & 0 & + 1 & 0 & ] \\ R 2 \colon & [ & + 1 & - 1 & 0 & - 1 & 0 & - 1 & 0 & - 1 & ] \\ \end{smallmatrix}$$

In this pair of feature vectors only the first attribute is commented on by both reviewers. As they both mention the attribute positively the above introduced distance function would consider the two reviews as stating a very similar opinion (distance = 0). However, it is obvious that those reviews do not express a similar opinion on the product. Thus, we also have to take these attributes into account that only one of the reviewers comments on. We do so by calculating for both feature vectors the percentage of positively mentioned attributes, taking only the attributes into account that the other reviewer did not comment on since the ones that both commented on already contribute to the first part of our distance function. Those two values are then subtracted from each other to measure the difference in their general opinion about the remaining attributes (see equation 5).

$$\L h ( r _ { 1 } , r _ { 2 } ) = & \, | \frac { L _ { 1 + } } { L _ { 1 } } - \frac { L _ { 2 + } } { L _ { 2 } } | , \\ \text {where } L _ { 1 } \ = \ & | \{ i \ \colon i ^ { ( r _ { 1 } ) } \neq 0 \wedge i ^ { ( r _ { 2 } ) } = 0 \} | \\ & \quad L _ { 1 + } = | \{ l \in L _ { 1 } \ \colon l > 0 \} | \\ & \quad L _ { 2 } \ = \ | \{ i \ \colon i ^ { ( r _ { 2 } ) } \neq 0 \wedge i ^ { ( r _ { 1 } ) } = 0 \} | \\ & \quad L _ { 2 + } = | \{ l \in L _ { 2 } \ \colon l > 0 \} | \\ \text {Finally, both pairs of the distance function are weighted with the}$$

Finally, both parts of the distance function are weighted with the number of attributes that contribute to it, leading to the following distance function (equation 6):

$$r & = \frac { K } { K + L 1 + L 2 } * f ( r _ { 1 } , r _ { 2 } ) \\ & + \frac { L 1 + L 2 } { K + L 1 + L 2 } * h ( r _ { 1 } , r _ { 2 } ) * w$$

where the factor w allows to balance the influence of the two aspects of the distance function.

## 4.3 Circular Correlation Map

The Circular Correlation Map offers a detailed view on the data. It was introduced in [18] and can be used to find correlations between the different aspects of the data set (such as the attributes, the total score or the assigned cluster id). Figure 5-7 shows an application example in which feedback of customers that bought a notebook in an online store was analyzed. The feedback was directly collected by a company in order to find out where improvements are necessary.

A feature vector is added to the diagram as follows: for each attribute that the customer commented on a line is drawn from the position of the document ID on the right semicircle to the respective score value of that review in the middle and from the score to the position of the attribute on the left semicircle. The color of a line is determined by the opinion that was expressed on the attribute (blue = positive, red = negative). If multiple lines are on top of each other the percentage of positive comments is calculated and the lines are colored accordingly. The width of a line represents the number of lines that are on top of each other.

Figure 5. All Customer Comments. Most comments have an overall positive tendency (many blue lines).

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2009_artifacts/image_000004_3f52b6b882e39eeb511d8d18c39d882b32979ea9171b35d10c603f12dbc3d392.png)

[Figure Type]: Data Visualization (Chord Diagram / Sankey-style Network Diagram)

This figure is a chord diagram visualizing relationships between two sets of categorical variables: “attribute” on the left and “DocID” on the right, with a central axis labeled “score” acting as a pivot point for directional flow. The diagram uses colored lines (chords) to represent associations or transitions between attributes and document IDs, with color encoding indicating directionality or type of relationship:

- Blue lines: Likely represent positive associations, forward mappings, or high-scoring connections.
- Red lines: Likely represent negative associations, inverse mappings, or low-scoring connections.
- Gray lines: May indicate neutral, unweighted, or bidirectional relationships.

The “attribute” side lists 20 distinct categories arranged radially clockwise from top-left to bottom-left:
optics, laptop, email, website, printer, phone, product, software, purchase, visa, delivery, service, time, store, price, order, item, index, (and possibly one more partially obscured).

The “DocID” side lists 20 document identifiers arranged radially clockwise from top-right to bottom-right:
203, 186, 179, 171, 166, 159, 153, 147, 142, 137, 132, 127, 122, 117, 112, 108, 103, 94, 99, 84, 79, 73, 68, 63, 57, 51, 46, 39, 33, 27, 20, 11, 1 — note that some numbers are repeated or misaligned due to radial layout; actual count appears to be ~30 unique DocIDs based on visible labels.

Each chord connects an attribute to a DocID, passing through the central “score” axis. The thickness or density of chords may imply strength or frequency of association, though no explicit scale is provided. The radial arrangement suggests a circular layout optimized for displaying many-to-many relationships without clutter.

Key observations:
- High connectivity: Most attributes connect to multiple DocIDs, and vice versa, indicating a dense bipartite graph structure.
- Color-coded flows: Blue dominates upper half, red dominates lower half — suggesting a polarity or classification along the vertical axis (e.g., positive vs. negative sentiment, relevance score thresholds, or category types).
- Central “score” axis: Acts as a funnel or transformer — perhaps representing a scoring function applied to attribute-DocID pairs before visualization.
- No numerical values are explicitly shown for scores or weights; only categorical labels and DocID numbers are present.
- The diagram does not provide confidence intervals, error bars, or statistical measures — it is purely relational and structural.

Technical relevance:
This visualization likely originates from information retrieval, text mining, or recommendation systems research — where attributes (features, keywords, metadata) are mapped to documents (records, articles, products), and a scoring mechanism determines relevance or association strength. The use of color-coded chords allows rapid visual inspection of which attributes drive which documents, and whether those associations are consistently positive (blue) or negative (red) across the dataset.

No speculation beyond visual evidence: There is no legend explaining what blue/red/gray mean, nor any axis units or quantitative scales. All interpretations are based solely on spatial arrangement, color coding, and label content.

Final note: The diagram is not a traditional chart with axes and units, but a network visualization designed for exploratory analysis of complex relational data. Its primary purpose is to reveal patterns in co-occurrence or association strength between attributes and documents, filtered or weighted by an underlying “score” metric.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2009_artifacts/image_000005_c17db9f96d0c988643cfffbb4bf8f314bcbeb8830514f00911668b9677afb459.png)

[Figure Type]: Radar Chart (Spider Plot) displaying attribute scores across multiple documents.

1. **Title/Labels**:
   - Top-left label: “attribute” — indicates the radial axis represents different attributes (e.g., laptop, email, website, printer, phone, product, software, purchase, visit, delivery, service, time, store, price, order, issue, item, index).
   - Top-center label: “score” — indicates the radial distance from center represents the magnitude of the score for each attribute.
   - Top-right label: “DocID” — indicates the angular position around the circle corresponds to different document identifiers (numbered 1 through 57, visible along the bottom-right arc).

2. **Axes and Scale**:
   - The chart is circular with a central origin point.
   - Radial axis (score): No explicit numerical scale is shown; however, lines extend outward from center to represent increasing scores. The longest lines (red) correspond to higher scores, shortest (blue) to lower scores.
   - Angular axis (DocID): Documents are arranged clockwise from approximately 3 o’clock position (DocID 1) to 5 o’clock position (DocID 57), with intermediate DocIDs labeled along the perimeter (e.g., 11, 20, 27, 33, 39, 45, 51, 57).

3. **Data Representation**:
   - Each attribute is represented by a colored line radiating from the center to its corresponding DocID angle.
   - Color coding:
     - Red lines: Attributes such as “service”, “time”, “store”, “price”, “order”, “issue”, “item”, “index” — these show high scores (longer radial extent).
     - Blue lines: Attributes such as “option”, “laptop”, “email”, “website”, “printer”, “phone”, “product”, “software”, “purchase”, “visit”, “delivery” — these show lower scores (shorter radial extent).
     - Gray line: “option” — appears to be an outlier or special case, positioned between red and blue but closer to blue.
   - For each DocID, multiple attributes are plotted simultaneously, allowing comparison of how different attributes score across documents.

4. **Quantitative Trends**:
   - Highest-scoring attributes (red) consistently appear in the lower-left quadrant of the chart (approximately 7–10 o’clock positions relative to center), suggesting these attributes are more prevalent or significant across most documents.
   - Lowest-scoring attributes (blue) cluster in the upper-left quadrant (approximately 10–12 o’clock positions), indicating they are less frequently scored or have lower values.
   - Document IDs increase clockwise; no clear monotonic trend in scoring per document is evident without numerical values, but visual clustering suggests some documents may have higher overall scores (longer lines) than others.
   - No confidence intervals, error bars, or statistical annotations are present.

5. **Key Takeaways**:
   - This visualization enables comparative analysis of attribute importance or frequency across 57 documents.
   - Red attributes dominate in score magnitude, while blue attributes are consistently lower.
   - The layout allows identification of which attributes are most relevant per document (by line length at that DocID angle).
   - The chart does not provide absolute score values, only relative comparisons within and across documents.

Note: The term “index” appears as an attribute near the bottom, possibly referring to indexing or metadata rather than a content attribute. The gray line for “option” may indicate a neutral or baseline category, though no legend explains color semantics beyond visual grouping.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2009_artifacts/image_000006_ac60f11a12d30e49667e37723dcc7e100e0ecb9d2ca07ed99f0d0c7a403c6740.png)

[Figure Type]: Data Visualization (Sentiment Analysis Network Graph with Color-Coded Sentiment Intensity)

This figure is a network-style visualization used to represent sentiment analysis results across multiple documents or customer reviews, mapped onto a conceptual space defined by attributes and service interactions. It combines structural connectivity (lines between nodes) with color-coded sentiment intensity (via a vertical legend bar).

---

**1. Title, Subtitle, Legend Categories, and Axis Labels:**

- **No explicit title or subtitle** is present in the image.
- **Legend (right side):** Labeled “percent positive”, ranging from 0.0 (dark red) to 1.0 (dark blue), with intermediate thresholds at 0.25, 0.33, 0.6, and 0.7. The color gradient maps:
  - Dark red → low positivity (~0.0–0.25)
  - Light red/pink → moderate-low positivity (~0.25–0.33)
  - Gray → neutral/mid-range positivity (~0.33–0.6)
  - Light blue → moderate-high positivity (~0.6–0.7)
  - Dark blue → high positivity (~0.7–1.0)

- **Axes / Conceptual Dimensions:**
  - Left axis label: “attribute” — likely representing product features or complaint categories (e.g., “device”, “service”).
  - Top axis label: “store” — possibly indicating retail locations or support channels.
  - Right axis label: “DocID” — document identifiers (e.g., review IDs like 100, 180, 173, etc.).
  - Bottom axis: unlabeled but appears to be a continuation of “DocID” or a secondary dimension for clustering similar documents.

---

**2. Numerical Values, Extremes, Trends, and Quantitative Features:**

- **Document IDs (DocIDs):** Visible along the right and bottom edges include:
  - Top-right cluster: 100, 180, 173, 167, 129, 118, 111, 92, 80
  - Bottom-right cluster: 70, 65, 58, 51, 45, 39, 29, 21, 12, 2
  - These are not ordered numerically; they appear grouped by sentiment or attribute association.

- **Sentiment Percentages (from legend):**
  - Highest positivity: ~1.0 (dark blue lines connecting to DocIDs 100, 180, 173, 167)
  - Lowest positivity: ~0.0 (dark red lines connecting to DocIDs 2, 12, 21, 29, 39, 45, 51, 58, 65, 70)
  - Mid-range: gray lines connect to DocIDs 80, 92, 111, 118, 129

- **Primary Quantitative Trend:**
  - Documents with higher DocID numbers (e.g., 100–180) are predominantly associated with high-positive sentiment (blue lines).
  - Documents with lower DocID numbers (e.g., 2–70) are predominantly associated with low-positive or negative sentiment (red lines).
  - This suggests an inverse relationship between DocID value and sentiment positivity — though this may be coincidental or artifact of data ordering rather than causal.

- **Node Connections:**
  - Central node labeled “service” connects to all DocIDs via colored lines.
  - Another node labeled “device” connects primarily to the lower cluster of DocIDs (red lines).
  - A node labeled “store” connects to the upper cluster of DocIDs (blue lines).
  - This implies that “service” is a common factor across all documents, while “device” issues correlate with negative sentiment, and “store” interactions correlate with positive sentiment.

- **Highlighted Text Box:**
  - Contains a sample review:  
    > “I had a problem - Microsoft media player had a bad file or something and caused problems. See case 7328267388. I held off on thier fix and had my savy son look at it. He was able to correct the problem. Time to reach customer service took very long. Once reached customer service was willing to help and they were nice. I will suggest speak slower and louder. — avg=1, #=1”
  - This review is linked to DocID 100 (via blue line from

Figure 6. Analyzing the score 1 comments: Service is one of the attributes that is often mentioned negatively.

Figure 7. Subset of comments on service. Not all the customers are dissatisfied with the service. But this was a hot topic in the score 1 comments.

The tool allows to interactively select subsets of the graph to analyze them in detail. Figure 5 gives a visual overview of the relationships between attributes, customer score, and the document ID. In Figure 6 only the lines with a user-given score of 1 are displayed. The visualization allows us to detect the main problems that led to the low scores. The thick red lines that lead to the attributes "service, time and order" reveal that those aspects troubled the customers. To find out if the service is in general perceived negatively by the customers, we next select the subset of lines that represent the comments on "service" (Figure 7). It can be seen that this is not the case as customers that gave a high score on average also commented positively on the service attribute. However, the thickness of the line from "service" to score 1 in relation to the total number of score 1 reviews signals that this was a hot topic among the reviews with score 1. Please note that in this visualization it is also possible to go to the lowest level of abstraction and read the text of the review (see Figure 7).

## 5 EVALUATION

The evaluation of our approach consists of an evaluation of the novel attribute extraction method as well as a detailed discussion of the results with a description of opportunities for performance enhancements.

## 5.1 Evaluation of the attribute extraction

In order to evaluate the quality of our attribute extraction approach a small user study was conducted. For the evaluation scenario the 40 top terms according to frequency were compared to the 40 top terms extracted by our discrimination-based approach (listed in Figure 2). For each of the terms the participants of the user study had to decide whether it is a printer attribute of which they would want to know if users generally liked or disliked it before buying a particular printer, which are precisely the kind of terms that should be extracted. In order to avoid any bias the terms extracted by both approaches were merged and the terms were ordered alphabetically. Thus, the participants did not know by which method a term was originally extracted. As participants of the user study five rather experienced printer owners were recruited.

An interesting outcome of the user study was that users have quite varying preferences on attribute terms. For 31 out of the 40 terms that our method extracted at least one participant thought that they were useful printer attributes. For the 40 top-frequency terms only 21 terms were found to be useful by at least one user. The detailed comparison of the result of both methods is shown in Figure 8. Our method clearly outperforms the standard frequencybased method by a significant margin (at least 44% more relevant attributes).

## 5.2 In-depth evaluation of error sources and improvement potentials

As a ground truth for the performance evaluation of our method we used a manually annotated benchmark data set of product reviews which is publicly available [16]. The dataset contains customer reviews in which for every sentence the commented product attributes are listed and additionally the polarity of the attribute evaluation is given. For the evaluation only subjective sentences were considered, i.e. sentences containing positive or negative statements about the attributes. Furthermore the list of

## Evaluation of Attribute Extraction

Figure 8. Results of the user-study. On the x-axis the number of users is listed that have voted for an extracted term. The y-axis indicates how many terms were identified by at least x users as useful attributes. A number of 5 users implies that it was an unanimous vote. For each individual user vote threshold our method finds at least 44% more useful attributes than the topfrequency method.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2009_artifacts/image_000007_47326e702af85ff6f351d7e509a09586d48914459a5126fa98f6485d20892a7a.png)

[Figure Type]: Line Chart comparing two term extraction methods across varying numbers of user votes.

Detailed explanation:
- Title: None explicitly provided in the image.
- Legend categories:
  - Blue line: "Discrimination-based Term Extraction (ours)"
  - Red line: "Frequency-based Term Extraction"
- X-axis label: "number of user votes" with integer values from 1 to 5.
- Y-axis label: "number of attributes (with at least x votes)" with scale from 0 to 40.

Quantitative trends and values:
- At 1 user vote:
  - Discrimination-based: ~31 attributes
  - Frequency-based: ~21 attributes
- At 2 user votes:
  - Discrimination-based: ~26 attributes
  - Frequency-based: ~18 attributes
- At 3 user votes:
  - Discrimination-based: ~16 attributes
  - Frequency-based: ~11 attributes
- At 4 user votes:
  - Discrimination-based: ~14 attributes
  - Frequency-based: ~9 attributes
- At 5 user votes:
  - Discrimination-based: ~9 attributes
  - Frequency-based: ~4 attributes

Primary quantitative trends:
- Both methods show a decreasing trend in the number of extracted attributes as the number of required user votes increases.
- The Discrimination-based method consistently extracts more attributes than the Frequency-based method across all vote thresholds.
- The gap between the two methods widens as the number of required votes increases — for example, at 1 vote the difference is ~10 attributes, while at 5 votes it is ~5 attributes (though absolute numbers are lower).
- The rate of decline is steeper for the Frequency-based method after 3 votes, suggesting diminishing returns or higher sensitivity to vote threshold for that method.

Key takeaways:
- The Discrimination-based method is more robust to increasing vote thresholds, retaining more attributes under stricter conditions.
- The Frequency-based method is more sensitive to vote requirements, yielding significantly fewer attributes as the threshold rises.
- This suggests that if the application requires filtering based on higher consensus (more votes), the Discrimination-based approach may be preferable for maintaining attribute coverage.

attributes was given.

The overall accuracy of our method on this benchmark dataset was 0.72. In order to discover the error sources we studied these sentences in detail for which the attribute polarity was incorrectly determined. The observed error sources can be subdivided into two main categories: Errors that have their origin in the inadequacy of the opinion word list and errors that are due to the limited possibilities to automatically derive semantics from natural language sources respectively to solve semantic ambiguities. Table 1 shows a subdivision of the 51 manually examined errors into 7 error sources.

Table 1. Overview of the main error categories

|   Main Error Sources In % | Main Error Sources In %               | of all Errors   |
|---------------------------|---------------------------------------|-----------------|
|                        1. | Errors in opinion word list           | 19.6 %          |
|                        2. | Domain-dependency of opinion words    | 23.5 %          |
|                        3. | Attribute-dependency of opinion words | 5.9 %           |
|                        4. | Opinion word combinations             | 13.7 %          |
|                        5. | Fixed expressions and phrases         | 21.6 %          |
|                        6. | But-clauses                           | 7.8 %           |
|                        7. | Implicit attributes                   | 2.0 %           |

Errors due to the opinion word list:

1. The opinion signal word list that we use turned out to be erroneous which means that on the one hand it contains words that definitely are no opinion signal words and on the other hand certain opinion signal words are missing.
2. The general nature of the opinion word list implies that it does not contain context-dependent opinion signal words. For digital cameras important opinion signal words could be for example "sharp", "light", "blurry" or "quick" which are not included in the general list. At the same time words such as "capture" or "shot" might evoke negative emotions in general but cannot be considered as negative in the context of a digital camera.
3. Some of the opinion signal words have no generally valid polarity but depend on the nature of the attribute they describe. For example a "short" response time may be favorable for a camera but a "short" battery life is not.
4. Finally, composed opinion signal words such as "last long", "easy to manipulate", and "exceeded my expectations" are lacking in the list.

Errors due to the ambiguity of natural language respectively the difficulties of automatic detection of semantics:

5. Composed expressions and fixed phrases cannot be detected by just searching for single signal words (e.g. "this camera will not let you down", "I got this camera about a month ago and I can't put it down", "features…are unmatched for any camera in this price range", "8mb for a camera like this is a joke"). The same applies for poetic descriptions, metaphors or ironic statements.
6. Our mapping strategy may fail if a turn of opinion is introduced by conjunctions such as "but, however …" like in the following sentence: "The battery life seems to be on the short side but adequate for most situations."
7. There are cases when an attribute is not explicitly but only indirectly mentioned. For example in the sentence "The camera is too small" the attribute "size" is implicit.

While natural language ambiguities (errors 5-7) are hard to resolve automatically the adaptation of an opinion word list is a onetime effort that could lead to considerable improvements. Therefore we manually edited our general opinion signal word list by deleting problematic words and inserting missing ones (see error 1). In addition, we included opinion words that are opinionbearing in our concrete task and eliminated words from the list that in our case were not useful (see error 2). Without any further refinement we were able to increase our performance by 15% and got an overall satisfactory accuracy of 0.83. Further improvement would be possible by a separate opinion word list for each attribute (error 3) and opinion word combinations (error 4).

## 6 RELATED WORK

Within the context of opinion analysis three main tasks can be distinguished: Subjectivity Analysis (detecting whether a text is subjective or objective), Sentiment Analysis (detecting whether the general opinion in a text is positive, neutral or negative), and Opinion Mining (additionally analyzing what has been commented on positively or negatively). As our approach is clearly situated within the context of opinion mining we are going to review primarily these latter approaches in this related work section. A more comprehensive overview on opinion analysis techniques can be found in [9]. Furthermore, we compare our approach to existing techniques for the visualization of extracted opinions.

## 6.1 Attribute-based opinion mining

Attribute-based opinion mining is often made by two successive steps: First, the attributes (sometimes also called features), that have been commented on, are identified. Secondly, the respective opinion that has been expressed on them is detected.

Different approaches to extract the attributes exist. In [5, 17] the Apriori algorithm is used to find frequent features (that means sets of terms that occur frequently together in a sentence). Subsequently, two pruning steps are applied to refine the result. In contrast to this approach, Popescu et al. [10] consider all noun phrases as attributes whose frequency is above a certain threshold. The list of attributes is then further filtered by calculating the PMI score (Point-wise mutual information) between each phrase and discriminator phrases (such as "is a scanner" or "scanner has" etc. in case of reviews on scanners). The PMI scores are calculated on a set of web documents containing the product name. The paper reports a 22% increase in precision with 3% loss of recall compared to the results reported in [5]. [15] proposes and compares two different approaches. One of them is based on a mixture language model and the other one applies the likelihoodratio test. They report better results when using the likelihoodratio test. Titov and McDonald introduce in [19] the concept of a Multi-Aspect Sentiment model that is based on an adaption of Latent Dirichlet Allocation to extract rated attributes (here called aspects) from reviews. Finally, the approach of Kim and Hovy [6] is based on FrameNet, an online lexical database which consists of 800 semantic frames. The idea is to label each sentence that contains an opinion-bearing term with semantic roles and defer the attribute and opinion holder in the sentence from these.

Our approach is different from all the above in that we determine the attribute by our novel discrimination-based method. Our mapping of opinion words to the attributes is similar to [5, 17]. However, we use a different weighting function and a cut-off value, which both improves the performance. We also aggregate the sentence level opinion into an overall opinion value on the review level.

## 6.2 Visual Opinion Analysis

Visualization of opinions has not yet been a major focus of research in the area. In [7], for example, the authors suggest to use traditional bar charts to visualize how many positive respectively negative statements exist within the document corpus. The advantage of our technique is that it is much more scalable with respect to the number of attributes and the number of products that can be displayed. Furthermore, our matrix-based visualization simplifies the comparison between both different attributes and different products.

Among the other visualizations of opinion mining results is Pulse [2] which clusters reviews according to topic and then calculates the average opinion per cluster. The result is displayed in a treemap with color being mapped to the average opinion. The BLEWS system introduced in [3] analyzes blogs with respect to their political orientation. The average emotional sentiment of a set of articles is visualized as a glow around the bars that represent the number of documents that link to a specific news article. Morinaga et al. [8] display characteristic phrases for the group of positive or negative sentences in a 2D scatterplot. In [14] the development over time of RSS feeds that report on the U.S. elections is visualized. Finally, [4] has to be mentioned as the only technique that does not only display positive or negative sentiment but also other aspects such as pleasure, pain, power conflict etc. The detected emotions are visualized in an adapted rose plot.

To the best of our knowledge currently no technique exists that analyzes and visualizes customer feedback with respect to clusters of reviews in which similar opinions are expressed. In addition, we provide correlation maps to visualize the detailed distribution and correlations of attributes, opinions, and scores.

## 7 CONCLUSIONS AND FUTURE WORK

Providing better access to the large amount of textual customer feedback data has a high impact both for the companies that need to know what the customers like or dislike about their products and for the customers who want to find the product that fits best to their needs. In this paper we address the whole opinion analysis pipeline and introduce novel techniques for the automatic feature extraction as well as for the visual analysis of the detected opinions. First, we extract the important information out of the unstructured natural language reviews and make it accessible in a structured format. Our main contributions here are a new discrimination-based attribute extraction method and a novel opinion feature construction that generates one feature vector per review breaking the overall opinion down into opinions about individual product attributes. Secondly, we develop innovative visual analytics methods in order to make the large amount of review opinions easily and quickly accessible to the analyst. Interesting opinion profiles are revealed by review summary and clustering visualizations, to allow an interactive exploration and to discover hidden patterns and relations. Our contributions are the new visual summary reports, a novel distance function for clustering review feature vectors, the cluster thumbnails and the circular correlation maps.

The presented visualization techniques have been developed in cooperation with a product manufacturer and are thus optimized for their specific needs. We believe that those visualizations also provide valuable insight for customers. However, a visualization that is specialized on potential buyers might additionally highlight the (negative) outliers in the set of product reviews as they are often considered to be the most informative ones for deciding if a product fits ones needs.

In the future, we would like to provide more detailed information by analyzing the context of the attributes (cooccurrence analysis). In addition, improving the automatic opinion extraction by applying more sophisticated linguistic methods for negation handling, anaphora resolution and the development of techniques to detect irony are challenging problems that need more research.

## REFERENCES

- [1] V. Buvac, Internet General Inquirer, http://www.webuse.umd.edu:9090/
- [2] M. Gamon, A. Aue, S. Corston-Oliver, and E. Ringger. Pulse: Mining customer opinions from free text. In Advances in Intelligent Data Analysis VI, pages 121-132. 2005.
- [3] M. Gamon, S. Basu, D. Belenko, D. Fisher, M. Hurst, and A. C. König. BLEWS: Using blogs to provide context for news articles. In Proc. of 2 nd AAAI Conf. on Weblogs and Social Media, 60-67, 2008.
- [4] M. L. Gregory, N. Chinchor, P. Whitney, R. Carter, E. Hetzler, and A. Turner. User-directed sentiment analysis: Visualizing the affective content of documents. In Workshop on Sentiment and Subjectivity in Text, pages 23-30, 2006.
- [5] M. Hu and B. Liu. Mining and summarizing customer reviews. In KDD '04: Proc. of the tenth ACM SIGKDD Conference on Knowledge discovery and data mining, pages 168-177. ACM, 2004.
- [6] S.-M. Kim and E. Hovy. Extracting opinions, opinion holders, and topics expressed in online news media text. In Proc. of the ACL Workshop on Sentiment and Subjectivity in Text, pages 1-8. Association for Computational Linguistics, 2006.
- [7] B. Liu, M. Hu, and J. Cheng. Opinion observer: analyzing and comparing opinions on the web. In WWW '05: Proceedings of the 14th international conference on World Wide Web, pages 342-351. ACM, 2005.
- [8] S. Morinaga, K. Yamanishi, K. Tateishi, and T. Fukushima. Mining product reputations on the web. In KDD '02: Proc. of the eighth ACM SIGKDD international conference on Knowledge discovery and data mining, pages 341-349. ACM, 2002.
- [9] B. Pang and L. Lee. Opinion mining and sentiment analysis. Foundations and Trends in Information Retrieval, 2(1-2):1-135, 2008.
- [10] A.-M. Popescu and O. Etzioni. Extracting product features and opinions from reviews. In HLT '05: Proc. of the conference on Human Language Technology and Empirical Methods in Natural Language Processing, pages 339-346. Assoc. for Computational Linguistics, 2005.
- [11] L. Ramshaw and M. Marcus. Text chunking using transformation-based learning. In Proc. of the Third ACL Workshop on Very Large Corpora, 1995.
- [12] G. Salton, A.Wong, and C. Yang. A vector space model for automatic indexing. Commun. ACM, 18(11):613-620, 1975.
- [13] K. Toutanova, D. Klein, C. D. Manning, and Y. Singe. Feature-rich part-of-speech tagging with a cyclic dependency network. In NAACL '03: Proc. of the 2003 Conference of the North American Chapter of the Association for Computational Linguistics on Human Language Technology, pages 173-180, 2003.
- [14] F. Wanner, C. Rohrdantz, F. Mansmann, D. Oelke, and D. A. Keim. Visual sentiment analysis of rss news feeds featuring the us presidential election in 2008. In Workshop on Visual Interfaces to the Social and the Semantic Web (VISSW 2009), 2009.
- [15] J. Yi, T. Nasukawa, R. Bunescu, and W. Niblack. Sentiment analyzer: Extracting sentiments about a given topic using natural language processing techniques. In ICDM '03: Proc. of the Third IEEE International Conference on Data Mining, page 427. IEEE Computer Society, 2003.
- [16] M. Hu and B. Liu. Review Datasets. http://www.cs.uic.edu/~liub/FBS/ sentiment-analysis.html
- [17] X. Ding, B. Liu, and P.S. Yu. A holistic lexicon-based approach to opinion mining. In Proc. of the international Conference on Web Search and Web Data Mining (WSDM '08). ACM, pages 231-240, 2008.
- [18] D. Keim, M. Hao, U. Dayal: "Business Process Impact Visualization and Anomaly Detection". In Information Visualization Journal. Palgrave Publisher, January, 2006.
- [19] I. Titov and R. McDonald, A Joint Model of Text and Aspect Ratings for Sentiment Summarization. In: Proceedings of ACL-08: HLT, pages 308-316, Assoc. for Computational Linguistics, 2008.