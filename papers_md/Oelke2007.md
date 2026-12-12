## ABSTRACT

In computer-based literary analysis different types of features are used to characterize a text. Usually, only a single feature value or vector is calculated for the whole text. In this paper, we combine automatic literature analysis methods with an effective visualization technique to analyze the behavior of the feature values across the text. For an interactive visual analysis, we calculate a sequence of feature values per text and present them to the user as a characteristic fingerprint. The feature values may be calculated on different hierarchy levels, allowing the analysis to be done on different resolution levels. A case study shows several successful applications of our new method to known literature problems and demonstrates the advantage of our new visual literature fingerprinting.

Keywords: Visual literature analysis, visual analytics, literature fingerprinting

Index Terms: J.5 [Computer Applications]: Arts and Humanities-Linguistics, Literature; I.6.9 [Visualization]: Information Visualization-Visualization Techniques and Methodologies

## 1 INTRODUCTION

Traditional literary analysis is mostly done without the use of a computer. One of the reasons is obvious: to properly understand a text not only the words that are used are important but also the context they are used in, and understanding them in the context is difficult to achieve algorithmically. However, there are some fields of literary analysis in which computers have already proved useful in the past. This includes the classification of texts and some aspects of literary criticism. Often these methods are based on features that are supposed to characterize the text. Feature extraction methods can be as simple as calculating the average sentence length or as complicated as estimating the vocabulary richness of a text. In the case of text classification often conventional classification methods such as Support Vector Machines or Bayesian Networks are used, that work fully automatically. In other applications, for example in the case of authorship attribution, more transparency is required. Then, nearest neighbor classification is a popular approach in which an unclassified document is attributed to the author with the most similar features given some reference documents with known authorship. For methods that are based on multidimensional feature vectors often a transformation to a low dimensional space is done (using PCA, SVD or Karhunen-Lo`eve transform) and the results are visualized in a two-dimensional scatterplot [3, 9, 12] or with barcharts [9]. All the approaches have in common, that a single feature vector or value is used to characterize the whole text. This means that a lot of information is disregarded, since the change of the values as the text proceeds can reveal characteristic traits of an author or show interesting patterns (see fig. 1 for a first impression).

∗ e-mail: keim@inf.uni-konstanz.de

† e-mail: oelke@inf.uni-konstanz.de

## Literature Fingerprinting: A New Method for Visual Literary Analysis

Daniel A. Keim∗ University of Konstanz Daniela Oelke †

University of Konstanz

Figure 1: Visualization of the two novels "The Iron Heel" and "Children of the Frost" by Jack London. Color is mapped to vocabulary richness. It can easily be seen that the structure of the two novels is very different with respect to this measure. This would be camouflaged if only a single value for each book would be calculated.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000000_9342fd8035bbc4a3d251f5cbe33c3169b9fc0ad307c3f8f060e663b92c401855.png)

[Figure Type]: Data Visualization (Heatmap-style pixel grid comparison)

This figure presents two side-by-side pixelated heatmaps, each labeled with a distinct identifier: “Children_Frost” on the left and “Iron_Heel” on the right. The visual format resembles a low-resolution heatmap or color-coded matrix, where each cell represents a discrete data point mapped to a color gradient.

On the far right edge of the image, a vertical color bar serves as a legend, transitioning from deep blue at the top through lighter blues and purples, into white, then beige/tan, and finally to reddish-orange at the bottom. This indicates a quantitative scale — likely representing values such as temperature, concentration, intensity, or another continuous variable — where blue corresponds to lower values and red/orange to higher values.

“Children_Frost” displays a predominantly cool-toned palette: shades of light blue, medium blue, and purple dominate, with minimal presence of warm colors. The distribution appears relatively uniform but with some localized variation — for instance, a slightly darker blue region near the bottom-right corner. The overall shape is rectangular with a small missing pixel block in the lower-right, suggesting either data absence or intentional masking.

“Iron_Heel” exhibits a more heterogeneous color distribution. It features prominent horizontal bands: a wide band of beige/tan across the upper-middle section, flanked above and below by white and light-blue regions. A distinct dark blue horizontal stripe runs near the bottom, contrasting sharply with the warmer tones above. The rightmost portion of this grid shows a transition toward deeper blue, while the left side retains more neutral-to-warm hues. The shape is also rectangular but includes an irregular cutout in the lower-right, similar to the left panel.

No axis labels, units, numerical scales, or statistical annotations are present. The figure does not convey exact numerical values, confidence intervals, or directional trends beyond qualitative color-based inference. Its primary function appears to be comparative visualization — highlighting differences in spatial distribution or magnitude between two datasets (“Children_Frost” vs. “Iron_Heel”) using a shared color scale.

Key takeaways:
- Both grids use the same color mapping, enabling direct visual comparison.
- “Children_Frost” is dominated by low-value (blue/purple) regions; “Iron_Heel” contains significant high-value (beige/orange) areas.
- Structural differences in pixel arrangement suggest different underlying data patterns or sampling methods.
- The absence of axes or units limits quantitative interpretation; the figure is best understood as a qualitative or semi-quantitative comparative display.

The figure likely originates from a scientific or technical context involving spatial data analysis, possibly related to material science (given “Iron_Heel”), environmental monitoring (“Frost”), or biological imaging (“Children”), though no explicit domain is indicated.

Our idea presented in this paper is to calculate the features for different hierarchy levels of the text (such as words, sentences, chapters, . . . ) and create a characteristic fingerprint of the text which contains significantly more information than just a single number and therefore enables the user to gain a deeper understanding. We successfully apply the method to known literature problems (e.g. authorship attribution) and show that by combining the automatic analytical methods of literature science with an effective visualization technique new insights into literary texts can be gained.

## Outline

The rest of the paper is organized as follows: In section 2 the different types of computer-based literary analysis are introduced and different variables for literary analysis are briefly reviewed. Using some of the variables, in section 3 we then test their discrimination power with respect to the authorship attribution problem using novels of Mark Twain and Jack London. In section 4, we locally analyze the literature fingerprints of two novels of Twain and London and of a much bigger and more diverse text - the bible. Section 5 introduces our framework and finally, section 6 concludes the paper and outlines some interesting future applications of our new technique that are planned together with literature scientists.

## 2 BASICS FROM LITERATURE SCIENCE

## 2.1 Computer-based literary analysis

In a number of recent digital library projects, huge amounts of literature have already been digitized. In order to be able to computationally support the analysis of these texts algorithms are needed that can cope with all levels of natural language, namely the lexical, syntactic, and semantic aspects. Although the field of natural language processing has made significant progress over the last years, there are still a number of aspects the algorithms cannot cope with properly. This is especially true if the semantics or meaning of a text has to be taken into account, because of the vast amount of words, which have different meanings in different contexts, and the impressive flexibility and complexity of natural language. Still, computers are of great help whenever the lexical or syntactic structure of a text needs to be analyzed. In this section, we introduce two fields of computer-based literary analysis, in which computers have already been successfully applied, namely text classification and different types of literary criticism.

Three different types of text classification can be distinguished: topic-oriented classification, classification into genres, and authorship attribution. For topic-oriented classification often TF-IDF vectors are used to characterize a text. TF-IDF (term frequency - inverted document frequency) vectors are made up of the frequency of each term in the document corpus weighted by the importance of that term with respect to the other documents in the corpus. Intuitively, a term is seen as characteristic for a document if its frequency within the document is much higher than its frequency in the rest of the corpus [10]. A typical application of topic-oriented classification is, e.g., labeling newspaper articles as Politics, Business, Sports, or Entertainment. For discrimination between different literary genres, such as Fiction / Non-Fiction, Children's literature, Travel literature, Poetry, etc., it is useful to consider the grammatical structure, the parts of speech used, and even the layout of the text in addition to TF-IDF vectors. In contrast, a special requirement of authorship attribution is that the extracted features should not be consciously controllable by the writer to prevent the method from being misdirected by a forged text. Note that for all mentioned methods the quality of the classification highly depends on the suitability of the features for discriminating the objects of the given categories. Therefore, enabling the user to understand the discrimination power of the features with respect to the classification task is of high importance.

Computer-assisted literary criticism is a rather young field in the studies of literature. According to [6], a frequently mentioned objection is that the words and sentences of a text cannot be analyzed without properly taking the context they are used in into account. Therefore, most researchers in literary studies only use computers to collect data that is afterwards analyzed conventionally. Yet, there are some cases in which the computer has already proven useful, e.g., for comparing an author's revisions (from version to version) or for the analysis of prosody and poetic phonology. Computer-assisted studies have also been performed in the context of sequence analysis, such as assigning quoted passages to speakers and locating them in the sequence of the text [6]. Another interesting field for computer-assisted analysis is translation criticism, in which metrics, rhythm, style, and other variables of the original text and the translation are compared to evaluate the quality of the translation.

All mentioned approaches have in common that one feature vector or value is calculated per text or per text block. Even if the text is split into chapters and paragraphs, usually the value for each chapter or paragraph is considered as a single object. In most cases, the values are averaged over the whole text, which leads to a smoothing of passages with an unusual trend, camouflaging interesting patterns. None of the computer-based literature analysis methods used so far deals with the behavior of the values across the text, which means that this very important information is completely ignored. In our approach, we therefore consider the literature in more detail by analyzing the texts on different hierarchy levels (i.e. calculating one value per sentence, paragraph, chapter, or text block). By visualizing the results of the detailed literature analysis together with their position in the text, even local analyses become possible. Moreover, the comparison of the visualizations for different variables leads to insights about the discrimination power of the different literature analysis variables. Since the success of each of the methods highly depends on an appropriate choice of the feature analysis variables, the possibility to efficiently compare the effectiveness of the variables with respect to a specific task provides new ways of an in-depth literature analysis.

## 2.2 Variables for literary analysis

Different variables for literary analysis have been proposed. They can roughly be classified into three groups: statistical measures, vocabulary measures, and syntax measures. In [8], a comprehensive survey on variables for literary analysis with a focus on authorship attribution can be found. Information about variables for text theme classification can be, for example, found in [7]. In this subsection, we briefly introduce some important text analysis measures to give the reader an overview of the field and provide the necessary background knowledge for the following sections. The focus will be on variables which measure the stylistic traits of literary texts in general and the style of an author in particular.

## Statistical measures

Calculating the average word length or the average number of syllables per word are two simple variables to characterize a text. While the first one does not provide reliable results, the second one can be useful to distinguish different genres. This is intuitively plausible because in poetic texts the number of syllables of a word is much more important than in prose texts.

Sentence length is an indicator of style that can be used to estimate how good the rhythm of a text is preserved in a translation of the text. It is also used for authorship attribution studies, although in the context of authorship attribution it can be problematic since the length of the sentences is consciously controllable by an author and is not meaningful if the text has been edited by someone else. It has been shown that the distribution of sentence length is a more reliable marker for authorship than the average sentence length. Yet, it is also more difficult to evaluate. Here our technique proves useful because the visualization of the results allows an effective comparison of the distribution.

Instead of working on the words directly, it is also possible to analyze the proportions of certain parts of speech (POS) (such as nouns, verbs, adjectives ...) in the text. By this, the degree of formality of a text can be measured or the style of a text can be compared to its translation in another language.

## Vocabulary measures

Vocabulary measures are based on the assumption that authors (and their texts) differ from each other with respect to vocabulary richness (how many words are in the vocabulary of the author and is s/he able to use his/her vocabulary by applying new words as the text proceeds) and with respect to word usage (which words are preferred if several can be applied).

To measure the characteristic word usage of an author the frequencies of specific words are counted. The success of this method highly depends on the appropriate choice of words for which the frequencies are compared. Different approaches have been suggested, e.g., to group the words into categories such as idiomatic expressions, scientific terminology, or formal words, and count the number of occurrences for each group or compare the frequency distributions of the words. Good results have been reported for function words such as "the, and, to, of, in . . . " as the set of words. According to [5], function words have the advantage that writers cannot avoid using them, which means that they can be found in every text and almost every sentence. Furthermore, they have little semantic meaning and are therefore among the words that are least dependent on context. With the exception of auxiliary words they are also not inflected, which simplifies counting them. Finally, the choice of specific function words is mainly done unconsciously which means that it is an interesting measure for authorship attribution.

Measures of vocabulary richness are mainly based on the evaluation of the number of tokens and different types. In the following, let N denote the number of tokens (that is the number of word occurrences which form the sample text, i.e. the text length), V the types (the number of lexical units which form the vocabulary in the sample, i.e. the number of different words), and Vr the number of lexical units that occur exactly r times. A simple measure for vocabulary richness is the type-token ratio (R) defined as

$$R = \frac { V } { N } .$$

This measure has one severe disadvantage, namely its dependency on the length of the text. A more sophisticated method to measure vocabulary richness is the Simpson's Index (D) that calculates the probability that two arbitrarily chosen words will belong to the same type. D is calculated by dividing the total number of identical pairs by the number of all possible pairs:

$$D = \frac { \sum _ { r = 1 } ^ { \infty } r ( r - 1 ) V _ { r } } { N ( N - 1 ) } .$$

While the Simpson's Index takes the complete frequency profile into account, there are also measures that focus on just one specific part of the profile. For example, [8] reports that Honor´e suggested a measure that tests the tendency of an author to choose between a word used previously or utilizing a new word instead, which can be calculated as

$$R = \frac { 1 0 0 l o g N } { 1 - V _ { 1 } / V }$$

and is based on the number of Hapax Legomena (V1) of a text, that means the number of words that exactly occur once. The method is said to be stable for texts with N &gt; 1300. Similar to this, the Hapax Dislegomena (V2) (the words that occur exactly twice) can be used to characterize the style of an author. According to [8], Sichel found that the proportion of hapax dislegomena (V2/V) is stable for a particular author for 1,000 &lt; N &lt; 400,000. At first this seems counterintuitively but with increasing text length not only more words appear twice but also words that formerly occurred twice now occur three times and therefore left the set of hapax dislegomena.

Many other methods to measure the vocabulary richness exist. The interested reader should consult [8] for a deeper investigation of the topic.

## Syntax measures

Syntax-based measures analyze the syntactical structure of the text and are based on the syntax tree of the sentences. As the syntactical structure contains additional information, syntax measures have a high potential in literature analysis and have already been used in some projects. In [4], an experiment is reported in which a new syntax-based approach was tested against some word-based methods and was shown to beat them. In another approach [11], the authors build up syntax trees and develop different methods to analyze the writing style, the syntax depth, and functional dependencies by evaluating the trees. Note that - to a certain extend - the usage of function words also takes the syntax into account, because some function words mark the beginning of subordinate clauses or connect main-clauses. They therefore allow inferences about the sentence structure without analyzing the syntax directly.

## 3 AUTHORSHIP ATTRIBUTION

## 3.1 The concept of authorship attribution

The goal of authorship attribution is to determine the authorship of a text when it is unknown by whom the text has been written or when the authorship is disputed. Authorship attribution can also be used when there is doubt whether the person that claims to have written the text is really the creator. One example for such a doubtful situation is the assignment of the 15th book of the series of the Wizard of Oz. The book was published after the death of its author L. Frank Baum and was said to have been only edited by his successor Ruth Thompson who wrote the next books of the series. However, some literature specialists think that Ruth Thompson also wrote the 15th book and that the attribution to Baum was only due to commercial motives to ease the transition from one author to the next without losing sales. See [5] for an interesting analysis on the problem.

Authorship attribution has also been named stylometry, because the classification is based on the distinct stylistic traits of a document and is independent of its semantic meaning. To measure style, certain features of the text are extracted that clearly discriminate the literary work of one author from another author. Classical authorship attribution is mostly done on a pure statistical basis, excluding non-numeric measures. To get reliable results, enough texts of the potential writers with known authorship have to be available as basis for attributing the text in doubt to one of them.

## 3.2 Case study with literature of Mark Twain and Jack London

In this subsection, we will present the results of a study with literature of Mark Twain and Jack London. Our goal was to test the existing literature analysis measures and see whether our detailed visual representation leads to new insights.

In our study we used the following texts, that are all publicly available from Project Gutenberg [1]:

- Jack London:
- The Call of the Wild
- Children of the Frost
- The Iron Heel
- Jerry of the Islands
- The Sea-Wolf
- The Son of the Wolf.
- Mark Twain:
- A Connecticut Yankee in King Arthur's Court

- A Tramp Abroad

- Chapters From My Autobiography
- Following the Equator
- The Adventures of Huckleberry Finn
- The Innocents Abroad
- Life on the Mississippi
- The Prince and the Pauper
- The Gilded Age: A Tale of Today
- The Adventures of Tom Sawyer.

We preprocessed the texts by removing the preamble and other Gutenberg specific parts of the document and by replacing short forms with the corresponding long forms (e.g. isn't → is not). Afterwards we used the Standford POS tagger to annotate the texts [2]. For that we had to remove the chapter titles, since the tagger is only able to cope with complete sentences (though it is faulttolerant with some grammatical errors). Finally, we split the documents into blocks with a fixed number of words each to be able to show the behavior of the variable values across the text. The number of words per block can be chosen by the user. For this paper, we set the number of words per block to 10,000, but similar results are obtained for a wide variation of this number as long as the blocks are not too small (&gt; 1,000); since some literature analysis measures will provide unstable results when applied to short texts. To obtain a continuous and split-point independent series of values, we overlap the blocks with the neighboring blocks by about 9,000 words.

(a) Function words (First Dimension after PCA)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000001_0d6df559be9582e8556190b46cc2301aeddf7fbedb175520553f56e9202720b5.png)

[Figure Type]: Data Visualization (Heatmap-style bar chart)

This figure is a comparative data visualization displaying aggregated metrics across multiple literary works by two authors: Jack London and Mark Twain. The visualization uses color-coded horizontal bars to represent quantitative values, with a vertical color scale on the right indicating intensity from “low” (orange-red) to “high” (blue-purple). Each bar corresponds to a specific work or chapter, labeled with its title in white text above the bar.

**Legend and Axis:**
- Vertical color bar on the right: Gradient from orange-red at the bottom labeled “low” to blue-purple at the top labeled “high”. This indicates that darker blue/purple represents higher values, while orange/red represents lower values.
- No explicit numerical axis is shown; values are represented qualitatively via color intensity.
- No units are provided — the metric being measured is unspecified but likely relates to textual features such as word frequency, sentiment score, lexical diversity, or another computable property per work.

**Author Grouping:**
The figure is divided into two main sections by author:

1. **Jack London** (top section):
   - Works displayed:
     - Call of the Wild
     - Children of the Sea
     - Iron Heel
     - Jerry of the Islands
     - Sea-Wolf
     - Son of Wolf
   - All bars are predominantly blue-purple, indicating consistently high values across all works.
   - “Sea-Wolf” has the largest bar area, suggesting it may have the highest aggregate value among London’s works.
   - “Call of the Wild” and “Children of the Sea” have smaller bars, possibly indicating fewer chapters or lower aggregate scores.

2. **Mark Twain** (bottom section):
   - Works displayed:
     - A Connecticut Yankee in King Arthur’s Court
     - A Tramp Abroad
     - Chapters from Autobiography
     - Following the Equator
     - Huckleberry Finn
     - Innocents Abroad
     - Life on the Mississippi
     - Prince and Pauper
     - The Gilded Age
     - Tom Sawyer
   - Most bars are blue-purple (high), except:
     - “Huckleberry Finn”: distinctly orange-red, indicating a significantly lower value compared to other works.
     - “Tom Sawyer”: very light beige/white, also indicating low value, though less extreme than Huckleberry Finn.
   - “Following the Equator” and “Innocents Abroad” have large blue bars, suggesting high values.
   - “Life on the Mississippi” and “The Gilded Age” show mixed patterns with some lighter regions, but overall remain in the blue range.

**Key Observations:**
- Jack London’s works uniformly exhibit high values across the board.
- Mark Twain’s works mostly align with London’s high-value profile, except for “Huckleberry Finn” and “Tom Sawyer”, which stand out as outliers with low values.
- The visualization does not specify what metric is being measured — this limits interpretability without additional context from the source document.
- Bar sizes vary, possibly reflecting the number of chapters, words, or data points per work, but this is not explicitly stated.

**Technical Relevance:**
This visualization likely originates from a computational linguistics, digital humanities, or text analytics study comparing stylistic, thematic, or structural properties across classic American literature. The use of color gradients suggests an emphasis on relative magnitude rather than absolute values, making it suitable for comparative analysis across heterogeneous datasets (e.g., different book lengths).

**Limitations:**
- Lack of axis labels or unit definitions prevents quantitative interpretation.
- No statistical measures (mean, std dev, confidence intervals) are presented.
- The meaning of “high” vs “low” is context-dependent and must be inferred from the source material.

In summary, this heatmap-style bar chart visually contrasts textual or structural properties across 16 literary works by Jack London and Mark Twain, highlighting uniformity in London’s corpus and notable deviations in two of Twain’s most famous novels.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000002_9ba546f622decb0553f1a84efd58b2699b52c67457a8bc94bdb56797c41821ad.png)

[Figure Type]: Data Visualization (Heatmap-style bar chart)

This figure is a data visualization composed of multiple horizontal heatmaps, each representing a different literary work by Jack London or Mark Twain. The visualizations are arranged in rows and columns, with each heatmap corresponding to a specific book title. The color scale on the right side of the image ranges from "low" (red) to "high" (blue), indicating the intensity or frequency of a particular metric across the text of each book.

### Detailed Explanation:

1. **Title and Subtitle:**
   - The figure does not have an explicit title or subtitle. However, it is organized into sections based on the author: "Jack_London" and "Mark_Twain."

2. **Legend Categories:**
   - The legend is represented by a vertical color bar on the right side of the image, ranging from "low" (red) to "high" (blue). This suggests that the color intensity in each heatmap corresponds to the value of a specific metric, such as word frequency, sentiment score, or another quantitative measure.

3. **Axis Labels and Units:**
   - There are no explicit axis labels or units provided in the figure. The x-axis represents different books, while the y-axis likely represents the progression of the text (e.g., chapters or sections).

4. **Numerical Values and Trends:**
   - The exact numerical values are not provided, but the color intensity in each heatmap gives a qualitative indication of the metric's distribution. For example:
     - "Call_of_the_Wild" and "Children_Forest" by Jack London show predominantly red and orange colors, indicating lower values.
     - "Sea_Wolf" and "Son_of_Wolf" by Jack London show a mix of red and blue, suggesting a range of values.
     - "A_Connected_Yankee" and "A_Tramp_Abroad" by Mark Twain show predominantly blue colors, indicating higher values.
     - "Following_the_Equator" and "Innards_Abroad" by Mark Twain also show a mix of blue and white, suggesting varying values.

5. **Primary Quantitative Trends:**
   - The heatmaps reveal patterns in the distribution of the metric across different books. For instance, some books have more consistent high values (blue), while others have more variability (mix of colors).

### Key Takeaways:
- The figure provides a visual representation of a quantitative metric across various literary works by Jack London and Mark Twain.
- The color scale helps in understanding the relative intensity or frequency of the metric within each book.
- The arrangement of the heatmaps allows for easy comparison between different books and authors.

This visualization is useful for identifying trends and patterns in the data, such as which books have higher or lower values of the metric, and how these values are distributed throughout the text.

(c) Average sentence length

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000003_9354253d63dba0559487f32fe9515a11d526b06d4f4971182db566716ee49aa3.png)

[Figure Type]: Data Visualization (Heatmap-style bar chart)

This figure is a comparative data visualization that displays the relative lengths of various literary works by two authors: Jack London and Mark Twain. Each rectangular block represents a specific book, with its horizontal dimension proportional to the length of the work (in pages or words — unit not specified but implied by “long” to “short” scale). The vertical color gradient on the right side serves as a legend: blue indicates shorter works, white represents medium-length works, and red/orange indicates longer works.

The visualization is organized into four rows:

Row 1 — Jack London:
- Call of the Wild
- Children of Frost
- Iron Heel
- Jerry of the Islands
- Sea Wolf
- Son of Wolf

Row 2 — Mark Twain:
- A Connecticut Yankee
- A Tramp Abroad
- Charles from Autobiography (likely “Autobiography of Mark Twain”)

Row 3 — Mark Twain (continued):
- Following the Equator
- HuckMberry Finn (likely “Huckleberry Finn”)
- Innocents Abroad

Row 4 — Mark Twain (continued):
- Life on the Mississippi
- Pudd’nhead Wilson
- The Gilded Age
- Tom Sawyer

Key observations:
- Jack London’s works are generally shorter, mostly falling in the blue-to-white range, except for “Iron Heel,” which extends into the orange/red zone, indicating it is among his longest works.
- Mark Twain’s works show greater variation in length. “The Gilded Age” and “Tom Sawyer” are notably long (orange/red), while “Life on the Mississippi” and “Innocents Abroad” are medium-long (blue-white transition). “Pudd’nhead Wilson” is relatively short (white/blue).
- The longest single work shown is “The Gilded Age” by Mark Twain, extending nearly the full width of its row.
- “Iron Heel” by Jack London is the only non-Twain work to reach the red/orange end of the scale, suggesting it is significantly longer than most of his other listed works.

No numerical values, confidence intervals, or axis units are provided — the visualization is purely ordinal and comparative based on relative length.

Takeaway: This heatmap-style chart effectively communicates the relative scale of literary output between two authors, highlighting that while Jack London’s works are predominantly concise, Mark Twain produced a wider range of lengths, including several substantial novels and nonfiction works.

(b) Function words (Second Dimension after PCA)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000004_305b294211ad7868c71d3dccbc3dfdd01171e8cc5b24f5380b0dc7cdcfca0bbb.png)

[Figure Type]: Data Visualization (Heatmap-style bar chart representing textual similarity or representation scores across literary works)

This figure is a data visualization composed of multiple horizontal heatmaps, each corresponding to a specific author and their literary works. The visual structure resembles a stacked bar chart where each “bar” is segmented into color-coded regions indicating levels of representation or similarity — likely derived from text embedding analysis, topic modeling, or semantic clustering.

---

**Structure and Layout:**

The visualization is organized into three main author sections:

1. **Jack_London** (top row): Contains six works:
   - Call of the Wild
   - Children of the Frost
   - Iron Heel
   - Jimmy of the Islands
   - Sea Wolf
   - Son of Wolf

2. **Mark_Twain** (middle two rows): Contains seven works:
   - A Connecticut Yankee
   - A Tramp Abroad
   - Chapters from Autobiography
   - Following the Equator
   - Huckleberry Finn
   - Innocents Abroad
   - Life on the Mississippi
   - Prince and Pauper
   - The Gilded Age
   - Tom Sawyer

*(Note: “Prince and Pauper”, “The Gilded Age”, and “Tom Sawyer” are listed under Mark Twain but may be misattributed; however, we report as shown.)*

Each work is represented by a horizontal rectangular block divided into colored segments. The colors range from blue (left side) to red/orange (right side), with white/light beige in between.

---

**Legend and Color Scale:**

On the far right edge of the figure, a vertical color bar serves as the legend:

- **Top (blue)**: Labeled “much rep.” → likely meaning “much representation” or “high similarity/alignment”
- **Bottom (red/orange)**: Labeled “less rep.” → likely meaning “low representation” or “low similarity/alignment”
- **Middle (white/beige)**: Intermediate values

This suggests that each colored segment within a work’s bar represents a quantitative score — possibly the degree to which that work aligns with a latent theme, topic, or vector in a high-dimensional space (e.g., from NLP models like BERT or LDA topics).

---

**Visual Patterns and Interpretations:**

- **Jack_London works**: Generally show more blue tones (higher “rep.”) except for “Iron Heel” and “Sea Wolf”, which have significant orange/red segments. “Son of Wolf” is predominantly blue.
  
- **Mark_Twain works**: Most exhibit strong orange/red dominance (“less rep.”), especially “Life on the Mississippi”, “The Gilded Age”, and “Tom Sawyer”. “Huckleberry Finn” and “Following the Equator” show mixed patterns with notable blue segments. “A Connecticut Yankee” and “A Tramp Abroad” are mostly orange with thin white/blue streaks.

- **Segmentation within bars**: Each bar appears to be divided into 3–5 segments, suggesting comparison across multiple dimensions or clusters. For example, “Huckleberry Finn” has a large blue segment on the left, then white, then orange — implying variation in representation across different aspects of the work.

---

**Technical Relevance:**

This visualization likely originates from computational literary analysis — perhaps using:

- Word embeddings (e.g., Word2Vec, GloVe)
- Topic modeling (LDA, NMF)
- Semantic similarity metrics against a reference corpus or set of themes
- Clustering of textual features per work

The “rep.” label may stand for “representation” in a latent space, or “relevance” to a target concept (e.g., adventure, social critique, humor). The asymmetry in color distribution between authors suggests distinct thematic profiles: Jack London’s works lean toward higher representation (blue) except for dystopian/industrial titles, while Mark Twain’s works cluster around lower representation (orange/red), possibly reflecting satire, realism, or regionalism.

---

**Key Takeaways:**

- The figure enables comparative analysis of thematic or semantic alignment across literary works by two authors.
- Color intensity and position indicate relative magnitude of a measured variable (likely similarity or representation score).
- No numerical axes are provided — interpretation relies on qualitative color mapping.
- The visualization supports hypothesis generation about authorial style, genre, or underlying textual structure via machine learning methods.

---

**Final Note:**

While the exact methodology is not stated, the visual encoding strongly implies a dimensionality-reduced representation of textual data, where each colored segment corresponds to a feature or cluster score. The absence of units or scales means this should be interpreted comparatively within the figure rather than absolutely.

[Figure Type]: Data Visualization (Heatmap-style bar chart representing textual similarity or representation scores across literary works)

(e) Hapax Legomena

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000005_76ea5f4116b144c8f7f04b273eed15b743c337c73fc81025ce9e19dee1ce9977.png)

[Figure Type]: Data Visualization (Heatmap-style word frequency or term density map)

This figure is a structured data visualization composed of multiple rectangular heatmaps, each representing a literary work by two authors: Jack London and Mark Twain. Each heatmap corresponds to a specific book or chapter, with color gradients indicating the relative frequency or density of certain terms — likely related to a specific thematic or lexical category (e.g., “many” vs. “few”, as indicated by the vertical color bar on the right).

The vertical color bar on the far right serves as a legend:
- Top (blue/purple): labeled “many” → indicates high frequency/density of the target term(s)
- Bottom (orange/red): labeled “few” → indicates low frequency/density

Each heatmap is labeled with the author’s name and the title of the work. The titles are written in snake_case format (e.g., “Call_of_the_Wild”, “Huckleberry_Finn”).

Author Groupings:
- Jack London (top row):
  - Call_of_the_Wild
  - Children_First
  - Iron_Heel
  - Jerry_of_the_Blinds
  - Sea_Wolf
  - Son_of_Wolf

- Mark Twain (remaining rows):
  - A_Connected_Yankee
  - A_Tramp_Abroad
  - Chapters_from_autobio
  - Following_the_Equator
  - Huckleberry_Finn
  - Innocents_Abroad
  - Life_on_the_Mississippi
  - Prince_and_Pauper
  - The_Gilded_Age
  - Tom_Sawyer

Key Observations:
- “Huckleberry_Finn” shows the most intense red/orange coloring, indicating the lowest frequency of the target term(s) among all works shown.
- “Sea_Wolf” and “Iron_Heel” show mixed patterns with both blue and orange regions, suggesting variable term density across sections.
- “Tom_Sawyer” and “Life_on_the_Mississippi” exhibit predominantly blue tones, implying higher term frequency.
- “Innocents_Abroad” and “Following_the_Equator” are largely blue, consistent with high term presence.
- “A_Connected_Yankee” and “A_Tramp_Abroa” display uniform light blue/white, suggesting moderate-to-high but evenly distributed term occurrence.

Technical Interpretation:
This visualization likely results from a corpus linguistics analysis — possibly using tools like Python’s NLTK, spaCy, or R’s tidytext — to extract and visualize the distribution of a specific word or phrase across different texts. The pixelated nature suggests it may be a downsampled or aggregated representation (e.g., per-chapter or per-section averages), rather than raw token counts.

No axis labels or units are present beyond the “many/few” legend, so quantitative values cannot be extracted numerically. However, the visual contrast allows qualitative comparison of term prevalence across works.

Takeaways:
- “Huckleberry_Finn” is an outlier with minimal occurrence of the target term.
- Jack London’s works generally show more variation in term density than Mark Twain’s, which tend toward higher overall frequency (more blue).
- The visualization enables rapid comparative analysis of lexical patterns across canonical American literature.

Note: Without knowing the exact term being visualized, interpretations remain descriptive and relative. If this were part of a larger study, the term might relate to themes such as “freedom,” “nature,” “adventure,” or “civilization,” depending on the research question.

(d) Simpson's Index

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000006_26692f956c333eb080018ab2a9317ed0ff9adadf6f7310b7bd2658411b170a2e.png)

[Figure Type]: Data Visualization (Heatmap Grid)

This figure is a structured data visualization composed of multiple small heatmaps arranged in a grid, each representing a different literary work by two authors: Jack London and Mark Twain. The visualizations are pixelated, low-resolution heatmaps where color intensity corresponds to word frequency or occurrence density within each text.

**Structure and Layout:**
- The figure is divided into two main sections by author:
  - Top section: Works by Jack London (6 titles)
  - Bottom section: Works by Mark Twain (10 titles)
- Each heatmap is labeled with the title of the corresponding book.
- A vertical color bar on the right side serves as a legend, ranging from “few” (orange-red) at the bottom to “many” (blue-purple) at the top, indicating relative frequency of a specific term or feature across the texts.

**Author Sections:**

*Jack London:*
1. Call of the Wild
2. Children of the Frost
3. Iron Heel
4. The Sea-Wolf
5. The Son of the Wolf
6. The Star Rover (implied; label partially obscured but consistent with known works)

*Mark Twain:*
1. A Connecticut Yankee in King Arthur’s Court
2. A Tramp Abroad
3. Chapters from Autobiography
4. Following the Equator
5. Huckleberry Finn
6. Innocents Abroad
7. Life on the Mississippi
8. Prince and Pauper
9. The Gilded Age
10. Tom Sawyer

**Color Scale Interpretation:**
- Blue/Purple tones → High frequency (“many”)
- Orange/Red tones → Low frequency (“few”)
- White/Beige → Intermediate or neutral frequency

**Observations and Trends:**
- Each heatmap displays spatial variation in color intensity, suggesting that the underlying metric (e.g., word frequency) varies across segments of the text (possibly chapters, paragraphs, or word positions).
- Some heatmaps show strong horizontal banding (e.g., “The Sea-Wolf”, “Innocents Abroad”), which may indicate recurring thematic or lexical patterns over large portions of the text.
- Others display more scattered or localized hotspots (e.g., “Call of the Wild”, “Tom Sawyer”), suggesting concentrated usage of the target term in specific sections.
- No quantitative axes or numerical values are provided — the visualization is purely comparative and qualitative, relying on color intensity for interpretation.

**Technical Relevance:**
This visualization likely originates from a natural language processing (NLP) or digital humanities project analyzing lexical distribution across classic American literature. It enables rapid visual comparison of how frequently a particular word or concept appears across different works, potentially revealing stylistic differences, thematic emphasis, or authorial voice.

**Key Takeaways:**
- The figure allows side-by-side comparison of lexical patterns across 16 literary works.
- Color-coded heatmaps provide an intuitive, non-numerical representation of frequency variation.
- Author-specific grouping facilitates analysis of individual writing styles or thematic consistency.
- The absence of scale or units limits precise quantification but supports exploratory data analysis and pattern recognition.

No mathematical operations, directional flows, or system architecture elements are present — this is purely a comparative heatmap grid for textual feature analysis.

(f) Hapax Dislegomena

Figure 2: Fingerprints of books of Mark Twain and Jack London. Different measures for authorship attribution are tested. If a measure is able to discriminate between the two authors, the visualizations of the books that are written by the same author will equal each other more than the visualizations of books written by different authors. It can easily be seen that this is not true for every measure (e.g. Hapax Dislegomena). Furthermore, it is interesting to observe that the book Huckleberry Finn sticks out in a number of measures as if it is not written by Mark Twain.

This results in a soft blending of the values instead of hard cuts and therefore enables the user to easily follow the development of the values across the text.

As visual representation of the results we depict each text block as a colored square and line them up from left to right and top to bottom. Although very simple this is an effective visualization since the order of the text blocks is very important and the alignment corresponds to the standard reading direction. We also experimented with other shapes such as rounded rectangles, squares with beveled borders and circles. However, it turned out that the perception of a trend is easiest when displayed on a closed area with no borders visible. For the comparison of discrete values the other shapes are more useful. If a hierarchy has been defined on the text (made up of chapters, pages of the book, paragraphs, etc. ), the pixels are visually grouped according to that hierarchy. Thereby, the structure of the text can be visually perceived and patterns that discern one passage of the other become obvious.

Since function word analysis is known as one of the most successful methods for discriminating the texts of different authors, we started our analysis with this measure. We took a list of 52 function words that was also used in [5]. For each text block, a feature vector was calculated by counting the frequency of each of the function words, resulting in a 52-dimensional feature vector. We then applied principal component analysis (PCA) to the feature vectors to linearly transform the data to a new coordinate system in which the first dimension accounts for the largest variance, the second dimension for the second largest variance and so on. Figure 2(a) shows the values of the first dimension. We use a bipolar, interactively adjustable colormap to map the values to color. If a measure is able to discriminate the two authors, the books of one author will be mainly in blue and the books of the other one will be mainly in red. It is obvious that this is not the case here. What sticks out immediately is Mark Twains The Adventures of Huckleberry Finn. This novel seems to differ more from all the other writings of Mark Twain than the writings of the two authors differ from each other. If we visualize the second dimension of the transformed function word vectors we can see that the books of the two authors now separate from each other (figure 2(b)) - again with the exception of Huckleberry Finn (and this time also the book The Adventures of Tom Sawyer) which we would rather attribute to London than to Twain if its authorship was unknown. To analyze the strange behavior of Huckleberry Finn, we tested other variables such as Sentence length, Simpson's Index, the Hapax Legomena measure of Honor´e, and the Hapax Dislegoma ratio (see section 2.2 for an introduction of the variables). Figures 2(c) - 2(f) show the visualizations for the different measures. In fig. 2(e) Huckleberry Finn again clearly stands apart. The Simpson's Index shown in fig. 2(d) would again mislead us to attribute the book to Jack London, whereas in 2(c) it nicely fits to all the other books of Mark Twain. Finally, the Hapax Dislegoma shown in 2(f) seems to have no discriminative power and is therefore not useful for the analysis. Taking all analysis measures into account, it is clear that there is something special about Mark Twain's The Adventures of Huckleberry Finn. The reasons for the exceptional behaviour cannot be answered by our analysis. The potential explanations range from language particularities such as the southern accent of the novel which may irritate some of the measures over the editing of the text in Project Gutenberg to the surprising speculation that a ghost writer was involved in the creating of the novel.

On the more general side, the figures show that not every variable is able to discriminate between the books of Mark Twain and those of Jack London, and this is also true if the novel Huckleberry Finn is excluded from the study. In fig. 2(f) (Hapax Dislegomena), we do not see much of a difference between the texts at all. The statement of Sichel that the proportion of Hapax Dislegomena in a text is specific for an author [8] cannot be verified, at least for these two authors. Instead, the sentence length measure (see fig. 2(c)) allows a very nice discrimination between the two authors. Mark Twain's books in average have longer sentences than Jack London's books. Only one novel per writer, namely Jerry of the Islands of Jack London and The Adventures of Tom Sawyer of Mark Twain break ranks and may be attributed to the other author. The second PCA dimension of the function word vector (fig. 2(b)) and the Simpson's Index (fig. 2(d)) also provide very nice results. Based on the Simpson's Index, we can observe a trend to a higher vocabulary richness (less repetition) in the writings of Mark Twain than in the books of Jack London.

## 4 DETAIL ANALYSIS OF LITERATURE FINGERPRINTS

The task of authorship attribution is an interesting application of our visual literature fingerprint. To reveal their full power, in this section we will look at the visual fingerprints in more detail.

Figure 3: The figure shows the fingerprints of two novels that almost have the same average sentence length. In the detailed view, the different structure of the two novels is revealed. The inhomogeneity of the travelogue Following the Equator can be explained with the alternation of dialogs, narrative parts and quoted documents.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000007_774ad057881218f9e6bce27477ebbe6849770f8a21af2f29931ef6533671f73a.png)

[Figure Type]: Data Visualization (Heatmap-style bar chart with categorical annotations)

This figure presents a comparative visualization of text length distributions across different types of written content, using a pixelated heatmap-style bar chart format. The vertical axis represents distinct textual categories or genres, while the horizontal axis (implied) corresponds to text length, scaled from “short” (red/orange) to “long” (blue/purple), as indicated by the color bar on the right.

The color bar legend explicitly defines:
- Red/orange tones → “short”
- White/neutral tones → intermediate length
- Blue/purple tones → “long”

Two main horizontal bars are shown:

1. Top bar labeled “Following_the_Equator” — This appears to represent a single work or corpus. It contains multiple horizontal sub-bands, each annotated with a label pointing to specific segments:
   - “dialog” → points to a reddish-orange segment on the left side of the top bar, indicating relatively short text.
   - “scientific report of a naturalist” → points to a deep blue segment near the right end of the top bar, indicating long text.
   - “dialog + report of a murder” → points to a mixed segment in the middle-right, showing both red (short) and blue (long) components, suggesting composite content with varying lengths.
   - “historical report of the black death + official report of a trial” → points to a lower segment within the same bar, also showing mixed red and blue, again indicating heterogeneous text lengths.

2. Bottom bar labeled “Jerry of the Islands” — This is shorter overall and consists of fewer sub-bands. It shows:
   - Predominantly beige/tan (intermediate length) segments.
   - A small blue segment near the bottom, indicating some long text.
   - No explicit labels pointing to this bar, but its structure suggests it may be a comparison case or a different corpus with less variation in text length.

Key observations:
- The top bar (“Following_the_Equator”) exhibits greater diversity in text length distribution compared to the bottom bar (“Jerry of the Islands”).
- Annotations indicate that certain content types (e.g., scientific reports, historical reports) tend to be longer (blue), while dialogues are shorter (red).
- Composite entries (e.g., “dialog + report of a murder”) show multimodal length distributions, reflecting their hybrid nature.
- The visualization likely serves to illustrate how different genres or narrative components contribute to overall text length profiles within literary or documentary works.

No numerical values, confidence intervals, or quantitative metrics are provided — the figure is qualitative and categorical, relying on color-coded length estimation rather than precise measurement.

Takeaway: This figure visually maps textual composition by genre/component against text length, enabling rapid assessment of structural heterogeneity across works. It supports analysis of narrative or documentary structure through color-coded length profiling.

## 4.1 Detail analysis of two novels

In this subsection, we will analyze two books, whose average sentence length is about the same. The images in Figure 3 show the result of splitting the text into overlapping text blocks of 10,000 words each (with an overlap of 9,000 words) and calculating the average sentence length block-wise. The visual fingerprints reveal that the structure of the two books is totally different despite their identical overall average values. While the average sentence length in Jerry of the Islands of Jack London does not differ much across the novel (and thus the total average value would be meaningful), there are significant variations in Following the Equator of Mark Twain. Following the Equator is a non-fiction travelogue that Mark Twain wrote as an account of his tour of the British Empire in 1895. In fig. 3, some passages stick out as they are in dark blue respectively dark red. Taking a closer look at the text reveals the reasons: The long stripe in dark blue in the first line, for example, represents a passage, in which Mark Twain quotes the scientific text of a naturalist with rather complex and long sentences. On the other hand, in the dark red passages in the second and third line Mark Twain noted some conversations that he had during his travel with the short sentences of spoken language. The second dialog is directly followed by the quotation of a written report about a murder. One would rather expect such a report as being characterized by long sentences. This is probably why Twain himself utters his surprise about the text in his book. He says:

"It is a remarkable paper. For brevity, succinctness, and concentration, it is perhaps without its peer in the literature of murder. There are no waste words in it; there is no obtrusion of matter not pertinent to the occasion, nor any departure from the dispassionate tone proper to a formal business statement." [13]

The dark blue area in the forth line is due to a historical report of the black death and an official report of the trail.

## 4.2 Detail analysis of the bible

In a second study, we analyzed the visual fingerprint of the bible. In this case, we used the existing hierarchy of the text to define the blocks. While every text has an inherent syntactical hierarchy consisting of words and sentences, most texts also have a hierarchy given by the author of the text consisting of chapters, sections, subsections, and paragraphs. In the case of the bible, in addition there is a segmentation into verses. These man-made split points take the discourse structure of the text into account and therefore provide valuable information for the analysis.

Figure 5: Visual Fingerprint of the Bible. More detailed view on the bible in which each pixel represents a single verse and verses are grouped to chapters. Color is again mapped to verse length. The detailed view reveals some interesting patterns that are camouflaged in the averaged version of fig. 4.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000008_c3370cd0c91d93b423d7391145f477672b6f5990b7d7e918ed400b244b612bf7.png)

[Figure Type]: Data Visualization (Heatmap of Biblical Textual Features)

This figure is a large-scale heatmap visualization representing textual or linguistic features across the books of the Bible, arranged in canonical order from Genesis (Gen) at the top-left to Revelation (Rev) at the bottom-right. The vertical axis lists abbreviated book titles (e.g., Gen, Lev, Num, Deut, Josh, Ruth, 1Sam, 2Sam, 1Kgs, 2Kgs, 1Chr, 2Chr, Ezra, Neh, Esth, Job, Ps, Prov, Eccl, Song, Isa, Jer, Lam, Ezr, Dan, Hos, Joel, Amos, Obad, Mic, Nah, Hab, Zeph, Hag, Zech, Mal, Matt, Mark, Luke, John, Acts, Rom, 1Cor, 2Cor, Gal, Eph, Phil, Col, 1Thess, 2Thess, 1Tim, 2Tim, Titus, Phlm, Heb, Jas, 1Pet, 2Pet, 1John, 2John, 3John, Jude, Rev). Each row corresponds to one book, and within each row, individual cells represent chapters or verses (depending on granularity not explicitly labeled but implied by cell count per book).

The color scale, indicated by the vertical bar on the right labeled “long” (top, blue/purple) to “short” (bottom, orange/red), suggests that the heatmap encodes a quantitative measure related to text length — likely average sentence length, word count per verse, or some other metric where “long” = higher value and “short” = lower value. Blue/purple indicates longer textual units; orange/red indicates shorter ones.

Three specific regions are highlighted with arrows pointing to zoomed-in insets:

1. **Job 16-26**: A horizontal strip showing 11 contiguous cells (chapters 16 through 26 of the Book of Job). These cells are predominantly orange-red, indicating relatively short textual units compared to surrounding areas. This may reflect Job’s poetic, concise dialogue structure in these chapters.

2. **Neh 10**: A single cell (chapter 10 of Nehemiah) shown as a vertical rectangle with a gradient from red (top) to blue (bottom), suggesting variation within the chapter — perhaps increasing length toward the end or vice versa depending on orientation. Given the arrow points to the bottom of the inset, and the color bar shows “short” at bottom, this might indicate increasing length downward — but without explicit axis labeling, this remains interpretive.

3. **Num 7**: A grid-like pattern of alternating orange and light-blue cells, representing chapter 7 of Numbers. The checkerboard appearance suggests high variability in textual length across verses or sections within this chapter — possibly reflecting the repetitive genealogical or offering lists typical in Numbers.

Key takeaways:
- The visualization enables comparative analysis of textual density or length across the entire Bible.
- Highlighted regions demonstrate how specific books or chapters deviate from the norm: Job 16–26 is consistently short; Neh 10 shows internal variation; Num 7 exhibits oscillating patterns.
- The use of canonical ordering allows scholars to observe macro-trends (e.g., Psalms and Proverbs showing more uniformity, while historical books like Kings or Chronicles show greater variability).
- No explicit units are provided for the “long/short” scale, so absolute values cannot be reported — only relative comparisons are possible.
- The visualization does not specify what textual feature is being measured (sentence length, clause density, vocabulary richness, etc.), limiting precise interpretation beyond the visual gradient.

This type of visualization is useful in digital humanities, biblical studies, and computational linguistics for identifying stylistic patterns, authorship hypotheses, or textual anomalies across canonical literature.

Figure 6: The visualization of this paper helped to find the longest sentences and improve the readability by modifying them appropriately.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000009_f956de013de7630c7b2a528c3b130c912a786b949a8a3a6783a483a637605975.png)

[Figure Type]: Data Visualization (Heatmap-style grid representation of text length distribution across document sections)

This figure presents a visual encoding of the relative lengths of textual segments within five distinct sections of a document: Abstract, Introduction, Basics from literature science, Authorship Attribution, Local Analysis of literature fingerprints, and Conclusion. Each section is represented by a rectangular grid of colored squares, where each square corresponds to a unit of text (likely a sentence or paragraph), and color indicates the length of that unit according to a vertical color bar on the right.

Color Scale (Legend):
- The vertical color bar on the right maps text length to color:
  - Green → short
  - Yellow → medium-short
  - Blue → medium-long
  - Purple → long
  - Red/Brown → very long (extreme outliers in length)
- The scale is labeled “short” at the bottom (green) and “long” at the top (purple/red).

Section-by-Section Breakdown:

1. Abstract:
   - 2x3 grid (6 cells total).
   - All cells are green or light green → all text units are short.
   - No variation in length; uniformly concise.

2. 1 Introduction:
   - Irregular grid (approximately 4 rows x 6 columns, with missing bottom-right cells).
   - Mix of green, blue, and one purple cell.
   - One dark purple cell near center-right → one unusually long text unit.
   - Overall moderate length variation.

3. 2 Basics from literature science:
   - Two separate grids side-by-side (left: ~4x5; right: ~4x12).
   - Left grid: mostly green/blue, one purple at bottom-right.
   - Right grid: highly varied — includes green, yellow, blue, purple, and two brown/red cells (one near left-center, one near right-center).
   - Highest diversity in text length among all sections; contains longest units (brown/red).

4. 3 Authorship Attribution:
   - Two separate grids (left: ~4x4; right: ~4x10).
   - Left grid: mix of blue, green, yellow, one purple.
   - Right grid: high variability — green, yellow, blue, purple, and two red/brown cells (one near center, one near bottom-right).
   - Similar to Section 2 in having extreme-length outliers (red/brown), suggesting complex or verbose passages.

5. 4 Local Analysis of literature fingerprints:
   - Two separate grids (left: ~4x4; right: ~4x8).
   - Left grid: mostly green, with one purple block (2x2) and one yellow cell.
   - Right grid: predominantly green/yellow, with some blue and one yellow cluster.
   - Generally shorter text units overall; fewer extremes than Sections 2 and 3.

6. 5 Conclusion:
   - Small irregular grid (~3x3, missing bottom-right).
   - Mostly green, one blue cell.
   - Uniformly short text units; most concise section after Abstract.

Quantitative Observations:
- Total number of cells per section varies significantly:
  - Abstract: 6
  - Introduction: ~20
  - Basics: ~30 (left) + ~48 (right) = ~78
  - Authorship: ~16 (left) + ~38 (right) = ~54
  - Local Analysis: ~16 (left) + ~32 (right) = ~48
  - Conclusion: ~5
- Longest text units (red/brown) appear only in Sections 2 and 3, indicating those sections contain the most verbose or complex passages.
- Shortest text units (green) dominate Abstract, Conclusion, and parts of Local Analysis.
- Section 2 (Basics) has the highest count of cells and greatest color diversity, suggesting it is both the largest and most heterogeneous in text length.

Key Takeaways:
- Text length varies dramatically across sections, with “Basics from literature science” and “Authorship Attribution” containing the longest and most varied textual units.
- “Abstract” and “Conclusion” are structurally minimal and stylistically concise.
- The visualization effectively encodes both volume (grid size) and complexity (color distribution) of textual content per section.
- No numerical values are provided — this is a qualitative, relative-length heatmap without absolute metrics.

No axis labels or units are present — the visualization relies entirely on color-coded relative length and grid topology to convey information.

Figure 4: Visual Fingerprint of the Bible. Each pixel represents one chapter of the bible and color is mapped to the average verse length. Interesting characteristics such as the generally shorther verses of the poetry books, the inhomogeneity of the 1. Book of Chronicles or the difference between the Old Testament and the New Testament can be perceived.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000010_ebf9653ae64c0a3cef2e01594cea67aecd92793195963f6025d77918bf94a39c.png)

[Figure Type]: Data Visualization (Heatmap-style bar chart)

This figure is a data visualization that maps the relative length of each book in the King James Version 2000 (KJV 2000) Bible, represented as pixelated horizontal bars. The vertical axis lists the books of the Bible in canonical order, grouped by testament (Old Testament and New Testament). The horizontal dimension represents textual length, with a color-coded legend on the right side indicating scale: blue corresponds to “long” (greater length), and orange/brown corresponds to “short” (lesser length).

Each book is labeled with its standard abbreviation (e.g., Gen, Exod, Lev, Num for Old Testament; Rom, 1Cor, 2Cor for New Testament). The bars are composed of discrete pixels, suggesting this visualization may be derived from a digital image or algorithmic rendering where text length is encoded via pixel count or area.

Key quantitative observations:
- The longest books (darkest blue) include Psalms (Ps), Isaiah (Isa), Jeremiah (Jer), and Ezekiel (Ezra — though labeled “Ezra” here, it appears under “Ezra” label but visually grouped near Nehemiah; note: “Ezra” and “Neh” are separate labels).
- The shortest books (orange/brown) include Obadiah (Obad), Jonah (Jonah), Micah (Mic), Nahum (Nah), Habakkuk (Hab), Zephaniah (Zeph), Haggai (Hag), Zechariah (Zech), Malachi (Mal), James (Jas), 1 Peter (1Pet), 2 Peter (2Pet), 1 John (1John), 2 John (2John), 3 John (3John), Jude (Jude), and Revelation (Rev — though Rev is shown as blue, contradicting its typical shortness; likely an error or special encoding).
- Notable anomalies:
  - “Rev” (Revelation) is rendered in blue, suggesting it is classified as long — which contradicts its actual word count (~7,300 words) compared to Psalms (~40,000 words). This may indicate a labeling or encoding error.
  - “3John” and “Jude” are extremely short, appearing as single or double pixels.
  - “Job” and “Proverbs” (Prov) are rendered in orange/brown, suggesting they are considered short — which is inaccurate given their actual lengths (Job ~23,000 words; Proverbs ~14,000 words). This suggests the coloring may not strictly reflect absolute length but perhaps some other metric (e.g., average sentence length, vocabulary diversity, or stylistic density).
  - “Song” (Song of Solomon) is very short (single pixel), consistent with its actual brevity (~1,500 words).
  - “Matt” (Matthew) and “Mark” are medium-length (light beige), consistent with their actual sizes (~10,000 and ~6,000 words respectively).

The visualization does not provide exact numerical values, confidence intervals, or units beyond the qualitative “long/short” scale. It serves as a comparative, qualitative representation of textual length across the KJV 2000 canon, possibly intended for quick visual assessment rather than precise measurement.

Technical relevance: This type of visualization can aid in comparative textual analysis, highlighting outliers (e.g., Psalms as exceptionally long, Revelation as anomalously long if colored blue), and may be used in linguistic or literary studies to explore structural properties of biblical texts. However, without explicit scaling or unit definitions, its quantitative utility is limited.

Final note: The label “King James Version 2000” refers to a modern revision of the KJV, not the original 1611 edition, which may affect word counts slightly but not dramatically enough to explain major discrepancies like Rev being blue.

[Figure Type]: Data Visualization (Heatmap-style bar chart)

This figure is a data visualization that maps the relative length of each book in the King James Version 2000 (KJV 2000) Bible, represented as pixelated horizontal bars. The vertical axis lists the books of the Bible in canonical order, grouped by testament (Old Testament and New Testament). The horizontal dimension represents textual length, with a color-coded legend on the right side indicating scale: blue corresponds to “long” (greater length), and orange/brown corresponds to “short” (lesser length).

Each book is labeled with its standard abbreviation (e.g., Gen, Exod, Lev, Num for Old Testament; Rom, 1Cor, 2Cor for New Testament). The bars are composed of discrete pixels, suggesting this visualization may be derived from a digital image or

In figure 4, each pixel represents one chapter of the bible and the chapters are grouped to books. The color is mapped to the average verse length of the chapters. Using this measure, the books of poetry, also called the books of wisdom Job, Psalms, and Proverbs, immediately stick out as the average verse length in those books is constantly shorter than in most other books. Secondly, we can clearly see the split into Old and New Testament. The average verse length of books in the New Testament is in general significantly shorter than the average verse length of the books in the Old Testament. There is one clearly visible exception to this rule, namely the book of Revelations. The fingerprint of the book of 1. Chronicles reveals that this book is very inhomogeneous with respect to the average verse length. The reason is that the book contains different types of text, namely genealogical trees, precise instructions of how to build the temple, and narrative passages. In the fingerprint, not only whole books with interesting characteristics stick out; there are also some chapters that are quite different than the rest of the book they are in. This is true, for example, for the second chapter in the book of Ezra that lists the people that come back from exile which results in a chapter with extraordinary short verses.

Drilling down to the next level (from chapter to verse level), we can discern details that were camouflaged before. In figure 5, each pixel represents a single verse. The verses are grouped into chapters and the chapters are grouped into books. Again, verse length is mapped to color. In the detailed view, we may be able to get additional new insights. Note, for example, that a lot of chapters in Job start with a short verse. In the book of Job, Job and his friends take turns at giving long monologues. As the chapter borders were drawn in between two speeches most of the chapters start with a short verse like "Then Job / Bildad / Zophar / Eliphaz answered and said". Another interesting observation is the clear division of Nehemiah 10 into two parts. The first one, the one with the short verses, consists of a list of persons that signed a treaty whereas the second part is a historical report. In the coarse representation of fig. 4, we were not able to discern that because the average value of the whole chapter is not much different from other chapters. Another interesting observation is the regular pattern of Numbers 7, which appears odd. Looking into the text, we find reports how each tribe offers its dedication for the tabernacle. Since the offerings of the tribes were all similar, almost the same text is used for every tribe and therefore the text is repeated twelve times.

## 4.3 Analysis of this paper

Since our visual fingerprinting can be applied to any text, we also applied it to a first draft of this paper. Figure 6 shows a visualization of the sentence length of this paper on a sentence-by-sentence level. While it was thought to be a fun experiment at first, the visualization proved to be useful to improve the paper. We used the visualization, for example, to find the extraordinary long sentences and rechecked them for readability. Other measures help to find repeated words or other redundancies, detect incomplete or complex syntactical structures, or determine homogeneity of the text flow which is especially relevant for multiple-author papers.

## 5 THE FRAMEWORK

To ease the analysis we set up a framework in which all the measures are implemented and that allows us to explore a text interactively. Figure 7 shows a screenshot of the tool. As can be seen multiple texts can be loaded at a time and therefore compared to each other or - as in this case - one text can be displayed multiple times to compare different measures. Interaction with a defined hierarchy comes in several ways. First of all, the elements can be grouped according to the hierarchy (e.g. in fig. 5 all the points of one chapter are grouped together and the chapters themselves are grouped into books). Secondly, the text can be displayed on different resolutions by choosing the hierarchy level the values should be calculated for. Finally, choosing the normalization, the colormap, and the way the elements are displayed, rounds out the interaction capabilities.

## 6 CONCLUSION

In this paper, we used a number of literature analysis measures to create visual fingerprints of a wide range of different texts. We determined the measures on series of overlapping blocks of the text and visualized them to enable an effective evaluation of the result. The application of the method to a set of novels by Mark Twain and Jack London showed that the technique is well suited to visually analyze the discrimination power of the different measures with respect to a given classification task. For a detail analysis, we applied the measures to different hierarchy levels of the texts and showed that an appropriate combination of automatic analytical methods and detail visualizations leads to interesting new insights in literature analysis. Encouraged by these result, we plan to extend our ideas to other areas of literature analysis such as language development and translation criticism.

Figure 7: Screenshot of the framework that we implemented to enable an efficient and interactive analysis of texts.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Oelke2007_artifacts/image_000011_79b85f69265614b7968869c622deb460ac9b64507842099cc5b334930d2192c5.png)

[Figure Type]: Software Interface Screenshot of LiteratureVis with Four Parallel Visualization Panels

This figure displays a screenshot of the LiteratureVis software interface, specifically showing four independent, resizable windows arranged in a 2x2 grid. Each window is titled “Herman_Melville” and contains two main panels: a left-side visualization area displaying hierarchical text-based visualizations (likely topic or sentence-level representations), and a right-side control panel labeled “Local settings.”

Each of the four windows represents a different configuration or measure applied to the same document (“Herman_Melville”), as evidenced by identical titles but differing “Measure” dropdown selections and distinct visual outputs in the left panel.

Detailed breakdown per window:

Top-Left Window:
- Measure: “Sentence length (ext.)”
- Level slider: set to 2
- Layout: “Two level layoutout”
- Visual output: Four horizontal bars of varying lengths and color gradients (beige, orange, red tones), suggesting sentence-length distribution across hierarchical levels.

Top-Right Window:
- Measure: “Hapax Diagonema (ext.)”
- Level slider: set to 2
- Layout: “Two level layoutout”
- Visual output: Four horizontal bars with blue, white, and beige pixelated patterns — likely representing frequency of unique words (hapax legomena) across levels.

Bottom-Left Window:
- Measure: “Simpsons Index (ext.)”
- Level slider: set to 2
- Layout: “Two level layoutout”
- Visual output: Four horizontal bars with warm color gradients (orange, red, beige), possibly indicating lexical diversity or repetition metrics.

Bottom-Right Window:
- Measure: “POS - verbs”
- Level slider: set to 2
- Layout: “Two level layoutout”
- Visual output: Four horizontal bars with mixed color bands (blue, red, beige), likely representing verb frequency or distribution across syntactic levels.

Common elements across all windows:
- All use “Two level layoutout” as the layout type.
- All have “Level” slider set to 2, indicating a two-level hierarchical decomposition.
- All include “Configure Layoutout...” and “Load Document” buttons.
- “Use global settings” checkbox is unchecked in all, implying local configuration per window.
- The top toolbar includes icons for file operations, plotting, editing, and theme customization, consistent with a desktop application UI.

Technical relevance:
This figure demonstrates the flexibility of LiteratureVis for multi-dimensional textual analysis. By applying different linguistic measures (sentence length, hapax legomena, Simpson’s index, POS tagging) to the same corpus, users can explore diverse aspects of text structure simultaneously. The parallel visualization allows comparative analysis without switching contexts, supporting exploratory data analysis in digital humanities or computational linguistics.

Key takeaways:
- LiteratureVis supports modular, side-by-side comparison of different analytical measures on the same document.
- Visualizations are hierarchical (two levels) and encoded via color and bar length, enabling intuitive pattern recognition.
- The interface emphasizes user control through local settings, allowing fine-tuned exploration without overriding global configurations.
- The use of “ext.” in measure names suggests these are extended or external implementations of standard metrics.

No numerical values, confidence intervals, or quantitative trends are reported — the figure is qualitative and illustrative of software functionality rather than empirical results.

## Acknowledgements:

This work was partially funded by the DELOS Network of Excellence on Digital Libraries as part of the Information Society Technologies (IST) Program of the European Commission.

## REFERENCES

- [1] Project Gutenberg.
- [2] Stanford Log-linear Part-Of-Speech Tagger.
- [3] A. Abbasi and H. Chen. Visualizing Authorship for Identification. In ISI, pages 60-71, 2006.
- [4] H. Baayen, H. van Halteren, and F. Tweedie. Outside the cave of shadows: Using syntactic annotation to enhance authorship attribution. Literary and Linguistic Computing, 11(3):121-132, 1996.
- [5] J. N. G. Binongo. Who Wrote the 15th Book of Oz? An Application of Multivariate Analysis to Authorship Attribution. Chance, 16(2):9-17, 2003.
- [6] C. S. Butler. Computers and Written Texts. Basil Blackwell, 1992.
- [7] J. Han and M. Kamber. Data Mining: Concepts and Techniques. Morgan Kaufmann, 2006.
- [8] D. I. Holmes. Authorship Attribution. Computers and the Humanities, 28:87-106, 1994.
- [9] B. Kjell, W. A. Woods, and O. Frieder. Discrimination of authorship using visualization. Inf. Process. Manage., 30(1):141-150, 1994.
- [10] G. Salton and M. J. McGill. Introduction to modern information retrieval. McGraw-Hill, 1983.
- [11] S. Siersdorfer, A. Kaster, and G. Weikum. Combining Text and Linguistic Document Representations for Authorship Attribution. In SIGIR Workshop: Stylistic Analysis of Text for Information Access (STYLE), 2005.
- [12] I. Soboroff, C. K. Nicholas, J. M. Kukla, and D. S. Ebert. Visualizing Document Authorship Using n-grams and Latent Semantic Indexing. In Workshop on New Paradigms in Information Visualization and Manipulation, pages 43-48, 1997.
- [13] M. Twain. Following the Equator. National Geographic, 2005.