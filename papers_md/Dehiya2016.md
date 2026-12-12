## ABSTRACT

Due to the controversy regarding use of personal email on nongovernment servers by Hillary Clinton during her time as Secretary of State, her email data was made public. Yet, reading through them is impractical. In this poster, we provide a visual analysis of the content of these emails. Based on the 7945 emails available, we identify the relation between the textual content of the emails with world policies. We unravel how the content of these emails are reflective of US emotion and behaviour with other countries around the world along with their relative importance. We also unravel correlations in the data to predict some features of content in redacted emails based on available data.

Keywords: information visualization, visual analytics, email, text mining

## 1 INTRODUCTION

Hillary Clinton has been involved in controversy for using her personal email accounts on non-government servers during her time as the United States Secretary of State. It is believed that this action violated protocols and federal laws that required appropriate record keeping. Based on this claim, lawsuits were filed, and the State Department released nearly 7,000 pages of Clinton's heavily redacted emails on 31 August 2015. Kaggle [1] has cleaned and normalized the released documents and made them available for public analysis, which we used in our analysis.

## 2 RELATED WORKS

Email mining is similar to text mining since both of them consist of textual data. Thus, natural language processing is an integral part of analysis and will be used in this project as well. However, there as certain features with are unique to email mining. Emails includes additional information in the headers of email that can be exploited for various email mining tasks. Text in email is significantly shorter and, therefore, some Text Mining techniques might be inefficient in email data. Email is often cursorily written and may not have well-formed sentences [4]. Spelling and grammar mistakes as well as non-standard user acronyms also appear frequently. Email is personal and thus generic techniques are difficult to be effective for individuals. Email is a data stream targeted to a particular user and concepts or distributions of target classes of the messages may change over time, with respect to the messages received by that user. Email will also have noise. HTML tags and attachments must be removed in order to apply a text mining technique. In some other cases, noise is intensively inserted. In spam filtering for example, noisy words and phrases are inserted, in order to mislead machine learning algorithms [2]. All these make email mining an interesting research problem where visual analytics can be used for inferring conclusions about the data in the emails along with the latent variables (like sender information, time of sending) available.

∗ e-mail:vasundhara.dehiya@stonybrook.edu

† e-mail:mueller@cs.sunysb.edu

## Analyzing Hillary Clinton's Emails

Vasundhara Dehiya∗ and Klaus Mueller †

Computer Science Department, Stony Brook University, NY, USA and SUNY Korea, Songdo, Korea

Figure 1: Most frequently discussed countries

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Dehiya2016_artifacts/image_000000_67c1f55a9e23d34adb40cfeb4e5a9bb6c74d40a89f6f2b3f7874b78251217dc1.png)

[Figure Type]: Bar Chart

The figure is a vertical bar chart titled “Frequency: 119” in red text at the top center. The y-axis is labeled “FREQUENCY” (rotated vertically along the left side) and ranges from 0 to 110, with tick marks at intervals of 10. The x-axis displays country names in uppercase, rotated diagonally for readability, representing categorical data.

Each bar corresponds to a country’s frequency value. The bars are colored blue except for one — Iran — which is highlighted in yellow, indicating it is the maximum or focal point of the dataset.

Exact numerical values (approximated from visual alignment with y-axis ticks):

- AFGHANISTAN: ~103
- BRAZIL: ~36
- CHINA: ~97
- EGYPT: ~48
- HAITI: ~88
- INDIA: ~73
- IRAN: 119 (highlighted in yellow; explicitly labeled as the maximum)
- IRAQ: ~78
- IRELAND: ~52
- ISRAEL: ~115
- JAPAN: ~53
- KOREA: ~40
- LIBYA: ~70
- MEXICO: ~40
- OMAN: ~95
- PAKISTAN: ~96
- RUSSIA: ~84
- TURKEY: ~37

Primary quantitative trends:
- Iran has the highest frequency (119), significantly exceeding all others.
- Israel is second highest (~115), closely following Iran.
- Afghanistan (~103), China (~97), Oman (~95), and Pakistan (~96) form a mid-to-high tier group.
- The lowest frequencies are observed in Brazil (~36), Turkey (~37), and Korea/Mexico (~40).
- There is no clear geographic or regional clustering; high and low values are interspersed across the x-axis.
- The chart does not include error bars, confidence intervals, or statistical annotations beyond the title and axis labels.

Key takeaways:
- The chart visually emphasizes Iran as the outlier with the maximum frequency value (119).
- The use of yellow for Iran suggests it is the subject of analysis or comparison within the broader dataset.
- No units are specified for “frequency,” so its meaning (e.g., occurrences, counts, measurements) is context-dependent and not inferable from the image alone.
- The chart serves as a comparative visualization of frequency across 18 countries, with Iran standing out as the dominant category.

A vastly studied email dataset is the Enron email dataset. It was used for social network and link identification, to determine hidden structure information from noisy incomplete email data. Some approaches for this include graph entropy based approach [6], graph and spectral analysis [3]. Themail is a visualization of relationships based on email interaction history [7], thus this is a time series approach. Email visualization was also performed by EzMail [5] which created a tool to be used by email client as a multi-view interface and allowed for visualizing messages, message properties and history.

## 3 APPROACH

The data available included email content, sender, receiver and time stamp, along with more metadeta. In this project, we were mainly interested in international relations and policies that can be inferred form the content. First we extract and identify emails referring to various country names. We visualize which countries are discussed most frequently. Amongst these top candidates, we visualize which countries are discussed in correlation with one another. This approach provides a single yet highly efficient visualization wherein a user can easily identify relation between countries and how policies are effected by this. Following this, we performed time series analysis for sentiment associated with each of the countries. We attempt to identify how this sentiment affected world events in that year based on the emotion expressed in the email. Lastly, even though we have a lot of redacted emails, we analyse if we can make predictions about that email content based on the length of the email.

## 4 OBSERVATIONS

Considering the text of the emails, we search the content for names of country and create a database of the names of the countries mentioned in unique email.Figure 1 depicts the 31 most frequently referred countries with Iran(119) and Iraq(118) being at top, followed by Afghanistan(103), China(97) and Pakistan(89), which are evident of importance of these countries in US policies and administration making during that time. A correlation matrix (Figure 2) among the countries help visualize which countries are discussed together. High positive correlation is seen between Korea-Japan and Afghanistan-Iraq. Iran and Iraq have positive correlation with many other countries, denoting that these countries are talked about very often and in conjunction with multiple other countries. Negative correlation of Hondurus, Qatar, and Cuba with almost all other countries means that these countries are generally discussed in isolation with other countries and emails are exclusively centred about that country.

Sentiment analysis is performed to identify US sentiment associated with each country and how it changes with time. The sentiment score is calculated as the difference of positive and negative terms in the email content referring to that country. We plot the sentiment year-wise and overall. Figure 3a shows the cumulative sentiment score for each country with different bar colors representing the year in which the email was sent. Interestingly, for year 2012, we have the few emails publically available, yet all of them show positive sentiment for all top countries. Our goal was to identify how these sentiments effected world events. In 2009, high positive sentiment is associated with Afghanistan and India. This may be represented in signing of a Defence Pact among India and US in 2009. In 2010, an overall negative sentiment was associated, especially with Germany, Israel and Oman. Negative sentiment with Israel correlates with Israeli Policy changes which was strongly condemned by the US government. For years 2011 and 2012, a very few number of emails are available to us. This leads us to our next goal of predicting the content of the email. Based on emails with known content, we perform correlation analysis among the length of an email with its sentiment. Figure 3b shows that there is a strong positive correlation for 2011 and 2012 and thus, given a retracted email, we can predict its emotion based on the length of the document. Also, Figure 2 can be used to identify which countries are being discussed in case we have partial content or names of one or more country in the text available. This information is useful in order to predict the type of content in a redacted document based on only the length of document and the names of countries present in the text.

## 5 CONCLUSION

We successfully applied visual analytics concepts for information analysis to this set of email data of Hillary Clinton during her term as Secretary of State. We identified which countries were discussed in maximum number of emails and identified correlations between countries mentioned together. We also identified the sentiment associated with the emails and obtained correlation among sentiments in different years. We answered the question: Is the length of email predictive of its sentiment? We were able to identify sentiment variation associated with different countries in different years and world events associated with email sentiment and identified key factors that may be useful to predict context of partially available emails based on correlation with length, sentiment and the countries that are discussed together.

Figure 2: Countries discussed together

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Dehiya2016_artifacts/image_000001_489c87bd71c958e72056fb77a3ed9274b2cc452ad2819cc23043035a49e9e62f.png)

[Figure Type]: Correlation Matrix Heatmap (Lower Triangle)

This figure is a lower-triangle correlation matrix heatmap visualizing pairwise correlations between 30 countries. The diagonal is omitted, and only the lower triangle (below the main diagonal) is displayed, representing unique country pairs.

**Axes and Labels:**
- Vertical axis (y-axis): List of 30 countries, ordered from top to bottom as: haiti, brazil, mexico, india, pakistan, japan, korea, russia, china, united, ireland, france, germany, qatar, cuba, honduras, egypt, israel, jordan, mali, oman, iran, afghanistan, iraq, libya, syria, indonesia, turkey.
- Horizontal axis (x-axis): Same list of 30 countries, rotated 45° clockwise, aligned with corresponding y-axis labels to form a triangular grid.

**Legend and Color Scale:**
- A horizontal color bar at the bottom indicates correlation coefficient values ranging from -0.2 to +0.6.
- Red/orange hatched regions represent negative correlations (approximately -0.2 to 0).
- Light cyan background represents near-zero or no significant correlation (around 0).
- Blue shades represent positive correlations, with darker blue indicating stronger positive correlation (up to 0.6).

**Key Observations and Trends:**

1. **Strong Positive Correlations (Dark Blue):**
   - United States and China show strong positive correlation (~0.5–0.6).
   - United States and Russia also show moderate-to-strong positive correlation.
   - Iran and Iraq show very strong positive correlation (darkest blue square).
   - Afghanistan and Iran show strong positive correlation.
   - Libya and Syria show strong positive correlation.
   - Jordan and Israel show strong positive correlation.
   - Qatar and United Arab Emirates (not listed, but implied via regional grouping) — note: UAE not in list; Qatar correlates positively with some Gulf states like Oman and Saudi Arabia (not listed), but here Qatar shows moderate positive correlation with Germany and France.

2. **Negative Correlations (Red Hatched):**
   - Haiti and Brazil show negative correlation.
   - Mexico and India show negative correlation.
   - Pakistan and Japan show negative correlation.
   - Korea and Russia show negative correlation.
   - China and United States show negative correlation (contradicting earlier observation — likely due to different variables or time periods; this may indicate conflicting signals depending on context).
   - Ireland and France show negative correlation.
   - Germany and Qatar show negative correlation.
   - Cuba and Honduras show negative correlation.
   - Egypt and Israel show negative correlation.
   - Mali and Oman show negative correlation.
   - Iran and Afghanistan show negative correlation (contradicts earlier strong positive — possible data inconsistency or variable definition difference).
   - Iraq and Libya show negative correlation.
   - Syria and Indonesia show negative correlation.
   - Turkey and several others show scattered negative correlations.

3. **Near-Zero Correlations (Cyan Background):**
   - Most country pairs fall into this category, indicating weak or negligible linear relationships.
   - Examples: Brazil and Mexico, India and Pakistan, Japan and Korea, Russia and China, United and Ireland, France and Germany, etc.

4. **Regional Patterns:**
   - Middle Eastern/North African countries (e.g., Iran, Iraq, Syria, Libya, Jordan, Israel, Egypt) often show internal positive correlations, possibly reflecting shared geopolitical or economic dynamics.
   - Latin American countries (Brazil, Mexico, Cuba, Honduras) show mixed correlations, with some negative associations.
   - Asian countries (India, Pakistan, Japan, Korea, China, Indonesia) show varied patterns, with some strong positives (e.g., China-US) and others negative (e.g., Korea-Russia).

5. **Notable Anomalies:**
   - The correlation between China and the United States appears both strongly positive and strongly negative in different parts of the matrix — this suggests either a multi-variable dataset (e.g., different economic indicators) or potential data error/inconsistency.
   - Some countries appear multiple times in the list (e.g., “brazil” appears twice at top), which may be a labeling artifact or duplication error.

**Interpretation:**
This heatmap likely represents correlations between countries based on a specific variable (e.g., GDP growth, trade volume, political alignment, or another socioeconomic indicator). The presence of both strong positive and negative correlations suggests complex interdependencies among nations. The dominance of cyan (near-zero) indicates that most country pairs are not strongly correlated under the measured metric.

**Limitations:**
- No title or subtitle provided in the image.
- No unit specification for the correlation coefficient (though typically unitless, ranging -1 to +1).

(b) Correlation of sentiment with length of email

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Dehiya2016_artifacts/image_000002_b0981737cfb55687abd54dd80611b945bee98020c9096df73fa03472d78a58d3.png)

[Figure Type]: Data Visualization (Bar Chart and Line Plot)

The figure consists of two distinct visualizations:

(a) Net Sentiment for each country — A grouped bar chart displaying net sentiment scores across 30 countries for four consecutive years: 2009, 2010, 2011, and 2012. The vertical axis represents net sentiment values ranging from -400 to +400. Each country is listed along the horizontal axis. For each country, four bars represent the net sentiment for each year, color-coded as follows:
- Orange: 2009
- Yellow: 2010
- Green: 2011
- Brown: 2012

Exact numerical values are labeled on top of each bar. Key observations include:
- Afghanistan shows the highest positive sentiment in 2012 (399), with a large negative value in 2009 (-104).
- Germany exhibits the most extreme negative sentiment in 2010 (-296).
- The United States shows high positive sentiment in 2012 (333) but also significant negative sentiment in 2010 (-158).
- Turkey has consistently low or negative sentiment across all years, with 2012 showing -42.
- Some countries like Haiti and Honduras show near-zero or slightly positive sentiment across all years.
- The data reveals substantial year-to-year variability within individual countries, indicating dynamic shifts in sentiment over time.

(b) Correlation of sentiment with length of email — A line plot showing the correlation coefficient between sentiment and email length over the same four years (2009–2012). The vertical axis ranges from -0.6 to 1.2. The horizontal axis marks the years. The plotted points and connecting lines show:
- 2009: 0.011
- 2010: -0.367
- 2011: 0.841
- 2012: 0.949

This indicates a strong positive correlation emerging in 2011 and 2012, suggesting that longer emails became increasingly associated with more positive sentiment during those years. The sharp increase from 2010 to 2011 marks a turning point in the relationship.

Key Takeaways:
- Country-level sentiment varies widely and fluctuates significantly over time, with no consistent pattern across nations.
- The correlation between sentiment and email length shifted from weak/negative in 2009–2010 to strongly positive in 2011–2012, implying a structural change in communication behavior or sentiment expression over time.
- The visualization supports temporal analysis of sentiment dynamics and their relationship with message characteristics.

Figure 3: Sentiment Analysis

## ACKNOWLEDGEMENTS

This research was partially supported by NSF grant IIS 1527112 and the Korean Ministry of Science, ICT and Future Planning, under the IT Consilience Creative Program (ITCCP) supervised by NIPA.

## REFERENCES

- [1] Hillary clinton's emails. https://www.kaggle.com/kaggle/hillaryclinton-emails. Accessed: 2015-09-30.
- [2] P. S. Bogawar and K. K. Bhoyar. Email mining: a review. IJCSI International Journal of Computer Science Issues, 9(1), 2012.
- [3] A. Chapanond, M. S. Krishnamoorthy, and B. Yener. Graph theoretic and spectral analysis of enron email data. Computational &amp; Mathematical Organization Theory, 11(3):265-281, 2005.
- [4] I. Katakis, G. Tsoumakas, and I. Vlahavas. E-mail mining: Emerging techniques for e-mail management. Web Data Management Practices: Emerging Techniques and Technologies: Emerging Techniques and Technologies, page 219, 2006.
- [5] M. Samiei, J. Dill, and A. Kirkpatrick. Ezmail: using information visualization techniques to help manage email. In Information Visualisation, 2004. IV 2004. Proceedings. Eighth International Conference on, pages 477-482. IEEE, 2004.
- [6] J. Shetty and J. Adibi. Discovering important nodes through graph entropy the case of enron email database. In Proceedings of the 3rd international workshop on Link discovery, pages 74-81. ACM, 2005.
- [7] F. B. Vi´egas, S. Golder, and J. Donath. Visualizing email content: portraying relationships from conversational histories. In Proceedings of the SIGCHI conference on Human Factors in computing systems, pages 979-988. ACM, 2006.