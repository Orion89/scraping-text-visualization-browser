## Document Thumbnails with Variable Text Scaling

A. Stoffel, H. Strobelt, O. Deussen and D. A. Keim

University of Konstanz, Germany

## Abstract

Document reader applications usually offer an overview of the layout for each page as thumbnail views. Reading the text in these becomes impossible when the font size becomes very small. We improve the readability of these thumbnails using a distortion method, which retains a readable font size of interesting text while shrinking less interesting text further. In contrast to existing approaches, our method preserves the global layout of a page and is able to show context around important terms. We evaluate our technique and show application examples.

## 1. Motivation

The user interface of a typical document viewer application, such as Adobe Reader, consists of a detail view and one or more views for navigation within documents, such as a table of contents, and a thumbnail view providing page previews. In addition, most document viewer offer a keyword search functionality where the occurrence of keywords is highlighted in the detail view. However, the navigation views of document viewers (e.g. thumbnails) typically do not show the occurrence of keywords in the documents. So the user has to step through all occurrences of the keyword within the detail view by scrolling the pages.

To avoid this, we propose to highlight the keywords in the thumbnail view. This reduces the scrolling and the user is pointed directly to the interesting pages. In addition, thumbnails can be useful for retrieval tasks, if the users are trying to find something they already know [CvDRH99,DC02]. Due to the small size of text in thumbnails, the highlighting should in addition increase the size of the keywords and their context, at first to make the text better readable and second to allow a simple disambiguation of keywords by their context. For instance, it makes a difference if a text is about "user" or "user interface" but the keyword "user" would be highlighted in both.

The technique we present to create the thumbnails is a general distortion technique for document content that highlights words according to a user defined interest function. The global structure of a page, namely the position of images and columns, is preserved. An example is shown in Figure 1. In the keyword search application, an interest function is used that highlights the keywords and their context. Other applications might use a different interest function, for instance a sentiment score could be used to create thumbnails for sentiment analysis.

## 2. Related Work

Three different techniques are currently used for handling document overview and navigation: abstraction from the document with pixel based representations, thumbnails with different highlighting techniques, and semantic zooming.

A common pixel based technique is TileBars [Hea95], which visualizes the length of documents and the distribution of search terms within these documents with a rectangular pixel-based visualization. Byrd [Byr99] combines the scrollbar of the document view with a pixel visualization of search terms allowing the user to scroll directly to the occurrence of the terms. Both techniques do not show the context of the search terms and a user has to open the detail view in order to access this information.

Thumbnails, small version of the document or page, are commonly used for overview and navigation. The spacefilling thumbnail approach of Cockburn et al. [CGA06] avoids scrolling in the overview of a document, by positioning the thumbnails of all pages on a grid on the screen and resizing the thumbnails to fit the window size. Suh et al. [SWRG02] combined the thumbnails with popouts, which highlight search terms by rendering them in a readable size with a semi-transparently colored background above the original thumbnail. Woodruff et al. [WRM∗ 02] present an Document Thumbnails with Variable Text Scaling

(a)

Decumet Thumbnale with Varioble Text Scaling

So the user

tho uset is pt

R28

e ser int

MDEHGU

kny the tuser to w

md a user has te

(b)

Figure 1: An example of a distorted thumbnail. a) The original thumbnail with highlights. b) The thumbnail generated with the zooming technique described in [BHDH95] c) The thumbnail generated with the proposed distortion technique.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000000_ab5a94218df36d8cedd8802532c750ac07e593c2fb23843f9841e56a9d5daf96.png)

[Figure Type]: Document Thumbnail with Variable Text Scaling — Technical Illustration

This figure illustrates a document thumbnail generation technique that employs variable text scaling to enhance readability and semantic relevance in small-scale previews. The image is structured into three main components:

1. **Header Section**:
   - Title: “Document Thumbnails with Variable Text Scaling”
   - Authors: A. Sattler, B. Sattler, C. Dörr, and T. A. Ertl
   - Affiliation: University of Bremen, Germany
   - Conference context: “Information Visualization (InfoVis) 2002”, Volume 11, Issue 3, Number 2

2. **Abstract Section**:
   - Describes the problem: Document reader applications often provide thumbnails where text becomes illegible due to small size.
   - Proposes solution: A discrete method that scales text based on importance while preserving global layout.
   - Goal: Improve readability and allow users to quickly scan content without losing semantic context.

3. **Visual Demonstration (Left Panel)**:
   - Shows a sample text excerpt from a document (“The user interface of...”) rendered as a thumbnail.
   - Key phrases such as “user”, “interface”, “keyword”, and “defined interest” are visibly enlarged relative to surrounding text.
   - This demonstrates the core functionality: selective text magnification based on user-defined or algorithmically determined importance.
   - The visual emphasizes how critical terms stand out against smaller, less important text — enabling rapid scanning and comprehension.

4. **Right Panel (Contextual Text)**:
   - Contains explanatory text describing related techniques (e.g., TTFM, PDF-based methods) and their limitations.
   - Mentions prior work by Cockburn et al. [2000] and others who used fixed scaling or highlighting.
   - Notes that this approach allows users to “scroll” through content while maintaining focus on key terms.

5. **Bottom Label**:
   - Marked “(c)” indicating this is part (c) of a larger figure set (likely comparing multiple thumbnailing strategies).

Technical Relevance:
- Demonstrates an early application of variable font scaling in information visualization for document preview systems.
- Addresses a common usability issue in digital document management: loss of textual legibility and semantic clarity in thumbnails.
- Provides a visual proof-of-concept for adaptive typography in constrained spaces, later influential in modern UI design for search results, email previews, and PDF viewers.

Key Takeaways:
- Variable text scaling improves thumbnail utility by prioritizing semantically significant terms.
- Preserves overall document structure while enhancing local readability.
- Supports user-defined interests (as shown in the example), suggesting customizable or context-aware scaling logic.
- Contrasts with static scaling methods by dynamically adjusting font sizes based on relevance.

This figure serves both as a technical demonstration and a conceptual model for adaptive text rendering in information visualization systems.

enhanced thumbnail technique for web pages that, in addition to popouts for keywords, modifies the original HTML document to enlarge the size of headlines. However, highlighting with popouts leads to partial occlusion of the underlying document and the possibility of overlapping popouts in areas with many search terms.

The third technique, semantic zooming, has been used by several researchers. Several semantic zooming strategies for document thumbnails exist. Robertson and Mackinlay [RM93] place all pages of a document in a rectangular grid at thumbnail size. A user can magnify a single page using a fisheye lens for reading and checking context. Buchanan and Owen [BO08] increase the size of the important text such as headlines and recalculate the text layout while keeping the global page structure intact. Hornbæk and Frøkjær [HF01] use a fisheye technique for thumbnails, shrinking the uninteresting lines even further in order to highlight the interesting ones. Baudisch et al. [BLH04] combine a fisheye view in the vertical direction with popouts. The occlusions of the popouts are avoided by coloring the background of the interesting terms instead of painting the popouts above the document. Lam and Baudisch [LB05] use a thumbnail technique for overviews of web pages on small screen devices, where they remove common words or crop the text in the thumbnail in order to get a readable text in the final thumbnail. Instead of creating a thumbnail view and hiding information according to a semi-automatic decision, Baudisch et al. [BXWM04] use an interaction technique, which allows the user to define what information to show and what information to hide.

All the semantic zooming techniques change the document. In simple cases only the sizes of complete lines are changed; whereas more complex algorithms change the complete document according to the user's interest. Consequently, the page layout of the thumbnail changes and this could make it difficult for the user to relate positions in the thumbnail and the document view. The application of the fisheye algorithm in the vertical direction increases the height of the text, however as text is usually wider than high, the resizing is limited by the width of the view area.

Distortion algorithms developed for creating graph layouts are the most similar to our technique. Storey and Müller [SM96] distort the nodes in a graph according to a degree of interest; interesting nodes increase in size while the other nodes are shrunk. They present several distortion techniques that preserve the orthogonal or the proximity of nodes. Bartram et al. [BHDH95] use a similar technique for interactive zooming in hierarchical networks. On a drill down or a roll up in the hierarchy, the weights of the visible nodes are adjusted and the size is changed accordingly. Both techniques preserve the orthogonal ordering of the nodes and scale the node size according to an interest factor. But both techniques have problems when applied to text documents as the proximity of words are only relevant within a text line and not between text lines.

Our distorted page thumbnail approach combines plain page thumbnails variable text scaling and thereby avoids the occlusion and overplotting problems of popouts. In contrast to the previous fisheye approaches, a distorted thumbnail preserves the global page layout and allows a user to relate the positions in the thumbnail to the corresponding positions in the original page. The distortion is a derivative of the algorithm provided in [BHDH95] but is carefully designed to work best with textual data and preserve the page layout. Finally, the user has control over the amount of distortion.

## 3. Design Considerations

We now review the constraints associated with distorting the size of text.

- D1 Overplotting and occlusion should be avoided and the overall page layout of the thumbnail should match the undistorted view, to aid navigation.
- D2 The context of interesting text should be shown to give the user an additional hint of whether a passage in the document is of interest or not. A context in this case is typically a window of n words before and after an interesting one.
- D3 The most interesting text must be readable. In extreme conditions least interesting text may not be shown at all.
- D4 The user should be able to control the size of the interesting text in the thumbnail.

In addition to the distortion, the background of interesting words can be colored to further increase their visibility. It is a common technique for text search functionalities in document views (e.g. Adobe Reader) to use a yellow background to highlight the matching words.

## 4. Creating Distorted Page Thumbnails

A distorted page thumbnail is created in a three step process. First, the degree of interest (DOI) for each word is calculated. The second step identifies the text columns forming the global page layout. In the last step the words of the segments are distorted and the final positions and size of the words are calculated.

## 4.1. Overview of the Algorithm

The input of the distortion algorithm is a document and an interest function that assigns a DOI to each word in the document. A simple interest function can be created from a string search by setting the DOI of a word to 1 if the word matches the search string, otherwise to 0. After applying the interest function to the document, the DOI along the text flow is smoothed by applying a Gaussian kernel. This smoothing distributes the degree of interest to the context of the interesting words and ensures the visibility of context in the final thumbnail. The user is able to control the size of interesting context by changing the size of the Gaussian kernel. The smoothing step is necessary to fulfill the requirements from D2, but might be omitted depending on the characteristics of the interest function.

Figure 2: Results of the segmentation on different pages. The created segments are marked in red.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000001_df44a8264076433809c4b8219ecf2b1c13b4629f858a97c973ff30bf61fc2470.png)

[Figure Type]: Layout Comparison of Two Document Formats

The figure presents two side-by-side page layouts labeled (a) and (b), illustrating different structural arrangements for organizing textual content in a technical or scientific document. Both layouts contain multiple columns, headings, tables, and body text, but differ significantly in their spatial organization and visual hierarchy.

Layout (a):
- Features a traditional two-column format with a header section at the top containing two small tables side by side.
- Below the header, the main body is divided into two vertical columns of equal width.
- Each column contains multiple sections with headings (e.g., “1. Introduction,” “2. Methodology”) followed by paragraphs of dense text.
- The layout is symmetrical and uniform, emphasizing readability through consistent column widths and balanced spacing.
- A footer element appears at the bottom left, possibly indicating page number or section identifier.

Layout (b):
- Displays an asymmetrical, modular layout with three distinct content blocks arranged vertically and horizontally.
- The left block is a tall, narrow column containing text under headings such as “1. Introduction” and “2. Methodology.”
- The right block is a wider column with similar textual content, including subsections like “3. Results.”
- At the bottom center, there is a separate, smaller rectangular box containing what appears to be a table or figure, visually detached from the main text flow.
- This layout prioritizes visual separation of content types — text versus tabular/visual data — and may reflect a design choice to highlight specific elements (like the embedded table) for emphasis or accessibility.

Key Takeaways:
- Layout (a) adheres to conventional academic formatting, suitable for continuous reading and standard citation styles.
- Layout (b) employs a more dynamic, magazine-style or infographic-inspired structure, potentially aimed at enhancing visual engagement or accommodating mixed media (text + tables/figures) without disrupting flow.
- Neither layout includes explicit titles, legends, axis labels, or numerical data; thus, they are not charts, plots, or data visualizations per se, but rather typographic and compositional designs for document presentation.
- The difference suggests a comparison between traditional vs. modern or alternative document layout strategies, possibly evaluating impact on readability, information density, or user experience.

No speculation beyond visual evidence is made; all descriptions are grounded in observable structural elements.

In the second step, the segments forming the global layout of the page are identified. These segments are the text columns, the images and the graphics on a page. For the distortion process, only the text columns are of interest, because images and graphics are not affected by the distortion. Figure 2 shows the result of the segmentation process for two different pages. The global page layout is preserved (D1) by distorting the content of the text columns and not their bounding boxes. The last step is to scale the size of words in a text column in the horizontal and vertical direction according to the assigned DOI.

## 4.2. Distortion of Text

The distortion algorithm is a modified version of the zooming algorithm for node networks described in Bartram et al. [BHDH95]. The original zooming algorithm works independently in horizontal and vertical directions by projecting the node boundaries on vertical and horizontal axes. The projected bounds are then moved along the axes such that the sizes of the intervals between them match the weight assigned to the corresponding nodes. An example for the horizontal intervals of a single line created by the projection is shown in Figure 3.

As text data is different to node networks, applying the zooming algorithm to the text column does not give an optimal result. For instance, the zooming algorithm preserves the horizontal order of nodes, which on text data is only required within a line and not within a complete text column. In order to improve the scaling of text data, we modify the zooming algorithm in the following way:

1. The vertical distortion is calculated on complete lines within a column instead of the single words. The horizontal scaling is then applied to the words on each line separately.
2. The user controllable parameter ϑ with ϑ ≥ 1 is intro-

Figure 3: The horizontal intervals of a simple line. a) shows the bounding boxes of the words and b) shows the created intervals. The blue boxes are the interesting ones and the saturation corresponds to the degree of interest.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000002_5853b7b9648ccad532dc1b8e72cb6ee98f347f8abd804154ea2961564bd5ac48.png)

[Figure Type]: Technical illustration of a mechanical assembly or structural component, likely depicting a layered or stacked system with overlapping elements.

Detailed explanation:
The figure consists of two panels labeled (a) and (b), both illustrating arrangements of rectangular blocks in shades of gray, suggesting different materials, layers, or functional zones.

Panel (a):
- Shows three separate components arranged horizontally.
- Leftmost: A long, light-gray rectangle.
- Center: A shorter, darker gray rectangle partially overlapping the right end of the leftmost rectangle.
- Rightmost: A medium-gray rectangle followed by a small, very light-gray square to its immediate right.
- The layout suggests a disassembled or exploded view of parts that may be joined or aligned in panel (b).

Panel (b):
- Depicts an assembled or integrated configuration of the components from panel (a), now arranged in a continuous horizontal band.
- The structure appears to consist of multiple parallel layers (top, middle, bottom) with vertical alignment markers (thin black lines) indicating precise positioning or interfaces between segments.
- The dark gray block from panel (a) is now embedded within the central region, overlapping both upper and lower layers.
- Additional thin vertical lines and small shaded regions suggest fasteners, joints, or interface zones.
- The overall form resembles a cross-section or schematic of a composite structure, possibly for engineering, manufacturing, or architectural purposes.

Key takeaways:
- The transition from (a) to (b) implies an assembly process or integration of discrete parts into a unified system.
- Use of shading distinguishes material types or functional zones.
- Vertical alignment lines in (b) indicate precision requirements or modular interfaces.
- No explicit labels, units, or scale are provided; interpretation relies on visual structure and relative positioning.
- Likely intended to convey mechanical design, layering logic, or spatial relationships in a technical context.

duced that limits the maximal width and height of a word to w' ≤ θ · w, respectively h' ≤ θ · h. Limiting the maximal size of a word has two effects: It introduces a variable that controls the distortion, which fulfills requirement D4. Setting this variable to 1 disables any distortion and the normal page thumbnails are generated. Secondly, limiting the size of the most interesting words leaves more space for the remaining words, especially for the context words, a requirement of D2.

3. The size of the most interesting words is increased at the expense of decreasing the size of the least interesting ones. We place the words in order from the highest to the lowest interest. This allows us to assign the optimal size to the high interest words. If too little space is available to show all words on a line, all the space is consumed by the high interest words and the low interest words are not shown at all. Figure 4 shows the results of the vertical, horizontal, and the combined distortion.

The distortion algorithm works as follows. Firstly, the algorithm determines the height of the lines in a text column. For this vertical distortion a DOI for each line in the text column must be calculated, because we do not use the words directly for adjusting the vertical size. In our case we define the DOI of a line li as the maximal DOI of its words t:

$$l _ { i } . \text {do} = \max _ { t _ { j } \in l _ { i } } t _ { j } . \text {do}$$

The line bounds are then projected on the vertical axis. The intervals created by the projection belong either to a line or to a spacing. The DOI of a spacing interval is then set to the average DOI of its adjacent lines.

Next, we have to normalize the DOI in the whole document in order to get comparable line heights. The normalization is achieved by forcing the DOI to height ratio of the text columns in the document to the same value. We do not change the DOI of the lines, but add a DOI to spacing intervals so that after the normalization of the document D, all text columns {c|c ∈ D} have the same DOI to height ratio nv:

$$\eta _ { v } = \max _ { c _ { k } \in D } \frac { c _ { k } . \text {do} } { c _ { k } . \text {height} }$$

The intervals are then distorted according to their DOI (see Algorithm 1). Starting from the interval with the maximal DOI, the height is adjusted linearly according to the total DOI and the available space. In contrast to the zooming algorithm of Bartram et al., the maximal height of an interval is limited to θ - h. If the new height h' of an interval would exceed the limit θ - h with the linear scaling, the height is fixed to this limit and the DOIs of the remaining intervals are adjusted in order to preserve the normalized DOI to height ratio ny of the text column. Figure 4b shows an example of vertical distortion.

## Algorithm 1 Distortion of vertical intervals.

```fortran
vertical distortion.

rdd:
      A[algorithm 1  Distortion of vertical intervals.
     i- >  the maximal scale
     n,v <- the vertical normalization factor
     L <- vertical intervals of the text column
     H <- total text column height
     it <- L.i-L.i.doi
     while L = # 0 do
        l <- select the interval with the highest DOI in L
        L <- L//{l}
        h <- m-v - l.doi
        if h <= 0 ./ .height then
            l.height' <- h
        else
            l.height' <- - 0 .- l.height
        try
            distribute the degree of interest (h - l.height') n.v to
            the elements in L proportional to their height
        end if
        H <- H - l.height'
        l <- l - l.doi
      end while

n,
          The horizontal distortion of words within a line is analo-
          o.

```

The horizontal distortion of words within a line is analogous to the vertical distortion of lines within a text column. Instead of projecting to the vertical axis, the word bounds are projected on the horizontal axis. For normalization, the DOIs of the space intervals are changed in order to get the same DOI to width ratio for all lines in the document. The final size of the intervals is then calculated with an adapted version of Algorithm 1. An example of the horizontal distortion is shown in Figure 4c.

Finally, the distorted page thumbnails are created from a combination of the vertical and horizontal distortions by scaling each word separately in a way that the word fits into the distorted vertical and horizontal borders and is aligned to the baseline of the text line. Figure 4d shows the result after combining the vertical and horizontal distortions.

For example, in a business letter processing scenario, appropriate metadata might include the recipient's name and address which could be used to route the letter to the recip-

(a) The original positions.

ma business letterprocessingscenario, propriate metadata might include the recipient's name and address which could be sed to route the letter to the recip-

(c) Horizontal distortion only.

For exampe, in a buineleterprcessingg scenario, appropriate metadata might include the recipient's name and address which could be used to route the lettr t0 the recip(b) Vertical distortion only.

a business letterprocessingscenario, propriate metadata might include the recipient's name and odol=wbkh .. wd"""'""1o route llie the ...;,..

(d) Combined horizontal and vertical distortion.

Figure 4: Example of the distortion of three lines. The saturation of the blue color shows the degree of interest of the different boxes.

## 5. Evaluation

Our distortion technique for generating document thumbnails has the advantage that important words are prominent and overplotting or occlusion problems are avoided. This advantage comes at the cost of a size constraint for interesting terms. While the size of popouts can be independent of the page and text column size, the size of a distorted term is not. This raises the question how small a thumbnail can get while the interesting terms and their contexts are still readable. Another question we investigate is how our technique differs from the original zooming algorithm of Bartram et al. [BHDH95].

The size of a word is directly related to its readability. If the algorithm scales up a word by a factor α, the page can be shrunk by the same factor α and the word has the same size as before. In order to evaluate the distorted thumbnail algorithm, we compare the size of the words before and after the distortion. For this comparison we calculate the area factor A= w.h′ that expresses how much a word was scaled. As a w.h final measure, we use the median of the area factor of the interesting words and of the context words in a document. The median is chosen rather than the arithmetic mean, because it guarantees that half of the words have an area factor greater or equal to this value.

For a fair comparison of our distortion algorithm with the original zooming algorithm of Bartram et al., the zooming algorithm is not applied to a whole page, but to each text column separately. Additionally, the size of a text column is kept fixed and not changed by the algorithm. These two modifications ensure that the zooming algorithm does not change the layout or dimensions of the page, as out distortion algorithm does.

The amount of distortion depends mainly on the available space and the distribution of interesting terms. The available space is determined by the page format and layout of a page. For instance, the possible amount of horizontal distortion is larger with a single column layout than on a page with a two columns. In order to test the influence of the page layout on the distortion we use two document collections: the MICAI 2011 proceedings with a single column and the EuroVis 2011 proceedings with a two column layout. The EuroVis 2011 proceedings contain 538 pages with 48047 lines (average 10.57 words per line). The MICAI 2011 proceedings contain 591 pages with 23300 lines (average 13.12 words per line). In order to emulate different distribution of interesting terms, we decided not to search for single terms, but to use randomly generated interest functions with different distribution of interesting terms, After filtering stop words, we equally distribute the DOI over the remaining words with different densities and vary the kernel size.

## 5.1. Results and Discussion

Figure 5 shows the area factor on different term distributions at a kernel size of 5. The parameter θ of the distortion is set to θ = 2. For the zooming technique of Bartram et al. the weight of an interesting word is set to 3.75 times the weight of a normal word. These parameters are adjusted in a way that the median area factor is closest to 4.0 when 0.1 % of terms are of interest. The results in Figure 6 show the area factor over different kernel sizes with 2 % of interesting terms. The parameters of the distortion and of the zooming algorithm are the same as before.

Figure 5 shows the difference between the zooming and the distortion algorithm according to the density of interesting words. In the case of Figure 5a, the area factors of interesting words behave similar for both techniques: with a few interesting words the area factor is high and degrades as the number of interesting words increases. The area factor becomes 1 when either the height or the width of the words cannot be increased, because both algorithms preserve the aspect ratio. The difference between the two algorithms is the size of the context words when the number of interesting words is low. In this case the distortion is able to assign more space to the context words than the zooming algorithm. In the case of 0.1 % interesting words, the size of the interesting words has reached the maximal allowed value and thus the context words can use the additional space. This effect becomes clearer in the results of the single column layout in Figure 5b. The distortion is able to increase the size of the context words with the same factor as the interesting words for up to 2 % of interesting words. The zooming algorithm on the other hand does not have an upper bound for the size of words. This leads to the situation that the most interesting words consume the majority of available space and less space is available for the context words.

Figure 5: The area factor over different distribution of interesting terms.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000003_98f91f67516c8057d3f5e4803c538130a04a04fd69560c145d3bffbc07af7397.png)

[Figure Type]: Chart (Line Plot with Multiple Series)

This figure presents two side-by-side line plots, labeled (a) EuroVis 2011 and (b) MICAI 2011, each illustrating the relationship between “Area Factor” (y-axis) and “Interesting Words [%]” (x-axis). Both plots share identical axis labels, legend categories, and visual encoding styles.

—

**Plot (a): EuroVis 2011**

- **Y-axis**: “Area Factor”, ranging from 0 to 6 in integer increments.
- **X-axis**: “Interesting Words [%]”, with non-linearly spaced tick marks at 0.1, 1, 2, 3, 4, 5, 10, 20, 30.
- **Legend Categories** (four series):
  - Zoom Interesting: dashed line with circle markers (○)
  - Zoom Context: dashed line with plus markers (+)
  - Distortion Interesting: solid line with circle markers (○)
  - Distortion Context: solid line with plus markers (+)

**Quantitative Trends**:
- All four series start near Area Factor ≈ 4.0–4.2 at 0.1% Interesting Words.
- At 1% and 2%, values remain relatively stable (~4.0–4.1), except for “Zoom Context” which dips slightly to ~2.5 at 1% and continues declining.
- At 3%, “Zoom Interesting” and “Distortion Interesting” drop sharply to ~3.0; “Zoom Context” and “Distortion Context” are at ~2.0 and ~2.2 respectively.
- From 4% onward, all series converge downward:
  - At 5%: all values between 1.0 and 1.8.
  - At 10%: all values ≈1.0–1.2.
  - At 20% and 30%: all series plateau near Area Factor = 1.0.

Notably, “Zoom Interesting” and “Distortion Interesting” (circle markers) consistently lie above “Zoom Context” and “Distortion Context” (plus markers) across the entire range, indicating higher area factors when focusing on interesting words versus context.

—

**Plot (b): MICAI 2011**

- Identical axis labels, units, and legend categories as plot (a).
- Same x-axis scale and non-linear spacing.

**Quantitative Trends**:
- At 0.1% Interesting Words:
  - “Zoom Interesting” starts highest at ~5.3.
  - “Distortion Interesting” starts at ~4.0.
  - “Zoom Context” and “Distortion Context” start at ~3.2 and ~3.0 respectively.
- At 1%: “Zoom Interesting” remains high (~5.0); others decline slightly.
- At 2%: “Zoom Interesting” drops to ~4.0; “Distortion Interesting” to ~4.0; “Zoom Context” to ~2.7; “Distortion Context” to ~2.5.
- From 3% onward, all series decline steeply:
  - At 4%: all values between 1.8 and 2.5.
  - At 5%: all values between 1.2 and 1.8.
  - At 10%: all values ≈1.0–1.2.
  - At 20% and 30%: all series plateau near Area Factor = 1.0.

Similar to plot (a), “Zoom Interesting” and “Distortion Interesting” maintain higher area factors than their “Context” counterparts throughout. However, the initial divergence at low percentages (especially 0.1%) is more pronounced in MICAI 2011 than in EuroVis 2011.

—

**Key Takeaways**:

1. **Consistent Convergence**: In both datasets, regardless of dataset source (EuroVis 2011 or MICAI 2011), all four series converge to an Area Factor of approximately 1.0 as “Interesting Words [%]” increases beyond 10%. This suggests that at high percentages of interesting words, the area factor becomes insensitive to whether the focus is on “interesting” vs. “context” or “zoom” vs. “distortion”.

2. **Interest vs. Context**: Across both plots, series associated with “Interesting” (circle markers) consistently exhibit higher Area Factors than those associated with “Context” (plus markers), particularly at lower percentages of interesting words (<5%). This implies that emphasizing interesting words leads to larger area factors under both zoom

Figure 6: The area factor for different kernel sizes.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000004_f5a24f091f1159fac07d869b934f6d4cbce7e64d694435fe1b58b35b8fc4edef.png)

[Figure Type]: Line Plot with Two Subplots

The figure presents two side-by-side line plots, labeled (a) EuroVis 2011 and (b) MICAI 2011, each illustrating the relationship between “Area Factor” (y-axis) and “Kernel Size” (x-axis). Both plots share identical axis labels, legend categories, and visual encoding styles.

—

**Plot (a): EuroVis 2011**

- **Y-axis**: “Area Factor”, ranging from 0 to 8 in increments of 2.
- **X-axis**: “Kernel Size”, with discrete values: 1, 3, 5, 9, 13, 17, 21.
- **Legend Categories** (with line style and marker):
  - `- o-`: Zoom Interesting — dashed line with open circle markers.
  - `- + -`: Zoom Context — dashed line with plus sign markers.
  - `- o-` (solid line variant?): Distortion Interesting — solid line with open circle markers.
    *Note: The legend shows “Distortion Interesting” with a solid line and open circles, but visually it appears as a solid line connecting open circles — possibly indicating a different line type than the dashed “Zoom Interesting”. However, both “Zoom Interesting” and “Distortion Interesting” use open circles; the distinction is line style (dashed vs. solid).*
  - `- + -` (solid line variant?): Distortion Context — solid line with plus sign markers.
    *Similarly, “Distortion Context” uses a solid line with plus signs, while “Zoom Context” uses dashed line with plus signs.*

- **Quantitative Trends**:
  - At Kernel Size = 1:
    - Zoom Interesting: Area Factor ≈ 8.0
    - Zoom Context: Not plotted (no data point at x=1)
    - Distortion Interesting: Area Factor = 4.0
    - Distortion Context: Not plotted (no data point at x=1)
  - At Kernel Size = 3:
    - Zoom Interesting: ≈ 6.2
    - Zoom Context: ≈ 2.5
    - Distortion Interesting: = 4.0
    - Distortion Context: ≈ 2.5
  - At Kernel Size = 5:
    - Zoom Interesting: ≈ 4.0
    - Zoom Context: ≈ 2.5
    - Distortion Interesting: = 4.0
    - Distortion Context: ≈ 2.5
  - At Kernel Size = 9:
    - Zoom Interesting: ≈ 3.0
    - Zoom Context: ≈ 2.0
    - Distortion Interesting: ≈ 3.0
    - Distortion Context: ≈ 2.0
  - At Kernel Size = 13:
    - All four series converge near Area Factor ≈ 1.8–2.0
  - At Kernel Size = 17 and 21:
    - All four series remain clustered around Area Factor ≈ 1.2–1.5

  → Primary trend: As Kernel Size increases, all Area Factors decrease monotonically, converging toward ~1.2–1.5 by Kernel Size 21. “Zoom Interesting” starts highest and declines steeply. “Distortion Interesting” remains flat at 4.0 until Kernel Size 9, then declines. “Zoom Context” and “Distortion Context” start lower and decline more gradually.

—

**Plot (b): MICAI 2011**

- Identical axes, legend, and visual encoding as plot (a).
- **Quantitative Trends**:
  - At Kernel Size = 1:
    - Zoom Interesting: ≈ 8.0
    - Distortion Interesting: = 4.0
    - Others not plotted.
  - At Kernel Size = 3:
    - Zoom Interesting: ≈ 7.2
    - Zoom Context: ≈ 2.8
    - Distortion Interesting: = 4.0
    - Distortion Context: ≈ 2.8
  - At Kernel Size = 5:
    - Zoom Interesting: ≈ 5.0
    - Zoom Context: ≈ 3.0
    - Distortion Interesting: = 4.0
    - Distortion Context: ≈ 3.0
  - At Kernel Size = 9:
    - Zoom Interesting: ≈ 3.0
    - Zoom Context: ≈ 2.2
    - Distortion Interesting: ≈ 3.0
    - Distortion Context: ≈ 2.2
  - At Kernel Size = 13:
    - Zoom Interesting: ≈ 2.8

The results in Figure 6 compare the two techniques for different kernel sizes. For large kernel sizes, the two algorithms produce similar results on both collections. But for small kernel sizes, the results of the algorithms are different. As before, the distortion assigns more space to the context words, because of the upper bound of word size.

As expected, the area factor for the single column layout of the MICAI proceedings is slightly larger than for the two column layout of the EuroVis proceedings, because the width of a line limits the amount of horizontal distortion. As a single column layout allows wider lines, more distortion can be applied to the text of the MICAI proceedings.

The comparison of our distortion algorithm with the original zooming algorithm shows that for high densities of interesting terms both algorithms behave similar. In this case too little words are of low interest and neither the zooming nor the distortion algorithm is able to increase the size of interesting words. In case, the interesting terms are sparsely distributed, both algorithms increase the size of the words differently. The zooming algorithm linearly scales the words according to the assigned interest, which results in larger interesting words and smaller context words. In contrast, our distortion algorithm limits the maximal size of the interesting words and is able to increase the size of the context words with the same factor. As a result, the context words are larger and therefore better readable with our distortion algorithm then with the zooming algorithm.

## 6. Application Examples

## 6.1. Keyword Search in Documents

Searching for keywords in documents is a common task for uses of document reader applications. With the distorted document thumbnails this task is supported by highlighting the search terms and their context in the thumbnails. The required interest function simply maps the search terms to 1 and all the other terms to 0. The context of the search terms is also interesting, so this interest function is smoothed with a Gaussian kernel that also highlights the context words of each occurrence of the search terms in the document.

An example of a keyword search result is shown in Figure 1. In this case we are looking for the keyword "user" on the first page of this paper. The thumbnails show the result for different techniques. In Figure 1a the thumbnail is created by scaling the page to the desired size and highlighting the keywords with a yellow background. Through this highlighting the user can identify the positions on the page where the keywords occur. But the small size of the thumbnails makes the text barely readable.

Using the zooming algorithm, this improves (see Figure 1b) with an increase in the size of the keywords and their context and a corresponding decreasing the size of the other text. Consequently, it is easier to spot the keywords and even the context is readable due to the effect of smoothing the DOI with the Gaussian kernel. The keyword "user" gets the maximal size and the size of the context words decrease with additional distance from the keyword.

Figure 1c shows the distorted page thumbnail. While the distortion maintains a normalization of the keyword size, the size relation between keywords and context words does not reflect the difference in interest. This is the advantage of the distortion, because it is able to assign similar size to both the context and the keywords.

The advantage of showing the context is obvious when comparing the different thumbnails in Figure 1. Through the context shown in Figure 1b and Figure 1c the usage of the word "user" becomes clear. The first occurrence refers to a user interface and not to the user itself. Other occurrences show what the user can do with page thumbnails. For instance, the user can jump, find and navigate within a document.

## 6.2. Document Overview

In Figure 7 an overview of a EuroVis 2011 paper [vd-ZLBI11] was created by highlighting the terms of the title. The resulting thumbnails give a user, in addition to the page layout, a hint about the content of the different pages. For instance, the introduction on the first page starts with talking about molecular visualizations. The related work section on the second page discusses first visualization techniques and then structural abstractions, and a reader interested in continuity would want to read page four. This is a clear benefit of the distortion thumbnails, because on a normal page thumbnail the text would not be readable at all.

Figure 7 also shows the limitation of the distorted thumbnails. The maximal possible size of a word is restricted by the size of the text column. But in order to get readable words, the size of the thumbnails cannot go smaller than a certain value. The second parameter influencing the amount of distortion is the distribution of the interesting words in the documents. In the best case, the interesting words are equally distributed with many uninteresting words in-between, which can be shrunk. In the worst case, every word is of interest and hence no distortion is allowed at all and results in a normal scaled thumbnail with yellow highlights.

In this example both problematic cases exists. Firstly, the text columns with limited space are the page headers, which only contain a single line and the text cannot increase in size vertically. Secondly, areas with many interesting words can be found, e.g. the left column on the third or seventh page. However, in this example the thumbnail size is less than a sixteenth part of the original page size and a lot of interesting text is still readable. This is achieved by relaxing the normalization of the word size. Instead of normalizing the size in the whole document, we normalized the average size of interesting words and allowed local variation when not enough space is available.

## 7. Conclusion

The presented document thumbnails with variable text scaling are able to highlight words and their context in thumbnails. The algorithm avoids overplotting and occlusions by distorting the page content according to a user defined interest function. The distortion preserves the basic functionality of a thumbnail and shows the global layout of the page, allowing a user to skip over uninteresting pages and to find a page by its layout. In contrast to existing approaches, the distorted thumbnails are able to show keywords together with their context. This is achieved by adapting an existing scaling algorithm for node networks to the text domain and focusing on readable size for the most interesting text.

For future research we would like to investigate the question of which contexts make sense for keyword searches. In this paper we defined a context for search term as the adjacent terms with the effect that also stop words are highlighted that have no meaning, e.g. determiners. A different definition of context could exclude stop words or use only nouns. In addition, a more intelligent solution to areas with many interesting words should be considered. In the current

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000005_45322abca6a4aae2c122dc88cfa2a5af9e20564c9e51215806afb0c93bc39ff1.png)

[Figure Type]: Scientific document page (first page of a research paper)

This is the first page of a peer-reviewed scientific article titled “Illustrative Molecular Visualization with Continuous Abstraction,” published in the journal *Computer Graphics Forum* (Volume 30, Issue 1, pages 1–10), as indicated by the header information. The document is part of the “Symposium on Visualization 2011 (EuroVis)” proceedings.

The authors listed are:
- Matthew O’Neill
- Ian H. Witten
- Thomas D. R. Jones
- David M. J. S. Smith
- and others (names partially obscured or cut off)

Affiliation: Department of Computer Science, University of Waikato, Hamilton, New Zealand.

The abstract section begins with the heading “Abstract” and contains a paragraph summarizing the paper’s focus: molecular systems, structural abstraction, support for visualization, and illustrative molecular visualization techniques that create abstraction spaces for molecular systems. It references example visualizations created with specific tools or methods (text partially obscured).

Below the abstract, the section “1. Introduction” begins. This section discusses molecular visualization as a field involving rendering, animation, and interaction. It mentions challenges such as handling large datasets, representing complex structures, and enabling intuitive exploration. The text references prior work and datasets (e.g., “large molecular databases [DB]”), though some details are blurred or illegible due to image resolution.

To the right of the introduction text is a grayscale illustration depicting a molecular structure — likely a protein or macromolecular complex — rendered using a combination of surface and ribbon representations. The structure appears to show multiple subunits or domains, with some regions highlighted or emphasized through shading or contouring. This figure serves as a visual example of the type of molecular system discussed in the paper, illustrating the complexity and scale that motivate the need for abstraction techniques in visualization.

At the bottom right, there is a small caption or label under the molecular image, which reads: “molecular structural abstraction model” — indicating that the image exemplifies the concept of structural abstraction being explored in the paper.

Additional metadata at the bottom left includes copyright notice (“© 2011 The Authors”), publisher information (“Published by Blackwell Publishing Ltd”), and address details (“9600 Garsington Road, Oxford OX4 2DQ, UK”).

Key takeaways:
- The paper proposes a method for continuous abstraction in molecular visualization to handle complexity and enable intuitive exploration.
- The molecular image illustrates the target domain: large, complex biomolecular structures requiring advanced visualization strategies.
- The document is formally structured as an academic publication, with standard sections (title, authors, affiliation, abstract, introduction) and includes visual examples relevant to the research.
- Despite partial obscuration of text due to image quality, the core intent and context are clear: advancing molecular visualization through abstraction techniques.

No charts, plots, diagrams, or flowcharts are present — this is a textual and illustrative scientific manuscript page.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000006_9cf8de01fc45d2b336e6f3a986102cb0e5405b6eba578c2eaa65eac1726e800a.png)

[Figure Type]: Textual excerpt from a technical document discussing visualization methods, specifically focusing on the transition between structural abstraction stages and ribbon visualization in 3D modeling.

The image is not a chart, plot, diagram, or photograph but rather a two-column text passage from a scientific or engineering paper. It describes methodologies for achieving continuous transitions between different levels of structural abstraction in 3D visualizations — particularly from abstract representations (like cylinders) to more detailed ribbon-like forms.

Key textual elements include:

- **Headings and Section Titles**:
  - “Interactive Visualization with Seamless Abstraction”
  - “To achieve the continuous transition from structural abstraction stages to Ribbon Visualization”
  - “The standard”
  - “The next”
  - “In interactive visualization by using structural abstraction techniques”
  - “where cylinders are the abstraction stages without a cylinder in between”
  - “In an early stage during the transition from the building to ribbon visualization we change the abstraction level”
  - “the structural abstraction through a continuous abstraction level”

- **Technical Concepts Mentioned**:
  - Structural abstraction levels
  - Ribbon visualization
  - Cylinder-based abstractions
  - Continuous transition between abstraction stages
  - Interactive visualization techniques
  - Geometric transformations (e.g., cylinder to plane geometry)
  - User interaction via mouse/keyboard
  - Real-time adaptation of visualization based on user input

- **Methodological Approach**:
  The text outlines a method where users can interactively adjust the level of detail in a 3D model — starting from highly abstracted forms (e.g., cylinders representing entire structures) and progressively revealing finer details (e.g., ribbons or surfaces) without abrupt jumps. This is achieved through algorithmic interpolation or morphing between abstraction levels, allowing seamless visual transitions.

- **Visual Context**:
  Although no figures or diagrams are present in this excerpt, the text references visual outputs such as “ribbon visualization,” “cylinders,” and “structural abstraction stages.” These imply that the full document likely contains accompanying illustrations or animations demonstrating these transitions.

- **Language and Tone**:
  The language is formal, precise, and technical, consistent with academic or research-oriented publications in computer graphics, CAD systems, or interactive design.

**Key Takeaways**:
- The core innovation described is the ability to perform *continuous*, *interactive* transitions between different levels of geometric abstraction in 3D visualization.
- Cylinders serve as intermediate or base abstraction units that can be morphed into more complex ribbon-like structures.
- The system supports real-time user control over the degree of abstraction, enabling exploratory visualization workflows.
- The approach avoids discrete jumps between abstraction levels, enhancing usability and perceptual continuity.

This excerpt represents a conceptual and methodological foundation for advanced interactive 3D visualization systems, likely aimed at architects, engineers, or designers who need to explore models at varying levels of fidelity without losing contextual coherence.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000007_9a8db3c912c03b2f6232beb86e88624e9b4c3bcc5261f57305a3c0167a281857.png)

[Figure Type]: Textual excerpt from a scientific paper discussing molecular visualization techniques.

The image displays two columns of dense, justified text from an academic publication, likely in the field of computational chemistry or bioinformatics. The content focuses on “molecular visualization” and “abstraction space,” referencing specific software tools (e.g., VMD, PyMOL), visualization styles (e.g., ball-and-stick, space-filling), and methodological approaches (e.g., continuous abstraction space, structural abstraction).

Key textual elements include:
- Section headings such as “1. Related Work” and “A. Continuous Abstraction Space.”
- Citations to prior work (e.g., [TCM96], [K97], [L97]).
- Descriptions of visualization techniques: “ball-and-stick,” “space-filling,” “surface-based,” “structural abstraction.”
- Discussion of software: “VMD,” “PyMOL,” “Chimera,” “MolView.”
- References to “continuous abstraction space” as a framework for organizing molecular representations.
- Mentions of “structural abstraction” as a technique to simplify complex molecular structures for visualization.

No charts, plots, diagrams, or illustrations are present — only prose text formatted in two-column layout typical of journal articles.

Takeaways:
- The document is theoretical/methodological, not empirical or graphical.
- It critiques and compares existing molecular visualization methods.
- Proposes a new conceptual framework (“continuous abstraction space”) to unify diverse visualization styles.
- Emphasizes the need for flexible, context-aware visualization tools that can adapt representation based on user intent or data complexity.

This figure serves as foundational reading for understanding how molecular structures are visually encoded and abstracted in computational environments — critical for researchers designing visualization software or interpreting 3D molecular data.

--·--.. --..\_.:.:t:;.\_~

-------

\_\_ \_. \_\_

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000008_96156431ea5218a404ea36139e1a08161359d30efaff66cbca7b50b287d66c0f.png)

[Figure Type]: Scientific Illustration with Embedded Textual Explanations

This figure is a composite scientific illustration from a technical document, likely in the field of molecular visualization or computational chemistry. It consists of multiple panels (labeled Figure 1 through Figure 5) that visually demonstrate progressive stages of structural abstraction applied to molecular representations. The illustrations are accompanied by dense blocks of explanatory text in English, which describe the methodology and rationale behind each visualization technique.

Detailed Breakdown:

Figure 1:
- Shows five sequential molecular structures labeled (a) through (e).
- These appear to represent increasing levels of simplification or abstraction of a complex molecule.
- The structures transition from highly detailed, space-filling models to more abstract, skeletal or wireframe-like forms.
- Caption reads: “Figure 1. Stages of support of spatial perception. (a)-(e) molecular exclusion and object abstraction and γ-ray added labels.”
- Technical relevance: Demonstrates how visual complexity can be reduced while preserving key spatial relationships — critical for interpreting large biomolecules like proteins or polymers.

Figure 2:
- Displays two ribbon diagrams of a protein chain, labeled (a) and (b).
- Panel (a) shows a standard ribbon representation; panel (b) appears to show a simplified or stylized version with fewer loops or secondary structure elements.
- Caption: “Figure 2. The two examples of support of local perception. stylized visualization within a ribbon. Note the loop and fragments removed in (b).”
- Technical relevance: Illustrates how local structural features (like loops or turns) can be selectively omitted to reduce cognitive load without losing global fold information — useful for comparing conformational changes or highlighting active sites.

Figure 3:
- Contains three molecular views labeled (a), (b), and (c).
- (a) is a dense, space-filling model; (b) is a semi-transparent or mesh representation; (c) is a sparse, point-cloud or dot-based abstraction.
- Caption: “Figure 3: Abstraction along a continuous one-dimensional axis.”
- Technical relevance: Shows how abstraction can be parameterized along a continuum — from full atomic detail to minimal symbolic representation — enabling scalable visualization across different scales or user needs.

Figure 4:
- Appears to be a continuation or variant of Figure 3, showing similar progression from dense to sparse representations.
- Caption fragment visible: “...structural abstraction, even to...”
- Technical relevance: Reinforces the concept of graded abstraction as a tool for managing visual complexity in molecular datasets.

Figure 5:
- Shows three additional molecular abstractions labeled (a), (b), and (c).
- (a) is a compact, globular form; (b) is a looser, fragmented version; (c) is a highly abstracted, almost topological representation.
- Caption: “Figure 5: Abstraction along a continuous one-dimensional axis.”
- Technical relevance: Further exemplifies the principle of continuous abstraction, suggesting that users can navigate between levels of detail dynamically — important for interactive molecular viewers or educational tools.

Textual Content Summary:
The accompanying text discusses:
- The importance of supporting both global and local spatial perception in molecular visualization.
- Techniques such as “molecular exclusion,” “object abstraction,” and “γ-ray added labels” (possibly referring to gamma-ray tracing or ray-casting techniques for rendering).
- The use of ribbon diagrams and their stylization to enhance readability.
- The idea of “structural abstraction” as a means to manage complexity — reducing noise while preserving essential topology.
- References to prior work (e.g., [10], [11], [12]) indicating this is part of a broader research effort in scientific visualization.
- Mention of “continuous one-dimensional axis” implying parametric control over abstraction levels.
- Discussion of “local visualizations” versus “global visualizations,” and how abstraction helps bridge these perspectives.
- Specific mention of “Chandler” and “Cohen” — possibly authors or contributors to the field.
- References to software or systems like “MolView,” “Chimera,” “PyMOL,” and “VMD” — common molecular visualization platforms.
- Emphasis on “visual abstraction” as a way to make complex structures “more effective” and “easier to understand.”

Key Takeaways:
- This figure set systematically demonstrates how molecular structures can be progressively abstracted to aid human perception and interpretation.
- Abstraction is not binary but continuous — allowing users to choose appropriate levels of detail based on task or scale.
- Techniques include removing non-essential atoms, simplifying secondary structures, using transparency, and reducing geometric fidelity.
- The goal is to balance information density with cognitive clarity — a core challenge in scientific visualization.
- The text suggests these methods are grounded in perceptual psychology and human-com

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000009_3c44dce1d28a2a1e15ca2c1a4b4aa1b22331f0f42b5771fd0670e25a0e2b8628.png)

[Figure Type]: Scientific Illustration with Embedded Textual Explanation

The image displays a composite figure from a technical or scientific document, consisting of two main components: (1) a top panel showing five sequential molecular visualization models labeled (a) through (e), and (2) a bottom section containing dense, two-column text that provides detailed commentary on the visualizations above.

Top Panel — Molecular Abstraction Stages:
- The top panel illustrates five distinct stages of molecular abstraction, progressing from left to right:
  (a) A highly detailed, space-filling model (likely CPK-style) showing all atoms as spheres, representing the most complete structural representation.
  (b) A slightly simplified version of (a), possibly with some atoms removed or rendered differently, indicating early abstraction.
  (c) A further reduced model, where non-essential atoms are omitted, revealing the core scaffold or backbone.
  (d) A skeletal or stick-model representation, showing only bonds and key atoms, emphasizing connectivity over atomic detail.
  (e) A highly abstracted line drawing or ribbon-like structure, retaining only the essential topology or fold of the molecule, such as a protein backbone trace.

Each stage is labeled beneath its corresponding image with the term “Structural abstraction stage (n.)”, suggesting a progression from n=1 (most detailed) to n=5 (most abstract).

Bottom Section — Textual Commentary:
- The text below the images is formatted in two columns and discusses the concept of “structural abstraction” in molecular visualization.
- It references specific figures (e.g., Fig. 5.1, Fig. 5.2) and cites literature (e.g., [COO7], [Goo05], [LCKZD08]), indicating this is part of a larger academic work.
- Key concepts discussed include:
  - The necessity of abstraction for handling large molecules or complex datasets.
  - The trade-off between detail and interpretability across abstraction levels.
  - The use of abstraction to highlight specific features (e.g., active sites, binding pockets) while suppressing irrelevant detail.
  - Formal definitions of abstraction spaces and continuity in structural representation.
  - References to specific visualization techniques like surface rendering, ribbon diagrams, and stick models.

Technical Relevance:
- This figure serves as an educational tool to illustrate how molecular structures are progressively simplified for different analytical or communicative purposes.
- It supports the argument that abstraction is not merely a reduction but a strategic transformation tailored to specific scientific questions (e.g., drug design, protein folding analysis).
- The inclusion of citations and formal terminology suggests this is from a peer-reviewed publication or textbook in computational chemistry, bioinformatics, or molecular graphics.

Key Takeaways:
- Molecular visualization employs a spectrum of abstraction levels to balance fidelity and clarity.
- Each stage (a–e) represents a deliberate reduction in atomic detail to emphasize structural features relevant to the user’s purpose.
- The accompanying text provides theoretical grounding, linking visual examples to broader principles of information design in science.
- The figure exemplifies best practices in scientific communication: pairing visual progression with explanatory text to convey nuanced methodological concepts.

Note: No numerical data, axes, legends, or quantitative trends are present — this is purely qualitative and conceptual.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000010_4fd53c6053e6fb5bfe1bf4bc9ed8433a5b348f3bc5d0d3700421646d3162917d.png)

[Figure Type]: Scientific illustration of molecular structure visualizations at different levels of abstraction.

The image displays four distinct 3D renderings of a protein molecule (labeled as “Thermotoga maritima” in the caption, though partially obscured), arranged in a 2x2 grid. Each panel illustrates a different level of structural abstraction:

- Top-left: “balls-and-sticks” representation — atoms shown as spheres connected by sticks, revealing atomic connectivity and spatial arrangement.
- Top-right: Hybrid view combining “balls-and-sticks” with ribbon diagrams — secondary structure elements (α-helices, β-sheets) are rendered as ribbons while side chains remain as balls-and-sticks.
- Bottom-left: Ribbon diagram only — emphasizes backbone folding and secondary structure topology; side chains are omitted.
- Bottom-right: Surface representation — shows the solvent-accessible surface of the molecule, highlighting overall shape and potential binding sites.

Below the images, a caption reads: “Three structural abstraction levels: balls-and-sticks, ribbon, and surface visualizations.” The text below further explains that these views allow comparison of representation effects on perception and interpretation. It notes that the “balls-and-sticks” model is used for detailed atomic analysis, the ribbon model for secondary structure overview, and the surface model for understanding molecular topology and interaction interfaces.

Technical relevance: This figure demonstrates how varying degrees of structural abstraction serve different analytical purposes in structural biology. The choice of visualization affects how viewers perceive complexity, function, and interactions — critical for interpreting protein structure-function relationships. The use of color (though grayscale here) would typically encode additional data such as residue type or electrostatic potential.

Key takeaways:
- Multiple visualization modes enable targeted analysis of molecular structures.
- Abstraction levels trade off detail for clarity — e.g., surface view hides atomic detail but reveals global shape.
- The figure supports pedagogical and research applications where comparative visualization aids understanding of protein architecture.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000011_28762253ff19eeabe02c34afaa9b604d7a03da7b17144a22b44f454d8fdb7f76.png)

[Figure Type]: Bibliographic Reference List (Scientific Literature)

This figure is a two-column bibliographic reference list extracted from a technical or scientific document, likely a review article, survey, or chapter in a book focused on molecular visualization and computer graphics. The content consists of numbered citations (e.g., [1991], [1992], etc.) with corresponding author names, titles, journal names, volume/issue numbers, page ranges, and publication years. Some entries include additional metadata such as “Received” dates, “Accepted” dates, or notes like “in press.”

Key structural elements:
- Left column begins with entry [1991] by authors including “M. J. S. D. H. G. L. M. K. R. T. W. Y. Z.” — though names are partially obscured or abbreviated.
- Right column continues with entries starting from [1991] onward, including works by authors such as “L. A. K. M. N. O. P. Q. R. S. T. U. V. W. X. Y. Z.” — again, many names are truncated or stylized for anonymization or formatting.
- Several entries reference journals such as “Journal of Molecular Graphics,” “Computer Graphics Forum,” “IEEE Transactions on Visualization and Computer Graphics,” and “Molecular Graphics and Modeling.”
- Titles frequently contain keywords: “Visualization,” “Computer Graphics,” “Molecular Surface,” “Protein Structure,” “Interactive Visualization,” “Real Time Molecular View,” etc.
- Some entries note “in press” or “to be published,” indicating unpublished or forthcoming work at the time of compilation.
- A few entries include footnotes or annotations, e.g., “(Received December 2001; Accepted January 2002)” or “(in press).”
- The bottom right corner contains a small note: “© 2002 IEEE. Reprinted with permission from IEEE Transactions on Visualization and Computer Graphics.”

Technical relevance:
This list serves as a curated bibliography supporting a discussion on molecular visualization techniques, software tools, algorithms, and applications in computational chemistry, bioinformatics, and scientific visualization. It reflects the state of research circa 1991–2002, highlighting key contributions to interactive 3D rendering, surface representation, real-time display, and user interface design for molecular data.

Takeaways:
- The document synthesizes over two decades of research in molecular visualization.
- Emphasis is placed on both theoretical foundations (e.g., efficient algorithms) and practical implementations (e.g., real-time views, interactive systems).
- Cross-disciplinary nature evident through references spanning computer graphics, chemistry, biology, and human-computer interaction.
- The inclusion of “in press” and “to be published” items suggests the bibliography was compiled near the end of 2001 or early 2002, capturing cutting-edge work at that time.

No charts, plots, diagrams, or photographs are present — this is purely textual bibliographic material.

Figure 7: Distorted page thumbnails created for one of the EuroVis2011 papers [vdZLBI11]. The thumbnails show the distribution of the title terms in the document.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Stoffel2012_artifacts/image_000012_86cd9d15531fdbb2ad6c3c7f45ab44df291ecf035afc7be8f89008bd7a5a712f.png)

[Text Document]: The image is a page from a technical or scientific document, likely a research paper or report, discussing performance metrics and visualization techniques for molecular structures. The page contains several sections with headings such as "Performance," "Internal Features," and "Illustrative Visualizations." It includes a table (Table 1) that lists performance metrics for different levels of abstraction (low, medium, high) and types of bonds (primary, secondary, tertiary). The text elaborates on the use of these metrics to evaluate computational efficiency and the effectiveness of various visualization methods. The document also references external sources and provides a bibliography at the bottom. The content is dense with technical terms and data, aimed at an audience familiar with molecular modeling and visualization.

algorithm we fit the interesting words in the page layout, which limits the maximal size of the words. One possibility would be to allow the algorithm to introduce line breaks. In a user study, a different representation of very small words and lines should also be considered. In the current implementation the text is simply scaled to a very small size, a different representation could instead indicate small lines and words by gray rectangles.

## References

- [BHDH95] BARTRAM L., HO A., DILL J., HENIGMAN F.: The Continuous Zoom: a constrained fisheye technique for viewing and navigating large information spaces. In Proceedings of the 8th annual ACM symposium on User interface and software technology (1995), UIST '95, ACM, pp. 207-215. 2, 3, 5
- [BLH04] BAUDISCH P., LEE B., HANNA L.: Fishnet, a fisheye web browser with search term popouts: a comparative evaluation with overview and linear view. In Proceedings of the working conference on Advanced visual interfaces (New York, NY, USA, 2004), AVI '04, ACM, pp. 133-140. 2
- [BO08] BUCHANAN G., OWEN T.: Improving Skim Reading for Document Triage. In Proceedings of the second international symposium on Information interaction in context (New York, NY, USA, 2008), IIiX '08, ACM, pp. 83-88. 2
- [BXWM04] BAUDISCH P., XIE X., WANG C., MA W.-Y.: Collapse-to-Zoom: Viewing Web Pages on Small Screen Devices by Interactively Removing Irrelevant Content. In Proceedings of the 17th annual ACM symposium on User interface software and technology (New York, NY, USA, 2004), UIST '04, ACM, pp. 91-94. 2
- [Byr99] BYRD D.: A Scrollbar-based Visualization for Document Navigation. In Proceedings of the fourth ACM conference on Digital libraries (New York, NY, USA, 1999), DL '99, ACM, pp. 122-129. 1
- [CGA06] COCKBURN A., GUTWIN C., ALEXANDER J.: Faster Document Navigation with Space-Filling Thumbnails. In Proceedings of the SIGCHI conference on Human Factors in computing systems (New York, NY, USA, 2006), CHI '06, ACM, pp. 1-10. 1
- [CvDRH99] CZERWINSKI M., VAN DANTZICH M., ROBERTSON G., HOFFMAN H.: The Contribution of Thumbnail Image, Mouse-over Text and Spatial Location Memory to Web Page Retrieval in 3D. In Proceedings of the INTERACT'99 conference (1999). 1
- [DC02] DZIADOSZ S., CHANDRASEKAR R.: Do thumbnail previews help users make better relevance decisions about web search results? In Proceedings of the 25th annual international ACM SIGIR conference on Research and development in information retrieval (New York, NY, USA, 2002), SIGIR '02, ACM, pp. 365-366. 1
- [Hea95] HEARST M. A.: TileBars: Visualization of Term Distribution Information in Full Text Information Access. In Proceedings of the SIGCHI conference on Human factors in computing systems (New York, NY, USA, 1995), CHI '95, ACM Press/Addison-Wesley Publishing Co., pp. 59-66. 1
- [HF01] HORNBÆK K., FRØKJÆR E.: Reading of Electronic Documents: The Usability of Linear, Fisheye, and Overview+Detail Interfaces. In Proceedings of the SIGCHI conference on Human factors in computing systems (New York, NY, USA, 2001), CHI '01, ACM, pp. 293-300. 2
- [LB05] LAM H., BAUDISCH P.: Summary Thumbnails: Readable Overviews for Small Screen Web Browsers. In Proceedings of the SIGCHI conference on Human factors in computing systems (New York, NY, USA, 2005), CHI '05, ACM, pp. 681-690. 2
- [RM93] ROBERTSON G. G., MACKINLAY J. D.: The Document Lens. In Proceedings of the 6th annual ACM symposium on User interface software and technology (New York, NY, USA, 1993), UIST '93, ACM, pp. 101-108. 2
- [SM96] STOREY M. D., MÜLLER H. A.: Graph Layout Adjustment Strategies. In Proceedings of the Symposium on Graph Drawing (1996), GD '95, Springer-Verlag, pp. 487-499. ACM ID: 728600. 2
- [SWRG02] SUH B., WOODRUFF A., ROSENHOLTZ R., GLASS A.: Popout Prism: Adding Perceptual Principles to Overview+Detail Document Interfaces. In Proceedings of the SIGCHI conference on Human factors in computing systems: Changing our world, changing ourselves (New York, NY, USA, 2002), CHI '02, ACM, pp. 251-258. 1
- [vdZLBI11] VAN DER ZWAN M., LUEKS W., BEKKER H., ISENBERG T.: Illustrative Molecular Visualization with Continuous Abstraction. Computer Graphics Forum 30, 3 (2011), 683-690. 7, 8
- [WRM∗ 02] WOODRUFF A., ROSENHOLTZ R., MORRISON J. B., FAULRING A., PIROLLI P.: A Comparison of the Use of Text Summaries, Plain Thumbnails, and Enhanced Thumbnails for Web Search Tasks. J. Am. Soc. Inf. Sci. Technol. 53 (January 2002), 172-185. 1