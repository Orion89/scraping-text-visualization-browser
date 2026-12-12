![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000000_0e66af360891148ac9d179d8b7eb72919bfcf59d4138467e8fb0eca7d28b548d.png)

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000001_4c5ed38bd78f589aa32c4a6fff7a9bbb96713987cbd5bdf2c949c429a9333a8f.png)

PLOS

## The Geography of Happiness: Connecting Twitter Sentiment and Expression, Demographics, and Objective Characteristics of Place

Lewis Mitchell 1 *, Morgan R. Frank 1 , Kameron Decker Harris 1,2 , Peter Sheridan Dodds 1 , Christopher M. Danforth 1

1 Computational Story Lab, Department of Mathematics and Statistics, Vermont Complex Systems Center, and the Vermont Advanced Computing Core, The University of Vermont, Burlington, Vermont, United States of America, 2 Department of Applied Mathematics, University of Washington, Seattle, Washington, United States of America

## Abstract

We conduct a detailed investigation of correlations between real-time expressions of individuals made across the United States and a wide range of emotional, geographic, demographic, and health characteristics. We do so by combining (1) a massive, geo-tagged data set comprising over 80 million words generated in 2011 on the social network service Twitter and (2) annually-surveyed characteristics of all 50 states and close to 400 urban populations. Among many results, we generate taxonomies of states and cities based on their similarities in word use; estimate the happiness levels of states and cities; correlate highly-resolved demographic characteristics with happiness levels; and connect word choice and message length with urban characteristics such as education levels and obesity rates. Our results show how social media may potentially be used to estimate real-time levels and changes in population-scale measures such as obesity rates.

Citation: Mitchell L, Frank MR, Harris KD, Dodds PS, Danforth CM (2013) The Geography of Happiness: Connecting Twitter Sentiment and Expression, Demographics, and Objective Characteristics of Place. PLoS ONE 8(5): e64417. doi:10.1371/journal.pone.0064417

Editor: Angel Sa´nchez, Universidad Carlos III de Madrid, Spain

Received February 19, 2013; Accepted April 14, 2013; Published May 29, 2013

Copyright: ß 2013 Mitchell et al. This is an open-access article distributed under the terms of the Creative Commons Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original author and source are credited.

Funding: The authors are grateful for the computational resources provided by the Vermont Advanced Computing Core which is supported by NASA (NNX 08A096G), and the Vermont Complex Systems Center. CMD and LM were supported by National Science Foundation (NSF) grant DMS-0940271 and PSD was supported by NSF CAREER Award #0846668. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript.

Competing Interests: The authors have declared that no competing interests exist.

* E-mail: lewis.mitchell@uvm.edu

## Introduction

With vast quantities of real-time, fine-grained data, describing everything from transportation dynamics and resource usage to social interactions, the science of cities has entered the realm of the data-rich fields. While much work and development lies ahead, opportunities for quantitative study of urban phenomena are now far more broadly available to researchers [1]. With over half the world's population now living in urban areas, and this proportion continuing to grow, cities will only become increasingly central to human society [2]. Our focus here concerns one of the many important questions we are led to continuously address about cities: how does living in urban areas relate to well-being? Such an undertaking is part of a general program seeking to quantify and explain the evolving cultural character-the stories-of cities, as well as geographic places of larger and smaller scales.

Numerous studies on well-being are published every year. The UN's 2012 World Happiness Report attempts to quantify happiness on a global scale with a 'Gross National Happiness' index which uses data on rural-urban residence and other factors [3]. In the US, Gallup and Healthways produce a yearly report on the well-being of different cities, states and congressional districts [4], and they maintain a well-being index based on continual polling and survey data [5]. Other countries are also beginning to produce measures of well-being: in 2012, surveys measuring national well-being and how it relates to both health and where people live were conducted in both the United Kingdom by the Office of National Statistics [6,7] and in Australia by Fairfax Media and Lateral Economics [8].

While these and other approaches to quantifying the sentiment of a city as a whole rely almost exclusively on survey data, there are now a range of complementary, remote-sensing methods available to researchers. The explosion in the amount and availability of data relating to social media in the past 10 years has driven a rapid increase in the application of data-driven techniques to the social sciences and sentiment analysis of largescale populations.

Our overall aim in this paper is to investigate how geographic place correlates with and potentially influences societal levels of happiness. In particular, after first examining happiness dynamics at the level of states, we will explore urban areas in the United States in depth, and ask if it is possible to (a) measure the overall average happiness of people located in cities, and (b) explain the variation in happiness across different cities. Our methodology for answering the first question uses word frequency distributions collected from a large corpus of geolocated messages or 'tweets' posted on Twitter, with individual words scored for their happiness independently by users of Amazon's Mechanical Turk service [9]. This technique was introduced by Dodds and Danforth (2009) [10] and greatly expanded upon in Dodds et al. (2011) [11], as well as tested for robustness and sensitivity. In attempting to answer the second question of happiness variability, we examine how individual word usage correlates with happiness

Figure 1. Average word happiness for geotagged tweets in all US states collected during calendar year 2011. The happiest 5 states, in order, are: Hawaii, Maine, Nevada, Utah and Vermont. The saddest 5 states, in order, are: Louisiana, Mississippi, Maryland, Delaware and Georgia. Word shift plots describing how differences in word usage contribute to variation in happiness between states are presented in Appendix B in Appendix S1 (online) [19].

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000002_df03220560f6c6733682cae7f83fccc17b1a83ed2f00f66890c392645236a906.png)

[Figure Type]: Choropleth Map of the United States with Color-Scaled Quantitative Data

This figure is a choropleth map displaying quantitative data across U.S. states, including Alaska and Hawaii. The map uses a continuous color gradient to represent values ranging from 5.9 (dark blue) to 6.15 (dark red), as indicated by the vertical color bar legend on the right side.

**Legend and Scale:**
- The color scale ranges from 5.9 (lowest value, dark blue) to 6.15 (highest value, dark red).
- Intermediate values are represented by shades of blue, gray, and red:
  - 5.95: medium blue
  - 6.0: light blue-gray
  - 6.05: light gray-pink
  - 6.1: pinkish-red
  - 6.15: deep red

**Geographic Distribution and Key Observations:**
- **Highest Values (Red/Dark Red):**
  - Maine (top right corner) — appears to be the highest value (~6.15)
  - Nevada — distinctly red, indicating high value (~6.12–6.15)
  - Hawaii — small island group, colored red (~6.12–6.15)
  - Parts of New England (e.g., Vermont, New Hampshire) — reddish tones (~6.10–6.12)
  - Colorado, Utah, Idaho — show moderate-to-high red tones (~6.08–6.12)

- **Lowest Values (Blue):**
  - Louisiana — darkest blue region (~5.90–5.92)
  - Mississippi, Alabama, Georgia — medium to dark blue (~5.92–5.96)
  - Texas — medium blue (~5.94–5.96)
  - Michigan, Ohio, Pennsylvania — medium blue (~5.94–5.96)

- **Intermediate/Neutral Values (Gray/Beige):**
  - Alaska — uniform gray, likely uncolored or missing data (no value assigned)
  - Montana, Wyoming, Nebraska, Kansas, Oklahoma — light gray/beige (~6.00–6.02)
  - Florida, Arizona, New Mexico — beige/light pink (~6.02–6.04)
  - Central Plains states (e.g., Iowa, Missouri, Arkansas) — light gray (~6.00–6.02)

**Technical Notes:**
- No title, subtitle, axis labels, or unit annotations are present in the image.
- The map does not indicate what variable is being measured (e.g., temperature, income, population density, etc.).
- Alaska is rendered in solid gray, suggesting either exclusion from the dataset or absence of data for that state.
- Hawaii is included and colored according to the scale, indicating it has valid data.
- State boundaries are clearly delineated; no county-level or metropolitan detail is shown.

**Key Takeaways:**
- There is significant geographic variation in the measured variable, with coastal and western states showing higher values and southern/midwestern states showing lower values.
- The use of a continuous color scale allows for nuanced interpretation beyond categorical bins.
- Without metadata or context, the meaning of the values remains unknown — this map should be interpreted only as a visualization of relative magnitude across regions.

[End of Analysis]

doi:10.1371/journal.pone.0064417.g001

and various social and economic factors. To do this we use the 'word shift graph' technique developed in [10,11], as well as correlate word usage frequencies with traditional city-level census survey data. As we will show, the combination of these techniques produces significant insights into the character of different cities and places.

We structure our paper as follows. In the Methods section, we describe the data sets and our methodology for measuring happiness. In part 1 of the Results section we measure the happiness of different states and cities and determine the happiest and saddest states and cities in the US, with some analysis of why places vary with respect to this measure. In part 2 of the Results section we compare our results for cities with census data, correlating happiness and word usage with common social and economic measures. We also use the word frequency distributions to group cities by their similarities in observed word use. We conclude with a discussion of the results and outlook for further research.

## Methods

We examine a corpus of over 10 million geotagged tweets gathered from 373 urban areas in the contiguous United States during the calendar year 2011. This corpus is a subset of Twitter's 'garden hose' feed, which in 2011 represented roughly 10% of all messages. For the present study, we focus on the approximately 1% of tweets that are geotagged. Urban areas are defined by the 2010 United States Census Bureau's MAF/TIGER (Master Address File/Topologically Integrated Geographic Encoding and Referencing) database [12]. Note that these urban area boundaries often agglomerate small towns together, particularly when there are small towns geographically close to larger towns or cities. See Appendix A in Appendix S1 for a more detailed description of the data set as well as an exploration of the relationship between area and perimeter, or fractal dimension, of these cities.

To measure sentiment (hereafter happiness) in these areas from the corpus of words collected, we use the Language Assessment by Mechanical Turk (LabMT) word list (available online in the supplementary material of [11]), assembled by combining the 5,000 most frequently occurring words in each of four text sources: Google Books (English), music lyrics, the New York Times and Twitter. A total of roughly 10,000 of these individual words have been scored by users of Amazon's Mechanical Turk service on a scale of 1 (sad) to 9 (happy), resulting in a measure of average happiness for each given word [13]. For example, 'rainbow' is one of the happiest words in the list with a score of havg~8:1, while 'earthquake' is one of the saddest, with havg~1:9. Neutral words like 'the' or 'thereof' tend to score in the middle of the scale, with havg~4:98 and 5 respectively.

For a given text T containing N unique words, we calculate the average happiness havg by

$$h _ { a v g } ( T ) = & \frac { \sum _ { i = 1 } ^ { N } h _ { a v g } ( w _ { i } ) f _ { i } } { \sum _ { i = 1 } ^ { N } f _ { i } } = \sum \nolimits _ { i = 1 } ^ { N } h _ { a v g } ( w _ { i } ) p _ { i } \\$$

where fi is the frequency of the ith word wi in T for which we have a happiness value havg(wi), and pi~fi= P N i~1 fi is the normalized frequency of word wi.

Importantly, with this method we make no attempt to take the context of words or the meaning of a text into account. While this may lead to difficulties in accurately determining the emotional content of small texts, we find that for sufficiently large texts this approach nonetheless gives reliable (if eventually improvable)

score

BRFSS

AHR score

Figure 2. Scatter plot matrix of correlations between different well-being measures. Points are colored by p-value, statistically insignificant correlations above p~0:01 are shown in red. Spearman's r and p-value are reported in the inset. doi:10.1371/journal.pone.0064417.g002

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000003_44cb0f1921f17edba0fe7d773839fa1c1743c447019dc2940f1048b64ec01966.png)

[Figure Type]: Scatter plot matrix (pairwise correlation visualization) with color-coded variables and statistical annotations.

**Detailed Explanation:**

This figure is a 5x5 scatter plot matrix (also known as a pairs plot or correlation heatmap with scatter plots) displaying pairwise relationships among five variables: Gun violence, AHR score, Peace index, Gallup well-being, and BRFSS score. Each cell in the matrix contains a scatter plot of one variable against another, with the diagonal cells omitted (or not shown). The plots are arranged such that the top row shows each variable plotted against “Happiness” (y-axis), the second row shows each variable plotted against “BRFSS score”, and so on, forming a symmetric matrix.

Each scatter plot includes:
- Axis labels with numerical scales.
- Correlation coefficient (r) and p-value (p) annotated in the upper-left corner of each plot.
- Color-coded points: blue for negative correlations, red for positive correlations, with intensity reflecting magnitude — as indicated by the central color bar labeled “Note: Peace axis is reversed”.

The color bar ranges from -12 (dark blue) to 0 (red), indicating that lower values (more negative) correspond to darker blue, and higher values (closer to zero or positive) correspond to redder tones. This suggests that the color encoding reflects the *value* of the variable on the y-axis, not the correlation strength — but this contradicts the typical use of color in such matrices. However, given the note “Peace axis is reversed”, it implies that the Peace Index axis is inverted (higher values = more peaceful = lower numerical value), which may explain the color mapping.

Variables defined in the legend:
- **Happiness**: Average word happiness calculated using LabMT 1.0 and geotagged tweets from 2011.
- **Gun violence**: Shootings per 100,000 people (2011).
- **Peace Index**: Composite index of Homicides per 100,000 people, violent crimes per 100,000 people, Jailed population per 100,000 people, Police officers per 100,000 people, ease of access to small arms (2011).
- **AHR Score**: America’s Health Ranking, composite index of Behavior, Community & Environment, Policy and Clinical Care metrics (2011).
- **BRFSS Score**: Average score from the Behavioral Risk Factor Surveillance System survey (2005–2008).

**Key Quantitative Trends and Statistical Annotations:**

Top Row (Happiness vs. others):
- Happiness vs. Gun violence: r = -0.664, p = 1.99E-7 → strong negative correlation.
- Happiness vs. AHR score: r = 0.578, p = 1.10E-5 → moderate positive correlation.
- Happiness vs. Peace index: r = -0.521, p = 1.04E-4 → moderate negative correlation.
- Happiness vs. Gallup well-being: r = 0.511, p = 1.50E-4 → moderate positive correlation.
- Happiness vs. BRFSS score: r = 0.251, p = 7.62E-2 → weak positive correlation (not statistically significant at α=0.05).

Second Row (BRFSS score vs. others):
- BRFSS score vs. Gun violence: no r/p shown (likely because it's the same variable as y-axis in first row? Actually, this is BRFSS score on y-axis, Gun violence on x-axis — but no annotation. Possibly omitted due to symmetry or error.)
Wait — actually, looking closely: the second row has BRFSS score on y-axis, and the x-axes are Gun violence, AHR score, Peace index, Gallup well-being. But none of these plots have r/p values. This suggests that only the top row (Happiness as y-axis) has statistical annotations. Alternatively, perhaps the annotations are only for the first row, and the rest are left unannotated for brevity.

Actually, re-examining: the top row has all five plots with r and p. The second row (BRFSS score on y-axis) has four plots (excluding diagonal) — but none show r/p. Similarly, third row (Gallup well-being on y-axis) has three plots without r/p. Fourth row (Peace index on y-axis) has two plots without r/p. Fifth row (AHR score on y-axis) has one plot without r/p.

Thus, only the first row (where Happiness is the dependent variable) includes correlation statistics. This implies

results. An analogy is that of temperature: while the motion of a small number of particles cannot be expected to accurately characterize the temperature of a room, an average over a sufficiently large collection of such particles nonetheless defines a durable quantity. Furthermore, by ignoring the context of words we gain both a computational advantage and a degree of impartiality; we do not need to decide a priori whether a given word has emotional content, thereby reducing the number of steps in the algorithm and hopefully reducing experimental bias.

Following Dodds et al. (2011), for the remainder of this paper, we remove all words wi for which the happiness score falls in the range 4vhavg(wi)v6 when calculating havg(T). Removal of these neutral or 'stop' words has been demonstrated to provide a suitable balance between sensitivity and robustness in our 'hedonometer' [11]. Further details on how we preprocessed the Twitter data set can be found in Appendix A in Appendix S1.

We will correlate our happiness results with census data which was taken from the 2011 American Community Survey 1-year estimates, accessible online at http://factfinder2.census.gov/.

## Results

## 1 Happiness across States and Urban Areas

We first examine how happiness varies on a somewhat coarser scale than we will focus on for the majority of this paper, by plotting the average happiness of all states in the US in Figure 1.

Figure 3. Clustergram showing cross-correlations between word frequency distributions for all states in 2011. Red signifies states with similar or highly-correlating word frequency distributions, while blue signifies states with relatively dissimilar word frequency distributions. doi:10.1371/journal.pone.0064417.g003

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000004_b9bd811532300f727741ea7635c82f12965b72e6d2d17397aee8fe987a0d67ee.png)

[Heatmap]: This figure is a correlation heatmap displaying pairwise correlations between 50 U.S. states and the District of Columbia, arranged alphabetically along both axes. The diagonal elements (representing each state’s correlation with itself) are dark red, indicating perfect correlation (value = 1.0), as expected.

The color scale on the right ranges from 0.8 (dark blue) to 1.0 (dark red), representing the strength of linear correlation between pairs of jurisdictions. Warmer colors (red/orange) indicate higher correlations (>0.94), while cooler colors (yellow/green/blue) indicate lower correlations (<0.90).

Key observations:
- A strong block of high correlation (deep red, ~0.96–1.0) appears in the upper-left quadrant, involving states such as Louisiana, Mississippi, Alabama, Georgia, South Carolina, North Carolina, Virginia, Tennessee, Kentucky, West Virginia, Arkansas, Maryland, Delaware, and Ohio. These states likely share similar demographic, economic, or geographic characteristics.
- Another moderately high correlation cluster (orange-yellow, ~0.92–0.96) includes Pennsylvania, Indiana, Illinois, Michigan, Wisconsin, Minnesota, Iowa, Missouri, Kansas, Nebraska, Oklahoma, Texas, Florida, California, New York, New Jersey, Massachusetts, Connecticut, Rhode Island, New Hampshire, Vermont, Maine, Idaho, Nevada, Arizona, Colorado, Utah, Wyoming, Montana, North Dakota, South Dakota, Washington, Oregon, Alaska, Hawaii, and the District of Columbia.
- The lowest correlations (blue-green, ~0.80–0.88) appear in the lower-right region, particularly involving states like Alaska, Hawaii, Nevada, Idaho, Montana, Wyoming, North Dakota, South Dakota, and the District of Columbia — suggesting these jurisdictions differ significantly from the majority of the sample in the measured variable(s).
- Notably, the District of Columbia shows very low correlation (blue, ~0.80–0.84) with most other states, especially those in the high-correlation cluster, indicating it is an outlier in the dataset.
- Some states show moderate-to-high correlation with non-neighboring states (e.g., California correlates moderately with Texas and Florida), suggesting shared traits beyond geography.

No units are provided for the correlation values, but since this is a correlation matrix, all values are unitless and range from -1 to +1; here, all observed values are positive and above 0.8, indicating strong positive associations across most pairs.

This visualization likely represents correlations in variables such as median income, education levels, political affiliation, climate indices, or health metrics — though the specific variable is not labeled. The structure suggests clustering based on similarity, with clear regional and outlier patterns.

Key takeaway: The heatmap reveals distinct clusters of U.S. jurisdictions with highly similar profiles, while highlighting outliers like Alaska, Hawaii, and D.C., which diverge significantly from the national average in the underlying metric(s).

To avoid the problem that some states have happier names than others, we removed each state name from the calculation for havg. We also removed instances of the capitalized string 'HI', which generally occurred as the state code for Hawaii and positively biased the score for that state. We remark however that including this string increased Hawaii's score by only 0.2%; in general we find that the hedonometer is very robust to small variations in word frequencies such as this.

At such a coarse resolution there is little variation between states, which all lie between 0.15 of the mean value for the entire United States of havg~6:01. The happiest state is Hawaii with a score of havg~6:16 and the saddest state is Louisiana with a score of havg~5:88. The complete list for all states can be found in Table S1 in Appendix S1. Hawaii emerges as the happiest state due to an abundance of relatively happy words such as 'beach' and food-related terms. A similar result showing greater happiness and a relative abundance of food-related words in tweets made by users who regularly travel large distances (as would be the case for many of the tweets emanating from Hawaii) has been reported in [3]. Louisiana is revealed as the saddest state, with a significant factor being an abundance of profanity relative to the other states. This is in contrast with the findings of Oswald and Wu [15,16], who determined Louisiana to be the state with highest well-being according to an alternate survey-based measure of life satisfaction.

In Figure 2 we compare our results with five other well-being measures:

- N the behavioral risk factor survey score (BRFSS) used by Oswald and Wu [16], a survey of life satisfaction across the United States;

Figure 4. Map of tweets collected from New York City during the calendar year 2011. Each point represents an individual tweet and is colored by the average word happiness havg of nearby tweets: red is happier, blue is sadder. For a point to be colored, we require that there be at least 200 LabMT words within a 500 meter radius of the location; points which do not satisfy this criterion are colored black. Maps for all other cities can be found in Appendix C in Appendix S1 (online) [19]. doi:10.1371/journal.pone.0064417.g004

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000005_7d5e02086d9329c713e65b54d1ca1945150c7b3ca2ee12f007e90890ffabc9a5.png)

[Figure Type]: Scientific Data Visualization (Spatial Heatmap with Color-Coded Point Distribution)

This figure is a spatial heatmap overlaid on a geographic map, displaying point-based data distributed across a region defined by latitude and longitude coordinates. The visualization uses color-coded dots to represent values associated with each point, mapped via a continuous color scale shown in the vertical legend on the right.

1. **Axes and Coordinate System:**
   - Horizontal axis (x-axis): Longitude, ranging from approximately -74.25 to -73.75 degrees.
   - Vertical axis (y-axis): Latitude, ranging from approximately 40.55 to 40.85 degrees.
   - These coordinates correspond to the New York City metropolitan area, including Long Island, Staten Island, and parts of New Jersey and Connecticut.

2. **Color Scale and Legend:**
   - A vertical color bar on the right side indicates the value range of the plotted points.
   - Values range from 5.5 (dark blue) to 6.5 (bright red), with intermediate shades transitioning through purple, magenta, and orange-red.
   - The color bar is labeled with numerical ticks at intervals of 0.1: 5.5, 5.6, 5.7, ..., up to 6.5.
   - No unit is specified for the values; they are dimensionless or context-dependent (e.g., could represent temperature, elevation, signal strength, or normalized index).

3. **Data Distribution and Spatial Patterns:**
   - Points are densely clustered in urbanized areas, particularly along the Hudson River corridor (west side of Manhattan), around Central Park, and extending into Brooklyn and Queens.
   - The highest concentration of red-colored points (values near 6.5) forms a distinct elongated band running diagonally from southwest to northeast, centered roughly between latitudes 40.70–40.80 and longitudes -74.00 to -73.90 — corresponding to Manhattan and parts of Upper Manhattan/Bronx.
   - Blue-colored points (values near 5.5–5.7) are more prevalent in suburban and rural zones, especially in the northern and western peripheries of the mapped region.
   - Intermediate values (purple/magenta) appear in transitional zones between high-density urban cores and lower-density outskirts.
   - White space represents areas with no recorded data points — likely water bodies (e.g., Hudson River, East River, Long Island Sound) or unpopulated land.

4. **Geographic Features:**
   - Black outlines delineate major landmasses: Manhattan island, Long Island (including Nassau and Suffolk counties), Staten Island, and portions of New Jersey and Connecticut.
   - Water bodies are left white, indicating absence of data collection or measurement in those regions.

5. **Quantitative Observations:**
   - Maximum observed value: ~6.5 (bright red), concentrated in central Manhattan and adjacent high-density zones.
   - Minimum observed value: ~5.5 (dark blue), found in sparsely populated northern and western areas.
   - No confidence intervals or error bars are displayed; this appears to be a direct point-cloud visualization without statistical uncertainty representation.
   - No temporal dimension is indicated — this is a static snapshot of spatial distribution at a single point in time or aggregated over an unspecified period.

6. **Technical Relevance:**
   - This type of visualization is commonly used in environmental science, urban planning, telecommunications, or epidemiology to show spatially referenced measurements.
   - The high-resolution point cloud suggests dense sampling, possibly from sensor networks, mobile devices, or satellite imagery.
   - The sharp contrast between red and blue regions may indicate significant spatial heterogeneity in the measured variable — e.g., pollution levels, population density proxies, or network coverage intensity.

Key Takeaways:
- The data exhibits strong spatial clustering aligned with urban infrastructure and population centers.
- The most intense values (red) are localized to Manhattan and its immediate surroundings, suggesting a hotspot phenomenon.
- The gradient from red to blue reflects decreasing intensity or frequency of the measured variable moving away from the urban core.
- The absence of units or metadata limits definitive interpretation of the underlying variable, but the spatial pattern strongly correlates with human settlement density.

Note: Without additional context (e.g., caption, source, or accompanying text), the exact nature of the measured variable remains inferential based solely on spatial patterns and color coding.

- N the 2011 Gallup well-being index [17], based on survey data about life evaluation, emotional and physical health, healthy behavior, work environment and basic access;
- N the 2011 United States peace index [17] produced by the Institute for Economics and Peace, a composite index of homicides per 100,000 people, violent crimes per 100,000

Figure 5. Map showing happiness of all tweets collected from the lower 48 US states during 2011. Points are colored as in figure 4, except we now require that there are at least 500 LabMT words within a 10 kilometer radius of the location of each tweet in order to be colored. doi:10.1371/journal.pone.0064417.g005

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000006_ae08491aa97324a2c6b85ccec13e766b40c1f0f259a42294ce100447a4d72654.png)

[Figure Type]: Data Visualization (Choropleth/Point Density Map with Color Scale)

This figure is a geospatial data visualization of the contiguous United States, displaying point-based data overlaid on a geographic map. The map uses a color-coded scale to represent values associated with each point or cluster of points, likely indicating some form of intensity, frequency, or magnitude of an underlying phenomenon (e.g., seismic activity, population density, infrastructure load, or sensor readings).

1. **Title/Subtitle**: No explicit title or subtitle is visible in the image.

2. **Legend Categories**: A vertical color bar on the right side serves as the legend, ranging from 5.5 (dark blue) to 6.5 (bright red), with intermediate values labeled at 0.1 intervals (5.6, 5.7, ..., 6.4). The color gradient transitions from dark blue → light blue → gray → light red → bright red, suggesting a continuous scalar variable.

3. **Axis Labels and Units**:
   - Horizontal axis (x-axis): Longitude, ranging approximately from -125° to -70°, labeled at intervals of 10 degrees (-120, -110, -100, -90, -80, -70).
   - Vertical axis (y-axis): Latitude, ranging approximately from 25° to 50°, labeled at intervals of 5 degrees (25, 30, 35, 40, 45, 50).
   - No units are specified for the color scale; it is dimensionless or represents a normalized index.

4. **Numerical Values and Extremes**:
   - Minimum value shown: 5.5 (dark blue)
   - Maximum value shown: 6.5 (bright red)
   - Primary quantitative trend: High-value clusters (red/orange) are concentrated in major metropolitan areas (e.g., Los Angeles, San Francisco, New York City, Chicago, Dallas, Houston, Miami) and along transportation corridors. Low-to-moderate values (blue/gray) dominate rural and less densely populated regions. Some isolated high-value points appear in remote areas (e.g., parts of Texas, Nevada, Alaska panhandle — though Alaska is not shown here).

5. **Visual Grounding and Technical Relevance**:
   - The map includes faint gray lines representing state boundaries and possibly major roads or rivers.
   - Points are plotted as small dots, colored according to their value on the scale. Clustering suggests aggregation or spatial interpolation.
   - The distribution pattern strongly correlates with human settlement and infrastructure density, implying the data may relate to urbanization, economic activity, network usage, or environmental monitoring tied to population centers.
   - The use of a diverging-like colormap (blue-red) centered around neutral gray (≈6.0) suggests deviation from a mean or baseline, though the exact metric is unspecified.

Key Takeaways:
- The visualization reveals strong spatial heterogeneity across the U.S., with pronounced hotspots in coastal and midwestern urban corridors.
- The color scale indicates a bounded range (5.5–6.5), suggesting normalization or logarithmic transformation of raw data.
- Without metadata, the precise meaning of the values remains ambiguous, but the geographic patterning implies relevance to socio-economic or infrastructural metrics.
- The absence of a title or axis unit labels limits interpretability beyond descriptive spatial analysis.

Note: This figure appears to be extracted from a technical or scientific document without accompanying caption or context, so all interpretations are strictly grounded in visual evidence.

Figure 6. Distribution of average happiness values for all 373 cities in the census data set. A vertical dashed line denotes the average for all cities. Note the greater weight towards the right of the distribution, with more cities having happiness scores higher than the average. doi:10.1371/journal.pone.0064417.g006

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000007_cc03c9be9f6e4212c4bd3765a664f1b240606f67d03cb86221769c33a70836dd.png)

[Figure Type]: Histogram of Happiness Scores with a Red Dashed Line Indicating a Threshold or Mean

This is a histogram displaying the frequency distribution of “Happiness” scores, likely from a survey or experimental dataset. The x-axis represents continuous “Happiness” values ranging approximately from 5.83 to 6.3 (with tick marks at 0.05 intervals: 5.85, 5.9, 5.95, 6, 6.05, 6.1, 6.15, 6.2, 6.25, 6.3). The y-axis represents “Frequency”, scaled from 0 to 50 in increments of 10.

Key quantitative observations:
- The highest frequency bar reaches approximately 45–46, centered around the happiness value of 6.05.
- The distribution is roughly unimodal and slightly right-skewed, with a long tail extending toward higher happiness values (up to ~6.28).
- A red dashed vertical line is drawn at exactly x = 6.0, intersecting the histogram near the peak of the distribution. This line likely indicates a reference point — possibly the mean, median, mode, or a predefined threshold (e.g., “neutral” or “target” happiness level).
- Frequencies decline symmetrically on either side of the peak but are asymmetrically distributed: the left side (below 6.0) shows a steeper rise from ~5.85 to 6.0, while the right side (above 6.0) has a more gradual decline, suggesting positive skewness.
- The lowest frequencies occur at the extremes: ~7 at 5.85, ~1 at 6.28, and ~1 at 6.3.
- No legend is present; categories are implied by binning along the x-axis.
- Axis labels include units implicitly: “Happiness” (unitless score) and “Frequency” (count of observations per bin).

Primary trend: The majority of observations cluster between 5.95 and 6.1, with the densest concentration near 6.05. The red dashed line at 6.0 serves as a visual anchor, potentially indicating a benchmark against which individual scores are evaluated.

No speculation beyond visual evidence: The figure does not specify sample size, statistical tests, or context for the red line — it may represent the mean (if calculated from raw data), a theoretical cutoff, or a target value. Without additional metadata, its exact purpose remains descriptive rather than inferential.

Final note: The histogram uses equal-width bins (0.05 units wide), and the total number of observations can be estimated by summing bar heights — approximately 300+ total data points based on visual summation of bar frequencies.

people, size of jailed population per 100,000 people, number of police officers per 100,000 people, and ease of access to small arms;

- N the 2011 United Health Foundation's America's health ranking (AHR) [18], a composite index of behavior, community and environment, policy, and clinical care metrics;
- N the number of shootings per 100,000 people in 2011.

Figure 2 shows a matrix of scatter plots labelled with the correlations between each of the above measures, including average word happiness. Spearman's correlation coefficient r and p-values are reported in the inset for each scatter plot. Points are colored by p-value, with blue points indicating stronger correlation and red indicating insignificant correlations above p~0:01. Our measure of state happiness (top row) correlates strongly with all other measures except for the BRFSS, however the BRFSS itself correlates significantly only with the Gallup well-being index. Possible explanations for the poor agreement between BRFSS and the other measures may include its placing of Louisiana at the top of the well-being list, which is generally opposite to its position in similar lists. The BRFSS also uses data collected between 2005 and 2008, whereas all the other lists use data from 2011 only.

Figure 7. Happiness as a function of number of tweets per capita. Areas with a higher density of tweets per capita tend to be less happy. doi:10.1371/journal.pone.0064417.g007

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000008_cbf8dba8215b2265b2b0bc545320971d6c6addbbfa88bc4daf59676841d74b4a.png)

[Figure Type]: Scatter plot with labeled data points and statistical annotations.

The figure is a scatter plot illustrating the relationship between “Happiness” (y-axis) and “Tweets per capita” (x-axis) across various U.S. cities. The y-axis ranges from 5.8 to 6.25, with tick marks at intervals of 0.05. The x-axis ranges from 0 to 0.2, with tick marks at intervals of 0.02. Each blue dot represents a city, and several cities are explicitly labeled with their names and state abbreviations.

Key labeled points include:
- Napa, CA: highest happiness (~6.25), low tweets per capita (~0.02)
- Mission Viejo–Lake Forest–San Clemente, CA: happiness ~6.2, tweets per capita ~0.03
- Boulder, CO: happiness ~6.15, tweets per capita ~0.06
- Austin, TX: happiness ~6.12, tweets per capita ~0.08
- Lawrence, KS: happiness ~6.07, tweets per capita ~0.11
- State College, PA: happiness ~6.04, tweets per capita ~0.12
- Morgantown, WV: happiness ~5.99, tweets per capita ~0.175
- Auburn, AL: happiness ~5.94, tweets per capita ~0.125
- Alexandria, LA: happiness ~5.86, tweets per capita ~0.08
- Beaumont, TX: happiness ~5.82, tweets per capita ~0.09
- Monroe, LA: happiness ~5.84, tweets per capita ~0.13
- Shreveport, LA: happiness ~5.83, tweets per capita ~0.16
- New Orleans, LA: happiness ~5.9, tweets per capita ~0.175
- Texas City, TX: happiness ~5.82, tweets per capita ~0.045

Statistical annotations in the top-right corner indicate:
- Pearson correlation coefficient: r = -0.558
- p-value < 10⁻¹⁶

This indicates a statistically significant negative correlation between happiness and tweets per capita — as tweet volume increases, reported happiness tends to decrease. The extremely low p-value suggests this relationship is highly unlikely to be due to chance.

Primary quantitative trend: A clear downward slope from left to right, with high-happiness, low-tweet cities clustered in the upper-left quadrant and low-happiness, high-tweet cities in the lower-right. The dense cluster of unlabelled points in the center-left (tweets per capita < 0.06, happiness > 6.0) suggests many cities fall within this moderate range.

No legend categories are present; labels serve as direct annotations for specific data points. Units are implied: “Happiness” is likely a normalized or scaled index (possibly from a survey like the World Happiness Report), and “Tweets per capita” is a rate (tweets per person per unit time, though time unit is not specified).

Takeaways:
- Strong inverse relationship between social media activity (tweets per capita) and self-reported happiness.
- Statistical significance is extreme (p < 10⁻¹⁶), reinforcing robustness of the observed trend.
- Geographic diversity is represented, with cities from all regions of the U.S. included.
- Outliers such as Napa, CA (high happiness, low tweets) and Shreveport, LA (low happiness, high tweets) anchor the extremes of the correlation.
- The plot does not imply causation — only association — but the strength and significance of the correlation warrant further investigation into underlying mechanisms (e.g., urbanization, stress, digital engagement, lifestyle factors).

Figure 8. The 15 highest average word happiness scores havg for cities in the contiguous USA. Scores were calculated using (1) and the LabMT word list. The full list of cities can be found in Appendix C in Appendix S1 (online) [19]. doi:10.1371/journal.pone.0064417.g008

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000009_bacce20a652eba42031b6831c2e8b51e8d6fe7f4bc491a01bcd51ec006df9324.png)

[Figure Type]: Horizontal bar chart displaying average values (h_avg) for 15 U.S. cities, ranked in descending order.

1. **Title/Subtitle**: No explicit title or subtitle is present in the figure. The chart is unlabeled beyond axis and category information.

2. **Legend Categories**: The vertical axis lists 15 U.S. cities with their state abbreviations:
   - Napa, CA
   - Longmont, CO
   - San Clemente, CA
   - Santa Fe, NM
   - Santa Cruz, CA
   - Green Bay, WI
   - Santa Rosa, CA
   - Simi Valley, CA
   - Lafayette, CO
   - Asheville, NC
   - Spokane, WA
   - Boulder, CO
   - Fort Collins, CO
   - Santa Barbara, CA
   - San Jose, CA

3. **Axis Labels and Units**:
   - Horizontal axis: labeled “h_avg” — no unit specified (likely dimensionless or context-specific to the source document).
   - Vertical axis: categorical labels (city names), not numerical.

4. **Numerical Values and Extremes**:
   - The horizontal axis spans from approximately 6.14 to 6.26.
   - Napa, CA has the highest h_avg value, visually extending to ~6.255.
   - San Jose, CA has the lowest h_avg value, visually near ~6.145.
   - All other cities fall between these extremes, with clear stepwise ranking.

5. **Primary Quantitative Trends**:
   - Cities are sorted in descending order of h_avg, indicating a deliberate ranking by this metric.
   - There is a noticeable gap between the top three cities (Napa, Longmont, San Clemente) and the rest, suggesting higher h_avg values for California’s Napa and Colorado’s Longmont.
   - Multiple California cities appear in both high and low ranges (e.g., Napa at top, San Jose at bottom), indicating geographic clustering does not correlate with h_avg magnitude.
   - Colorado cities (Longmont, Lafayette, Boulder, Fort Collins) show moderate to high values, while North Carolina (Asheville) and Washington (Spokane) occupy mid-to-low positions.

6. **Visual Structure**:
   - Uniform gray bars of varying lengths represent each city’s h_avg.
   - No error bars, confidence intervals, or additional annotations are shown.
   - Gridlines are absent; tick marks are present on the x-axis at intervals of 0.02 (6.14, 6.16, ..., 6.26).

Key Takeaways:
- The chart ranks 15 U.S. cities by an unspecified metric “h_avg”, with Napa, CA leading and San Jose, CA trailing.
- The data suggests regional variation but no obvious state-level dominance except for California’s presence across the full range.
- Without context from the source document, the physical or conceptual meaning of “h_avg” cannot be determined — it may relate to humidity, height, health index, or another parameter depending on the study’s domain.
- The visualization is clean and comparative, optimized for ranking rather than absolute value interpretation due to lack of units or scale calibration beyond axis ticks.

We can further use this data on word frequencies to characterize similarities between states based on word usage. For simplicity, we focus on the 50,000 most frequently occurring words on Twitter [11]. Figure 3 shows the linear correlation between word frequency vectors f ~ffi,i~1 : 50000g for each pair of states, with red entries in the matrix indicating states with similar word use. We see some clusters which might be explained by geographical proximity, such as Vermont and New Hampshire or Louisiana and Mississippi, and some outliers such as the state of Nevada, which correlates the lowest on average with all other states. Additional details on this state-level dataset, including plots of raw number of tweets and number of tweets per head of population for each state can be found in Appendix A in Appendix S1. Word shift graphs showing which words contribute most to the variation in happiness across states can be found in Appendix B in Appendix S1 (online) [19].

Figure 9. The 15 lowest average word happiness scores havg for cities in the contiguous USA. Scores were calculated using (1) and the LabMT word list. The full list of cities can be found in Appendix C in Appendix S1 (online) [19]. doi:10.1371/journal.pone.0064417.g009

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000010_15826125af158253aa290494c7c79ff5bc4f9f7eb7ae0e64929ce7f394bef155.png)

[Figure Type]: Horizontal bar chart displaying average values (h_avg) for 15 U.S. cities, ranked from lowest to highest.

1. **Title/Subtitle/Legend**: No explicit title or subtitle is present. The chart displays no legend; each bar corresponds to a city labeled on the y-axis.

2. **Axis Labels and Units**:
   - Y-axis: Lists 15 U.S. cities with state abbreviations (e.g., “Beaumont, TX”, “Dothan, AL”), ordered from top (lowest h_avg) to bottom (highest h_avg).
   - X-axis: Labeled “h_avg” (no unit specified), ranging numerically from 5.82 to 5.89 in increments of 0.01.

3. **Exact Numerical Values and Extremes**:
   - Lowest value: Beaumont, TX — approximately 5.825 (bar ends halfway between 5.82 and 5.83).
   - Highest value: Dothan, AL — approximately 5.882 (bar extends just past 5.88, before 5.89).
   - All other values fall strictly between these extremes, increasing monotonically down the list.

4. **Primary Quantitative Trends**:
   - The data exhibits a clear ascending trend from top to bottom: each successive city has a higher h_avg than the one above it.
   - The smallest gap between consecutive cities occurs near the top (e.g., Beaumont to Albany, GA) and becomes progressively larger toward the bottom (e.g., Montgomery, AL to Dothan, AL).
   - No overlapping bars or error bars are shown; all values are point estimates without confidence intervals.

5. **Key Takeaways**:
   - The chart ranks U.S. cities by an unspecified metric “h_avg”, which may represent a physical, economic, or demographic variable (context not provided).
   - Dothan, AL has the highest recorded value (~5.882), while Beaumont, TX has the lowest (~5.825).
   - The visualization is designed for comparative ranking rather than precise measurement, as exact decimal values are not annotated on the bars.

No speculation beyond visual evidence is included. All observations are grounded in the plotted bars and axis labels.

Figure 10. Word shift graphs for the happiest city and saddest city. These show how havg varies for all US cities considered versus the cities Napa, California (left) and Beaumont, Texas (right), having the highest and lowest havg respectively. Words are ranked in order of decreasing percentage contribution to the overall average happiness difference dhavg. The symbols z={ indicate whether a word is relatively happy or sad compared to havg for the entire US (text Tref ), while the arrows :=; indicate whether the word was used more or less in the text Tcomp for each city than in Tref . The left inset panel shows how the ranked LabMT words combine in sum. The four circles at bottom right show the total contribution of the four kinds of words (z;, z:, {:, {;). Relative text size is indicated by the areas of the gray squares. doi:10.1371/journal.pone.0064417.g010

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000011_8276bc3ee0d9c6e1008d0c24caa0884cb4b3f6e4a00190a79844d098a5438a64.png)

[Figure Type]: Data Visualization (Bar Chart with Embedded Inset Plots)

This figure presents two side-by-side horizontal bar charts, each comparing per-word average happiness shifts (δh_avg) between a reference corpus (T_ref: All USA, h_avg = 6.01) and a target corpus (T_comp: Napa, CA for the left chart; Beaumont, TX for the right chart). The y-axis represents word rank r (from 1 to 50), indicating the top 50 words ranked by magnitude of shift. The x-axis quantifies the per-word average happiness shift δh_avg (%) relative to the reference corpus, with positive values indicating increased happiness in the target corpus and negative values indicating decreased happiness.

Left Chart (T_comp: Napa, CA, h_avg = 6.19):
- Top-ranked word (rank 1): "shit" shows a large negative shift (≈ -12%), indicating significantly lower happiness association in Napa compared to All USA.
- Rank 2: "lol" shows a large positive shift (≈ +10%).
- Other notable shifts include: "ass" (-8%), "nice" (+4%), "you" (+4%), "bitch" (-6%), "hate" (-6%), "bad" (-6%), "damn" (-6%), "not" (-6%), "1st" (+6%), "christmas" (+6%), "like" (+2%), "hell" (-4%), "mad" (-4%), "dont" (-4%), "good" (+4%), "beautiful" (+6%), "deal" (+6%), "beauty" (+6%), "haha" (+2%), "me" (+2%), "hope" (+4%), "wrong" (-4%), "never" (-4%), "wine" (+4%), "food" (+4%), "die" (-2%), "dinner" (+4%), "lunch" (+4%), "girl" (+2%), "miss" (-4%), "nothing" (-4%), "lovely" (+4%), "spam" (-2%), "funny" (+4%), "thank" (+4%), "bitches" (-4%), "sucks" (-4%), "gorgeous" (+4%), "wonderful" (+4%), "family" (+4%), "sweet" (+4%), "sleep" (+2%), "friend" (+4%), "enjoying" (+4%), "gone" (-4%), "awesome" (+6%), "my" (-2%).
- Balance metric: -127 : +227 (indicating more words with positive shifts than negative shifts in the top 50).
- Inset plot (bottom left): Shows cumulative distribution of δh_avg values across all words (not just top 50), with x-axis labeled Σᵢ₌₁ʳ δh_avg,i and y-axis log-scaled from 10⁰ to 10⁴. The curve rises steeply then flattens, suggesting most words have small shifts, with a few large outliers.
- Text size legend: Gray square for T_ref, white line for T_comp (though not visually applied to bars, likely indicating relative font scaling based on shift magnitude).

Right Chart (T_comp: Beaumont, TX, h_avg = 5.88):
- Top-ranked word (rank 1): "lol" shows a very large positive shift (≈ +14%).
- Rank 2: "shit" shows a large negative shift (≈ -10%).
- Rank 3: "ass" shows a large negative shift (≈ -8%).
- Other notable shifts include: "damn" (-6%), "gone" (-6%), "no" (-4%), "bitch" (-4%), "haha" (+2%), "hell" (-4%), "me" (+6%), "great" (+4%), "dont" (-4%), "like" (+4%), "sleep" (+4%), "hurt" (-4%), "pissed" (-4%), "girl" (+4%), "stupid" (-4%), "mad" (-4%), "wait" (-4%), "awesome" (+4%), "happy" (+4%), "smoke" (-4%), "ugh" (-4%), "mama" (+4%), "funny" (+4%), "ugly" (-4%), "amazing" (+4%), "jail" (-4%), "mom" (+4%), "down" (-4%), "home" (+4%), "hate" (-4%), "you" (+4%), "hurting" (-4%), "bored" (-4%), "bitches" (-4%), "lied" (-4%), "cant" (-4%), "fucked" (-4%), "real

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000012_d6eb93a93d7cf698bd6f9fa7af8ba812ee7b2050078b7726586ade03aaef4a78.png)

[Figure Type]: Scatter plot with categorical x-axis and continuous y-axis, showing correlation coefficients between various demographic and socioeconomic variables and happiness.

**Detailed Explanation:**

This is a scatter plot (or dot plot) visualizing the correlation between multiple independent variables (categorized on the x-axis) and a dependent variable: “Correlation with happiness” (y-axis). The y-axis ranges from -0.8 to +0.8, indicating Pearson or Spearman correlation coefficients. Each vertical column represents one variable, with multiple dots stacked vertically to show individual data points (likely across different geographic units such as counties or states). A red ‘X’ marks the mean or median correlation for each group. Dashed horizontal lines at approximately ±0.15 indicate thresholds for statistical significance (p < 0.01), as annotated by arrows pointing to two specific groups.

**Legend Categories (X-axis labels, left to right):**
1. % families living below poverty line
2. % income less than $10,000
3. % female householder (no husband present) with family
4. % African-American
5. % work from home
6. % married
7. Med. household income
8. % with college degree
9. % white
10. % Norwegian ancestry

**Axis Labels:**
- Y-axis: “Correlation with happiness” — unitless, ranging from -0.8 to +0.8.
- X-axis: Categorical variables representing demographic and socioeconomic indicators.

**Quantitative Trends and Extremes:**
- Strongest positive correlations (>0.4): 
  - % white (~0.5)
  - % Norwegian ancestry (~0.45)
  - % married (~0.4)
- Strongest negative correlations (<-0.4):
  - % families living below poverty line (~-0.35)
  - % income less than $10,000 (~-0.35)
  - % African-American (~-0.35)
- Variables near zero correlation:
  - % work from home (~0.0)
  - Med. household income (~0.0)
  - % with college degree (~0.0)

**Statistical Significance Annotations:**
- Two arrows labeled “p-value = 0.01” point to:
  1. The cluster for “% families living below poverty line” and “% income less than $10,000” — indicating their negative correlations are statistically significant (below the lower dashed line).
  2. The cluster for “% white”, “% Norwegian ancestry”, and “% married” — indicating their positive correlations are statistically significant (above the upper dashed line).

**Visual Encoding:**
- Blue dots represent variables related to race/ethnicity or gender composition (e.g., % African-American, % female householder).
- Gray dots represent economic or educational variables (e.g., income, education, work-from-home).
- Red ‘X’ indicates central tendency (mean/median) for each group.
- Vertical stacking of dots suggests variability across observational units (e.g., counties).

**Key Takeaways:**
- Happiness correlates positively with being White, having Norwegian ancestry, and being married.
- Happiness correlates negatively with poverty, low income, and being African-American.
- Economic mobility indicators (income, education, remote work) show negligible correlation with happiness in this dataset.
- Statistical significance (p=0.01) is explicitly marked for the most extreme positive and negative correlations, reinforcing robustness of those associations.

The figure implies that structural and demographic factors — particularly race and marital status — are stronger predictors of happiness than economic or occupational variables in this analysis.

-0.8

Figure 11. Spearman correlations for 432 demographic attributes with happiness. The 8 groupings along the horizontal axis are for covarying attributes identified by agglomerative hierarchical clustering, independently of happiness. Crosses lie on the median of each cluster, and the dashed lines represent the 1% significance level. The two clusters which have medians that correlate significantly with happiness are colored blue. A complete list of the correlation of all attributes with happiness can be found in Appendix D in Appendix S1 (online) [19]. doi:10.1371/journal.pone.0064417.g011

We now change our resolution to a finer scale by focussing on cities rather than states. As an illustration of the resolution of the data set as well as our technique, we plot a tweet-generated map of a city, showing how average word happiness varies with location.

Figure 12. Correlation between education and use of the word 'cafe´'. The scatter plot shows the correlation between rate of occurrence of the word 'cafe´' and percentage of population with a bachelor's degree or higher in US cities during the calendar year 2011. The red line shows linear correlation while the reported r and p-values show the Spearman correlation. doi:10.1371/journal.pone.0064417.g012

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000013_6a141610fe0fa24ca2485cd5399e3fefe048ebb2731dd47f5326336fecf3826c.png)

[Figure Type]: Scatter plot with linear regression line

This figure is a scatter plot illustrating the relationship between two variables: the percentage of the population with a college degree (x-axis) and the occurrence of the word "cafe" per capita (y-axis). The data points are represented by blue dots, and a red line indicates the linear regression trend.

**Axis Labels and Units:**
- X-axis: "% population with college degree" (no specific unit, as it is a percentage)
- Y-axis: "Occurence of 'cafe' (per capita)" (no specific unit, as it is a rate per capita)

**Numerical Values and Trends:**
- Correlation coefficient (r): 0.481, indicating a moderate positive correlation between the two variables.
- P-value: 4.90 × 10^-23, which is extremely small, suggesting that the observed correlation is statistically significant.
- The scatter plot shows a general upward trend, with the red regression line sloping upwards from left to right. This indicates that as the percentage of the population with a college degree increases, the occurrence of the word "cafe" per capita also tends to increase.
- The data points are widely scattered around the regression line, indicating variability in the relationship. Some points lie significantly above or below the line, suggesting that other factors may also influence the occurrence of "cafe" per capita.

**Key Takeaways:**
- There is a statistically significant positive correlation between the percentage of the population with a college degree and the occurrence of the word "cafe" per capita.
- The moderate correlation coefficient suggests that while there is a relationship, it is not perfect, and other factors may play a role.
- The wide scatter of data points around the regression line indicates that the relationship is influenced by additional variables not captured in this analysis.

This figure provides a quantitative basis for understanding the association between educational attainment and the prevalence of "cafe" mentions in a given context, likely a corpus of text or social media data.

Table 1. Words showing strongest positive correlation with education.

| Word        |     r | p-value     |   havg (wi) |
|-------------|-------|-------------|-------------|
| cafe        | 0.481 | 4.9610 223  |        6.78 |
| pub         | 0.463 | 3.14610 221 |        6.02 |
| software    | 0.458 | 9.07610 221 |        6.30 |
| yoga        | 0.455 | 1.85610 220 |        7.04 |
| grill       | 0.433 | 1.78610 218 |        6.24 |
| development | 0.424 | 1.14610 217 |        6.38 |
| emails      | 0.419 | 2.87610 217 |        6.54 |
| wine        | 0.417 | 3.83610 217 |        6.42 |
| library     | 0.414 | 6.47610 217 |        6.48 |
| art         | 0.414 | 6.8610 217  |        6.60 |
| sciences    | 0.410 | 1.54610 216 |        6.30 |
| pasta       | 0.410 | 1.57610 216 |        6.86 |
| lounge      | 0.409 | 1.68610 216 |        6.50 |
| market      | 0.408 | 2.2610 216  |        6.28 |
| india       | 0.407 | 2.5610 216  |        6.42 |
| drinking    | 0.405 | 3.74610 216 |        6.14 |
| technology  | 0.405 | 3.76610 216 |        6.74 |
| forest      | 0.405 | 3.83610 216 |        6.68 |
| brunch      | 0.405 | 3.89610 216 |        6.32 |
| dining      | 0.403 | 4.92610 216 |        6.48 |
| supporting  | 0.399 | 1.1610 215  |        6.48 |
| professor   | 0.398 | 1.23610 215 |        6.04 |
| university  | 0.392 | 3.62610 215 |        6.74 |
| film        | 0.391 | 4.27610 215 |        6.56 |
| global      | 0.391 | 4.72610 215 |        6.00 |

Top 25 words with strongest positive Spearman correlation r to percentage of population with a Bachelors degree or higher (census table DP02-HC03-VC94) in 2011. Stop words with 4vhavgv6 have been removed from the list. Note the low p-values for all words, indicating strong statistical significance.

doi:10.1371/journal.pone.0064417.t001

In Figure 4 we plot tweets collected from the New York City area during 2011. Each point represents an individual tweet, and is colored by the happiness havg of the text T consisting of the N~200 LabMT words contained in the geotagged tweets closest to that location. We set a maximum threshold radius of r~500 meters within which to find other geotagged tweets around each point; if 200 LabMT words cannot be found within that radius then the point is colored black.

Several features can immediately be discerned in this purely tweet-generated map. Firstly, the spatial resolution reveals the outline of Manhattan, as well as Central Park, individual streets and bridges, and even airport terminals such as those at JFK and Newark airports at the lower right and center left of the figure respectively. Secondly, we can discern regions of higher and lower happiness: the Harlem and Washington Heights areas to the north appear relatively sad compared to the Downtown/Midtown area, as does the Waterfront, New Jersey area west of the southern tip of Manhattan. Similar tweet-generated maps for all 373 cities measured are presented in Appendix B in Appendix S1 (online) [19].

In Figure 5 we show a tweet-generated happiness map of the entire contiguous United States, where we have now used N~500 and r~10 km. We can clearly discern cities and the roads Top 25 words with strongest negative Spearman correlation r to percentage of population with a Bachelors degree or higher in 2011 (with stop words removed).

Table 2. Words showing strongest negative correlation with education.

| Word      |      r | p-value     |   havg (wi) |
|-----------|--------|-------------|-------------|
| me        | 20.393 | 3.26610 215 |        6.58 |
| love      | 20.389 | 6.51610 215 |        8.42 |
| my        | 20.354 | 1.97610 212 |        6.16 |
| like      | 20.346 | 6.04610 212 |        7.22 |
| hate      | 20.344 | 8.76610 212 |        2.34 |
| tired     | 20.343 | 1610 211    |        3.34 |
| sleep     | 20.341 | 1.27610 211 |        7.16 |
| stupid    | 20.328 | 8.55610 211 |        2.68 |
| bored     | 20.315 | 5.11610 210 |        3.04 |
| you       | 20.315 | 5.23610 210 |        6.24 |
| goodnight | 20.305 | 1.77610 29  |        6.58 |
| bitch     | 20.295 | 6.51610 29  |        3.14 |
| all       | 20.289 | 1.33610 28  |        6.22 |
| lie       | 20.285 | 2.24610 28  |        2.60 |
| mom       | 20.284 | 2.42610 28  |        7.64 |
| wish      | 20.271 | 1.05610 27  |        6.92 |
| talk      | 20.267 | 1.74610 27  |        6.06 |
| she       | 20.265 | 2.01610 27  |        6.18 |
| know      | 20.262 | 2.78610 27  |        6.10 |
| ill       | 20.259 | 4.11610 27  |        2.42 |
| dont      | 20.258 | 4.54610 27  |        3.70 |
| well      | 20.256 | 5.3610 27   |        6.68 |
| don't     | 20.255 | 5.8610 27   |        3.70 |
| give      | 20.255 | 5.84610 27  |        6.54 |
| friend    | 20.255 | 6.27610 27  |        7.66 |

doi:10.1371/journal.pone.0064417.t002

between them at this scale, and substantial variation in happiness across geographical regions. There is already an indication that some cities will be significantly less happy than others, particularly those in the southeastern United States, a conclusion which will be made more quantitative later. At a finer scale we can see that some coastal areas, particularly around the Florida peninsula and along the coast of North and South Carolina, are significantly happier than the regions immediately inland of them. We will see this again below in the word shifts for various oceanside cities. Finally, we remark upon one limitation of the present methodology by noting that the Mexican cities shown in Figure 5 appear far sadder than their counterparts to the north. This is due to the presence of Spanish words such as 'con' and 'sin', which while neutral in Spanish have been scored as negative English words in LabMT. At present the LabMT list is applicable only to English-language texts; future versions of the list will incorporate scores for languages other than English as well.

Next we calculate the happiness havg for each city in the census data set using equation (1), where the boundaries of a city are defined by the MAF/TIGER database, and each text T is formed by agglomerating all the words falling within that city. Figure 6 shows the distribution of happiness scores for all cities; as is to be expected for smaller samples, the range of values is slightly higher than that calculated for the states, extending over a range of more than 0.2 from the mean of havg~6:00. We remark that the distribution is skewed: there are more cities that are happier than the overall average, by 220 to 153.

Figure 13. Correlation between happiness and obesity. The scatter plot shows the correlation between havg and obesity level, as taken from the 2011 Gallup and Healthways survey. The red line is the straight line of best fit to the data, while the r value is the Spearman correlation coefficient for the data. doi:10.1371/journal.pone.0064417.g013

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000014_35e61f315a5f17f6f2cdf43ef19a0bc392840ccbc48ba371e2456bedfb48db6d.png)

[Figure Type]: Scatter plot with linear regression line

This figure is a scatter plot displaying the relationship between two variables: “Happiness” (on the y-axis) and “Obesity rate (%)” (on the x-axis). The plot includes:

- **Y-axis label**: “Happiness”, with numerical values ranging from 5.9 to 6.15, marked at intervals of 0.05.
- **X-axis label**: “Obesity rate (%)”, with numerical values ranging from approximately 14% to 38%, marked at intervals of 5%.
- **Data points**: Blue circular markers representing individual observations, scattered across the plot area.
- **Regression line**: A solid red line fitted through the data points, indicating a negative linear trend — as obesity rate increases, happiness tends to decrease.
- **Statistical annotations** in the lower-left corner:
  - Correlation coefficient: r = -0.339
  - P-value: p-value = 2.01 × 10⁻⁶

**Key quantitative trends**:
- The correlation coefficient r = -0.339 indicates a moderate negative linear association between happiness and obesity rate.
- The extremely small p-value (2.01 × 10⁻⁶) suggests that this correlation is statistically significant at conventional levels (e.g., α = 0.05), meaning it is unlikely to have occurred by chance.
- The regression line slopes downward from left to right, visually confirming the negative relationship: higher obesity rates are associated with lower happiness scores on average.
- Data points show considerable scatter around the regression line, indicating that while there is a discernible trend, other factors also influence happiness.

No title or legend categories are present in the figure. The plot does not include confidence intervals or error bars for the regression line or individual points. All numerical values shown are exact as labeled.

The figure is derived from a scientific or technical context, likely epidemiological or social science research, examining population-level associations between obesity prevalence and subjective well-being.

It is well known that city population sizes follow a power law distribution (see [20] and many others), which in conjunction with Figure 6 suggests that happiness decreases with city size. While we do find a slight negative correlation between happiness and the number of tweets gathered in each city, we in fact find that happiness more strongly negatively correlates with the number of tweets per capita, with Spearman correlation coefficient 20.558 and p-value less than 10 {16 , as shown in Figure 7.

The bar charts in Figures 8 and 9 show the average word happiness havg for the 15 happiest and 15 saddest cities in the contiguous United States, respectively. Using this method we identify Napa, California as the happiest city in the US with a score of 6.26, and Beaumont, Texas as the saddest city with a score of 5.83.

As was the case with our state happiness rankings, several cities that ranked both highly and lowly by our measure rank similarly in more traditional survey based efforts. For example, the 2011 Gallup-Healthways well-being survey [4] showed Boulder, Colorado as the city with the fifth highest well-being index composite score (and twelfth highest happiness score in our list), while Flint, Michigan had the second lowest and Montgomery, Alabama the 21st-lowest well-being index (compared to 8th lowest and 14th lowest happiness scores on our list). The overall Spearman correlation between the rankings using Gallup's well-being index and our measure is r~0:328, with p-value 7:73|10 {6 (a scatter plot is presented online in Appendix C in Appendix S1). Whereas our list uses only word frequencies in the calculation of havg, the Gallup-Healthways score is an average of six indices which measure life evaluation, emotional health, work environment, physical health, healthy behaviors, and access to basic necessities. We remark that our method is far more efficient to implement than a survey-based approach, and it provides a near real-time stream of information quantifying well-being in cities.

To investigate why the average word happiness varies across urban areas, we study the word shift graphs [10,11] for each city.

Table 3. Food-related words showing strongest positive and negative correlations with obesity.

| Word       |      r | p-value     | Havg(wi)   |
|------------|--------|-------------|------------|
| cafe       | 20.509 | 6.07610 214 | 6.78       |
| sushi      | 20.487 | 9.93610 213 | 5.40       |
| brewery    | 20.469 | 8.67610 212 | N/A        |
| restaurant | 20.448 | 8.93610 211 | 7.06       |
| bar        | 20.435 | 3.59610 210 | 5.82       |
| banana     | 20.434 | 3.77610 210 | 6.86       |
| apple      | 20.408 | 5.22610 29  | 7.44       |
| fondue     | 20.403 | 8.34610 29  | N/A        |
| wine       | 20.400 | 1.08610 28  | 6.42       |
| delicious  | 20.392 | 2.17610 28  | 7.92       |
| dinner     | 20.386 | 3.85610 28  | 7.40       |
| coffee     | 20.384 | 4.51610 28  | 7.18       |
| bakery     | 20.383 | 5.12610 28  | N/A        |
| bean       | 20.378 | 7.88610 28  | 5.80       |
| espresso   | 20.377 | 8.47610 28  | N/A        |
| cuisine    | 20.376 | 8.82610 28  | N/A        |
| foods      | 20.374 | 1.07610 27  | 7.26       |
| tofu       | 20.372 | 1.27610 27  | N/A        |
| brunch     | 20.368 | 1.79610 27  | 6.32       |
| veggie     | 20.364 | 2.46610 27  | N/A        |
| organic    | 20.361 | 3.13610 27  | 6.32       |
| booze      | 20.360 | 3.34610 27  | N/A        |
| grill      | 20.354 | 5.4610 27   | 6.24       |
| chocolate  | 20.351 | 6.77610 27  | 7.86       |
| #vegan     | 20.350 | 7.47610 27  | N/A        |
| mcdonalds  |  0.246 | 6.18610 24  | 5.98       |
| eat        |  0.241 | 8.22610 24  | 7.04       |
| wings      |  0.222 | 2.13610 23  | 6.52       |
| hungry     |  0.210 | 3.65610 23  | 3.38       |
| heartburn  |  0.194 | 7.37610 23  | N/A        |
| ham        |  0.177 | 1.45610 22  | 5.66       |

The top 25 food-related words only with strongest negative correlation to obesity level (top), and the 6 food-related words with positive correlation to obesity level and p-value less than 0.05 (bottom).

doi:10.1371/journal.pone.0064417.t003

These graphs show how the difference in happiness for two texts depends on differences in the underlying word frequencies. In Figure 10 we show the word shift graphs for Napa and Beaumont, as compared to the entire corpus of words collected for all urban areas during 2011. Word shift graphs for every city are presented in Appendix C in Appendix S1 (online) [19].

We observe some features of the graphs that are consistent with geography-for example the word 'beach' appears high on the list of words for coastal cities such as Santa Cruz, California or Miami, Florida. Overall, the main factor driving the relative happiness scores for each city appears to be the presence or absence of key words such as 'lol', 'haha' and its variants, 'hell', 'love', 'like' and the negative words 'no', 'don't', 'never' and 'wrong', as well as profanity.

Figure 14. Cross-correlations between word frequency distributions for 40 cities. The clustergram shows Cross-correlations between word frequency distributions for the 40 cities with highest word counts in 2011. Red signifies cities with similar word frequency distribution, while blue signifies cities with dissimilar word frequency distributions. doi:10.1371/journal.pone.0064417.g014

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Mitchell2013_artifacts/image_000015_382c6dfba7efe7516f19081f111429066f156e0684511a9dcdac75eaaf988741.png)

[Figure Type]: Heatmap with hierarchical clustering dendrograms

This figure is a correlation heatmap visualizing pairwise similarity (likely Pearson or Spearman correlation coefficients) among 40 U.S. cities, arranged in a square matrix. The diagonal elements are all 1.0 (perfect self-correlation), shown as dark red squares. Off-diagonal cells display color-coded correlation values ranging from approximately 0.82 (dark blue) to 1.0 (dark red), as indicated by the vertical color bar on the right.

**Axes and Labels:**
- Both x-axis (horizontal) and y-axis (vertical) list the same 40 U.S. cities, ordered identically to reflect the symmetric nature of the correlation matrix.
- City names include: Milwaukee, WI; Orlando, FL; Austin, TX; San Diego, CA; San Francisco, CA; Phoenix–Mesa, AZ; Minneapolis, MN; Tampa, FL; Denver–Aurora, CO; New York, NY; Seattle, WA; Portland, OR–WA; St. Louis, MO–IL; San Antonio, TX; Kansas City, KS; Boston, MA; Los Angeles, CA; Pittsburgh, PA; Cincinnati, OH; Indianapolis, IN; Chicago, IL; Miami, FL; Nashville, TN; Charlotte, NC–SC; Dallas, TX; Columbus, OH; Sacramento, CA; Richmond, VA; Washington, DC; Philadelphia, PA; Atlanta, GA; Cleveland, OH; Detroit, MI; Virginia Beach, VA; Houston, TX; Riverside, CA; Baltimore, MD; Memphis, TN; New Orleans, LA; Baton Rouge, LA.

**Color Scale and Quantitative Trends:**
- The color bar on the right indicates correlation values from 0.82 (lowest, dark blue) to 1.0 (highest, dark red).
- High correlations (>0.96, orange-red) appear in blocks corresponding to geographically proximate or culturally/economically similar city clusters.
- Low correlations (<0.88, cyan-blue) occur between distant or dissimilar cities — e.g., Milwaukee vs. New Orleans, or Miami vs. Minneapolis.
- Notable high-correlation clusters:
  - Northeast/Midwest: Boston, New York, Philadelphia, Washington, DC, Pittsburgh, Cleveland, Detroit show strong mutual correlations.
  - Southwest: Phoenix, San Diego, Las Vegas (not listed but implied regionally), Austin, San Antonio show moderate-to-high correlations.
  - South: Houston, Dallas, Atlanta, Miami, Charlotte, Nashville form a high-correlation block.
  - West Coast: San Francisco, Los Angeles, Seattle, Portland show elevated correlations.
- The heatmap reveals clear spatial and regional groupings, suggesting that cities within the same geographic or economic region exhibit more similar characteristics (e.g., cost of living, population growth, climate, industry mix) than those in different regions.

**Hierarchical Clustering Dendrograms:**
- Above the heatmap, two horizontal dendrograms (one for rows, one for columns — though they are identical due to symmetry) show hierarchical clustering based on correlation similarity.
- Three main clusters are visually demarcated by colored brackets:
  - Green bracket (leftmost): Includes Milwaukee, Orlando, Austin, San Diego, San Francisco, Phoenix–Mesa, Minneapolis, Tampa, Denver–Aurora, New York, Seattle, Portland, St. Louis, San Antonio, Kansas City, Boston, Los Angeles, Pittsburgh, Cincinnati, Indianapolis, Chicago, Miami, Nashville, Charlotte, Dallas, Columbus, Sacramento, Richmond, Washington, DC, Philadelphia, Atlanta, Cleveland, Detroit, Virginia Beach, Houston, Riverside, Baltimore, Memphis, New Orleans, Baton Rouge — wait, this is incorrect; actually, the green bracket only covers the first ~10 cities: Milwaukee through Denver–Aurora.
  - Blue bracket: Covers New York through Kansas City — roughly 10 cities.
  - Red bracket: Covers Boston through Atlanta — roughly 15 cities.
  - Purple bracket: Covers Detroit through Baton Rouge — roughly 5 cities.
- These clusters correspond to geographic regions:
  - Green: Upper Midwest / Pacific Northwest / some West Coast outliers.
  - Blue: Northeast / Great Lakes / Upper Midwest.
  - Red: Southeast / Mid-Atlantic / South Central.
  - Purple: Deep South / Gulf Coast.

**Key Takeaways:**
- The heatmap effectively visualizes regional homogeneity in urban characteristics across the U.S.
- Correlation strength decreases with geographic distance, supporting the hypothesis that proximity drives similarity in urban metrics.
- Outliers exist: e.g., New York shows high correlation with Boston and Philadelphia but lower with Miami or Minneapolis.
- The dendrogram structure confirms that hierarchical clustering based on correlation yields interpretable regional groupings.
- No units are provided for the

## 2 Correlating Word Usage with Census Data

The word shifts of Figure 10 demonstrate how word usage varies with location, as well as the importance of studying the individual words that go in to the calculation of averaged quantities such as the word happiness havg. We therefore now examine in greater detail how happiness and word usage relate to underlying social factors.

We first focus on how the average happiness havg correlates with different social and economic measures. To do this we took data from the 2011 American Community Survey 1-year estimates, specifically tables DP02 through DP05 covering selected social characteristics, economic characteristics, housing characteristics and demographic and housing estimates. These tables contained 508 different categories for all cities, from which we removed the categories with data on less than 75% of all cities, leaving 432 different categories for correlation with happiness.

In Figure 11 we show the Spearman correlation between happiness and each demographic attribute for all 373 cities. Each point in the graph represents one of the 432 attributes considered; a table listing each demographic and its correlation with happiness is presented in Appendix D in Appendix S1 (online) [19]. The groupings into columns were made independently of happiness values, by performing complete-link clustering using a hierarchical cluster tree on the table of census attributes for all cities [21]. The 8 clusters found are not unique and depend on the distance threshold used, however they give some indication of which attributes covary. Only two groups show a large number of attributes which significantly correlate (below p~0:01) with happiness; these are shown in blue (with red crosses specifying the median attribute). These two groups might be broadly characterized as representing high socioeconomic and low socioeconomic status respectively, with many of the attributes in the high socioeconomic status group positively correlating with happiness, and anti-correlating for the low socioeconomic status group.

To further understand what drives this correlation of certain demographics with happiness, we now investigate how each word from the LabMT list correlates with each census attribute. To do this we first normalize the word counts in each urban area by the total number of tweets collected in each city, and then for each word calculate the Spearman correlation r between normalized frequency and census attribute for all cities. For example, the scatter plot in Figure 12 shows that the normalized frequency of occurrence of the word 'cafe´' shows a strong positive correlation with the percentage of the population with a bachelors degree or higher. The Spearman correlation between the two is r~0:481 with p-value 4:90|10 {23 , indicating strong correlation.

We present lists showing the correlation of each LabMT word with every demographic attribute in Appendix D in Appendix S1 (online) [19]. Taking the percentage of population with a bachelors degree or higher as a representative example, Tables 1 and 2 show the top 25 words which exhibit the highest positive and negative correlations respectively with this attribute. We note that the positive correlations in Table 1 are much stronger than the negative correlations in Table 2; a similar asymmetry appears in many of the tables in Appendix D in Appendix S1. The results show that longer words such as 'software', 'development' and 'emails' correlate strongly with high levels of education, while the words which correlate negatively with education are generally shorter, with no words longer than two syllables appearing in the list. Furthermore, many of the words such as 'love', 'talk' and 'mom' appearing in Table 2 are family- or relationship-oriented, while the words in Table 1 are generally more employmentoriented, and suggest more complex and abstract intellectual themes. It may be postulated that this is a reflection of the social processes occurring in urban areas characterized by low and high education rates, respectively.

The technique applied here is not limited only to census data. As an example of a different use of the corpus, we now correlate word use to obesity at the metropolitan level. For this study we take obesity levels from the Gallup and Healthways 2011 survey [22], and metropolitan areas as defined by the U.S. Office of Management and Budget's Metropolitan Statistical Areas (MSAs) [23]. These MSAs are generally two to three times larger in area than the TIGER urban area census boundaries, and the Gallup obesity survey was only for the 190 largest-population areas. The obesity data set therefore contains fewer small cities than the TIGER census set does, particularly in the Midwest. We collected more than 10 million tweets from these 190 MSAs, corresponding to just over 80 million words during 2011.

Performing the same analysis as for the attributes in Figure 11, in Figure 13 we show the relationship between happiness and obesity for the 190 MSAs included in the Gallup survey. We find that happiness generally decreases as obesity increases, with the third happiest city in this set (Boulder, Colorado) corresponding with the lowest obesity rate (12.1%) and the saddest city (Beaumont, Texas, as found previously) corresponding with the fifth highest obesity rate (33.8%). We calculate a Spearman correlation coefficient (r~{0:339 with p-value 2:01|10 {6 ) which indicates statistically significant negative correlation between obesity and happiness.

As we did for the census data, we also correlate the abundance of each individual word in the LabMT list to obesity levels in the 190 cities surveyed. From this list we extract words that are clearly food-related, and in Table 3 present those which most most strongly correlate (both negatively and positively) with obesity. Note that we are including stop words for which 4vhavg(wi)v6 in these lists. Coffee-related words such as 'cafe´', 'coffee', 'espresso' and 'bean' feature prominently in the list, and many of the words refer to eating at restaurants-'sushi', 'restaurant', 'cuisine' and 'brunch', for example. As we might expect such words to correlate with wealth, this suggests a correlation between obesity and poverty, a claim which we note remains contentious in the medical literature (for example, supported in [24,25], and refuted in [26]).

Conversely, only 6 food-related words significantly positively correlate with obesity with p-values less than 0.05 (note again the asymmetry in the number of words which positively and negatively correlate with obesity). The fast food chain 'mcdonalds' correlates most strongly, and the foods 'wings' and 'ham' both appear. Unlike in the low-obesity word table, words describing a desire for food-'eat' and 'hungry'-as well as the negative reaction of 'heartburn' to overeating, both appear on the list. In Appendix A in Appendix S1 we show tables listing the food-related words which show the least correlation with obesity (Tables S2 and S3 in Appendix S1), as well as the top 25 words (food-related or not) from the LabMT list that correlate and anti-correlate with obesity (Table S4 in Appendix S1). The full list of LabMT words and their correlations with obesity can be found in Appendix E in Appendix S1 (online) [19].

The above analysis demonstrates that different cities have unique characteristics. We now ask whether cities can be sorted into groups based solely upon similarities in their word distributions. Bettencourt et al. [27] used data on the economy, crime and innovation to characterize cities; here we use a similar methodology except with word frequency data to uncover so-called 'kindred' cities.

We group the top 40 cities with highest total word counts in 2011 by calculating the linear correlation between word frequency vectors f as we did in Figure 3. The resulting cross-correlation matrix is shown in Figure 14, with red signifying strong correlation between cities. Firstly we note that all cities show similar word frequency distributions, with all correlations being higher than r~0:8. As was the case for the states (see Figure 3), we see one clear large group of strongly correlated cities emerge in the lower right corner, with a smaller distinct cluster appearing at the top left. Perhaps uniquely, these groupings are defined solely by similarities in word usage between cities, rather than by geography or economic indicators.

We cluster cities using an agglomerative hierarchical method with average linkage clustering [21], as shown in the dendrogram at the top of Figure 14, and highlight the 4 clusters with lowest linkage threshold using different colors. As one might expect, some cities that are geographically nearby are grouped together. Notable examples are the Southern cities of Baton Rouge, New Orleans and Memphis in the lower right of the plot, as well as the Californian cities of San Diego and San Francisco at top left. However, this pattern does not hold for all cities; while there is the suggestion of a north/south grouping between the two clusters at the top left and the two at the bottom right, some cities such as Austin and Tampa in the south and Detroit and Philadelphia in the north go against this trend. The cities of Cleveland and Detroit are the most alike in word use, having a cross-correlation of r~0:995, while Austin and Baton Rouge are the most dissimilar with a cross-correlation of r~0:813. Indianapolis is the city with highest average correlation to the word use in other cities (r~0:961), while Minneapolis shows the most unique word use on average, with r~0:884.

## Discussion

In this paper we have examined word use in urban areas in the United States, using a simple mathematical method which has been shown to have great flexibility, sensitivity, and robustness. We have used this tool to map areas of high and low happiness and score individual states and cities for average word happiness. In order to understand in greater detail how word usage influences happiness, we used word shift graphs to find the words which produced the greatest difference between the happiness scores of each individual city and the average for the entire US, and socioeconomic census data to attempt to explain the usage of certain words. A significant driver of the happiness score for individual cities was found to be frequency of profanity; we believe that future studies of regional variation in swear word use or 'geoprofanity' could help explain geographical differences in happiness. Indeed, swearing has previously been found to be a predictor of large-scale protests and social uprisings in Iran [28].

Happiness within the US was found to correlate strongly with wealth, showing large positive correlation with increasing household income and strong negative correlation with increasing poverty. This is consistent with the first part of the 'Easterlin paradox' [29], that within countries at a given time happiness consistently increases with income. The second part of the paradox is that while personal wealth has been observed to consistently increase over time, happiness has tended to decrease in both developed and developing countries [29,30]. A previous result using our hedonometer method showing a decline in happiness over the 2009-2011 period (see Figure 3 of [11]) is consistent with this finding. The relationship between wealth and happiness is still highly debated; recent works by Stevenson and Wolfers [31] claim to show a direct correlation between gross

## References

1. Bettencourt LMA, Lobo J, Helbing D, Kuhnert C, West GB (2007) Growth, innovation, scaling, and the pace of life in cities. Proceedings of the National Academy of Sciences 104: 7301-7306.
2. Jacobs J (1961) The Death and Life of Great American Cities. New York: Vintage Books, 458 p.
3. Sachs JD, Layard R, Helliwell JF (2012) World Happiness Report. Technical report, Columbia University/Canadian Institute for Advanced Research/ London School of Economics.
4. Gallup-Healthways (2012) State of well-being 2011: City, state and congressional district wellbeing reports. Technical report, Gallup Inc. Available: http://www. well-beingindex.com/files/2011CompositeReport.pdf.
5. Gallup-HealthwaysWell-Being Index. Available: http://www.well-beingindex. com/. Accessed February 2013.
6. Beaumont J, Thomas J (2012) Measuring National Well-being - Health. Technical Report July, UK Office for National Statistics.
7. Randall C (2012) Measuring National Well-being - Where we Live - 2012. Technical Report July, UK Office for National Statistics.

domestic product and subjective well-being across countries, while Di Tella and MacCulloch [32] in the same year argue that the Easterlin paradox is in fact exacerbated if economic variables other than just income are considered.

We also observed that happiness anticorrelates significantly with obesity. A similar link between obesity and happiness has previously been reported [33], particularly for individuals who report low self control [34]. However, as some authors point out, the presence of chronic illnesses accompanying obesity can confound the link between obesity and psychological well-being [35], and indeed an inverse relationship between weight and depression has been found in some studies [36]. We remark that it should be possible to use techniques such as those described here to mine social network data for real-time surveying. For example, the potential for identifying areas with high obesity based solely on word use is significant.

There are a number of legitimate concerns to be raised about how well the Twitter data set can be said to represent the happiness of the greater population. Roughly 15% of online adults regularly use Twitter, and 18-29 year-olds and minorities tend to be more highly represented on Twitter than in the general population [37]. Furthermore, the fact that we collected only around 10% of all tweets during the calendar year 2011 means that our data set is a non-uniform subsample of statements made by a non-representative portion of the population.

In this work we have only scratched the surface of what is possible using this particular dataset. In particular, we have not examined whether or not these methods have any predictive power-future research could look at how observed changes in the Twitter data set, as measured using the hedonometer algorithm, predict changes in the underlying social and economic characteristics measured using traditional census methods. In particular, we plan to revisit this study when census data for 2012 becomes available to investigate how changes in demographics across urban areas is reflected in happiness as measured by word use.

## Supporting Information

Appendix S1 Appendices.

(PDF)

## Author Contributions

Conceived and designed the experiments: LM MRF KDH PSD CMD. Performed the experiments: LM MRF KDH. Analyzed the data: LM MRF KDH PSD CMD. Wrote the paper: LM. Edited the manuscript: LM PSD CMD.

8. Lancy A, Gruen N (2013) Constructing the Herald/Age - Lateral Economics Index of Australia's Wellbeing. Australian Economic Review 46: 92-102.
9. Amazon Mechanical Turk Service. Available: https://www.mturk.com/mturk/ welcome. Accessed February 2013.
10. Dodds PS, Danforth CM (2009) Measuring the Happiness of Large-Scale Written Expression: Songs, Blogs, and Presidents. Journal of Happiness Studies 11: 441-456.
11. Dodds PS, Harris KD, Kloumann IM, Bliss CA, Danforth CM (2011) Temporal patterns of happiness and information in a global social network: Hedonometrics and Twitter. PLoS ONE 6: e26752.
12. US Census Bureau Geography Division. 2010 Census TIGER/Line Shapefiles. Available: http://www.census.gov/geo/www/tiger/tgrshp2010/tgrshp2010. html. Accessed February 2013.
13. Kloumann IM, Danforth CM, Harris KD, Bliss CA, Dodds PS (2012) Positivity of the English language. PLoS ONE 7: e29484.
14. Frank MR, Mitchell L, Dodds PS, Danforth CM (2013) Happiness and the patterns of life: A study of geotagged tweets. arXiv, Available: http://arxiv.org/ abs/1304.1296.

15. Oswald AJ, Wu S (2010) Objective confirmation of subjective measures of human well-being: Evidence from the U.S.A. Science 327: 576-9.
16. Oswald AJ, Wu S (2011) Well-Being across America. Review of Economics and Statistics 93: 1118-1134.
17. Institute for Economics and Peace (2011) United States Peace Index 2011. Technical report, Institute for Economics and Peace. Available: http://www. visionofhumanity.org/info-center/us-peace-index/.
18. United Health Foundation (2011) America's Health Rankings: A call to action for individuals and their communities. Technical report, United Health Foundation. Available: http://www.americashealthrankings.org/Reports.
19. Supplementary material for this article is available online at http://www.uvm. edu/storylab/share/papers/mitchell2013a/.
20. Zipf GK (1949) Human behavior and the principle of least effort. Reading, MA: Addison-Wesley.
21. Jain A, Murty M, Flynn P (1999) Data clustering: A review. ACM computing surveys 31: 264-323.
22. Witters D (2013) More than 15% obese in nearly all U.S. metro areas. Available: http://www.gallup.com/poll/153143/obese-nearly-metro-areas.aspx. Accessed February 2013.
23. US Census Bureau Demographic Internet Staff. Metropolitan and Micropolitan Statistical Areas. Available: http://www.census.gov/population/metro/. Accessed February 2013.
24. Levine JA (2011) Poverty and obesity in the U.S. Diabetes 60: 2667-8.
25. Hruschka DJ (2012) Do economic constraints on food choice make people fat? A critical review of two hypotheses for the poverty-obesity paradox. American Journal of Human Biology 24: 277-85.
26. Chang VW, Lauderdale DS (2005) Income disparities in body mass index and obesity in the United States, 1971-2002. Archives of Internal Medicine 165: 2122-8.
27. Bettencourt LMA, Lobo J, Strumsky D, West GB (2010) Urban scaling and its deviations: revealing the structure of wealth, innovation and crime across cities. PLoS ONE 5: e13541.
28. Elson SB, Yeung D, Roshan P, Bohandy SR, Nader A (2012) Using social media to gauge Iranian public opinion and mood after the 2009 election. Technical report, The RAND Corporation.
29. Easterlin RA (1974) Does economic growth improve the human lot? Some empirical evidence. Journal of Economic Behavior and Organization 27: 35-47.
30. Easterlin RA, McVey LA, Switek M, Sawangfa O, Zweig JS (2010) The happiness-income paradox revisited. Proceedings of the National Academy of Sciences of the United States of America 107: 22463-8.
31. Stevenson B, Wolfers J (2008) Economic Growth and Subjective Well-Being: Reassessing the Easterlin Paradox. Brookings Papers on Economic Activity 39: 1-102.
32. Di Tella R, MacCulloch R (2008) Gross national happiness as an answer to the Easterlin Paradox? Journal of Development Economics 44: 22-42.
33. Fontaine KR, Cheskin LJ, Barofsky I (1996) Health-related quality of life in obese persons seeking treatment. The Journal of Family Practice 43: 265-270.
34. Stutzer A (2007) Limited self-control, obesity and the loss of happiness. Technical Report 2925, University of Basel - Department of Business and Economics; Institute for the Study of Labor (IZA). Available: http://papers.ssrn. com/sol3/papers.cfm?abstract\_id = 1001413.
35. Doll HA, Petersen SE, Stewart-Brown SL (2000) Obesity and physical and emotional well-being: associations between body mass index, chronic illness, and the physical and mental components of the SF-36 questionnaire. Obesity Research 8: 160-70.
36. Palinkas LA, Wingard DL, Barrett-Connor E (1996) Depressive symptoms in overweight and obese older adults: A test of the ''jolly fat'' hypothesis. Journal of Psychosomatic Research 40: 59-66.
37. Smith A, Brenner J (2012) Twitter Use 2012. Technical report, Pew Research Institute. Available: http://pewinternet.org/Reports/2012/Twitter-Use-2012. aspx.