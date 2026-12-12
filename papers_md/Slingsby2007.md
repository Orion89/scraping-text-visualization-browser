![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000000_db889a630999d6badee98a2af14c722bacdbd246d739bb8817e279babaf2977f.png)

## City Research Online

## City St George's, University of London

| Citation: Slingsby, A., Dykes, J., Wood, J. & Clarke, K. (2007). Interactive tag maps and tag clouds for the multiscale exploration of large spatio-temporal datasets. Information Visualization, 2007. IV '07. 11th International Conference, pp. 497-504. ISSN 1550-6037   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| This is the unspecified version of the paper.                                                                                                                                                                                                                                |
| This version of the publication may differ from the final published version. To cite this item please consult the publisher's version.                                                                                                                                       |

Permanent repository link: https://openaccess.city.ac.uk/id/eprint/399/

Copyright and Reuse: Copyright and Moral Rights remain with the author(s) and/or copyright holders. Copies of full items can be used for personal research or study, educational, or not-for-profit purposes without prior permission or charge, unless otherwise indicated, provided that the authors, title and full bibliographic details are credited, a hyperlink and/or URL is given for the original metadata page and the content is not changed in any way. For full details of reuse please refer to City Research Online policy.

## Interactive Tag Maps and Tag Clouds for the Multiscale Exploration of Large Spatio-temporal Datasets

Aidan Slingsby 1 , Jason Dykes 1 , Jo Wood 1 , Keith Clarke 2

- 1 - giCentre, School of Informatics, City University, London, EC1V 0HB, UK.
- 2 - Geography Department, University of California, Santa Barbara, CA 93106-4060, USA.

a.slingsby@city.ac.uk; jad7@soi.city.ac.uk; jwo@soi.city.ac.uk; kclarke@geog.ucsb.edu.

## Abstract

'Tag clouds' and 'tag maps' are introduced to represent geographically referenced text. In combination, these aspatial and spatial views are used to explore a large structured spatio-temporal data set by providing overviews and filtering by text and geography. Prototypes are implemented using freely available technologies including Google Earth and Yahoo!'s Tag Map applet. The interactive tag map and tag cloud techniques and the rapid prototyping method used are informally evaluated through successes and limitations encountered. Preliminary evaluation suggests that the techniques may be useful for generating insights when visualizing large data sets containing geo-referenced text strings. The rapid prototyping approach enabled the technique to be developed and evaluated, leading to geovisualization through which a number of ideas were generated. Limitations of this approach are reflected upon. Tag placement, generalisation and prominence at different scales are issues which have come to light in this study that warrant further work.

## 1. Tags, Tag Clouds and Tag Maps

The exploration of large spatio-temporal data sets can benefit from the use of aspatial techniques developed for information visualization in a geographic context. Here we explore synergies between information visualization and geovisualization by using 'tag maps' [1] and tag clouds to help seek structure and relationships in the usage logs of a business directory for mobile telephones. We rapidly prototype these techniques using freely available technologies and reflect upon the possibilities for using this approach in the geovisualization of large datasets.

'Tags' are free form text labels that are independent of controlled vocabulary. They are widely employed for labelling digital content, such as photographs (Flickr 1 ), video clips (YouTube 2 ) and WWW bookmarks (del.icio.us 3 ). Tags can form the basis of resource indexes, built by user communities for organising and sharing content due to their individual nature, widespread use and the diversity of those who contribute [2]. Patterns may emerge from these masses of tags, leading to classification schemes of tagged content known as folksonomies [3] that evolve over time in response to user communities [4].

Tag clouds are a visualization technique developed for assisting in this process by summarising the relative importance of tags [2]. Each tag is displayed, usually in alphabetical order, at a size according to some measure of its prominence. Tag clouds are now also widely used for summarising collections of words other than tags and online services exist for generating them 4 . Tag clouds may be extended to convey additional information about tags and the relationships between them. HassanMonteroa et al. [2] identify and order representative tags from tags clustered by semantic similarity, resulting in a tag cloud with a greater semantic range and in which the ordering is significant. Kerr [5] surrounds each tag with tags that share tag space, with a distance from the central tag reflecting the level of association. Techniques that rely on the distance and placement of words often use spatial metaphors for conveying relations [6]. Dubinko et al. [7] use the semi-spatial metaphors of the river and the waterfall to show temporal changes in the tag allocation of photographs in Flickr, and Havre et al. [8] use the river metaphor to show changes in the content of document collections over time. Skupin [9] uses space more explicitly with 2D mappings of hierarchical similarities between documents.

1 http://www.flickr.com/

2 http://www.youtube.com/

3 http://del.icio.us/

4 http://www.tagcrowd.com/

Tag maps [1] are tag clouds in which the position of words is based upon real geographical space and sizes represent word prominences at specific locations - thus, tag maps can be considered to be tag clouds grounded in real geographical space (Figure 1).

Figure 1. Tag map (left) and tag cloud (right) of the top 20 business directory searches, centred on South Manhattan.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000001_a4e1e64a827b30d62a9753855a7e9181161a5f32756dba25b20fb528e4e2b392.png)

[Figure Type]: This is a composite image combining a satellite/aerial photograph of a geographic area with an overlaid list of business names, likely representing points of interest or establishments in that location. The image appears to be a screenshot from a mapping or directory service (e.g., Google Maps, Yelp, or similar).

**Detailed Explanation:**

- **Left Panel (Satellite/Aerial View):**
  - Shows a high-resolution aerial view of a developed urban or suburban area.
  - Visible features include:
    - Roads and street grids.
    - Buildings and commercial structures.
    - Water bodies (possibly a river, canal, or coastal inlet) along the left edge.
    - Green spaces and parking lots.
  - Overlaid on this image are semi-transparent text labels identifying specific businesses or locations:
    - “fed ex kinko’s ofc & print ctr”
    - “t-mobile”
    - “gray’s papaya”
    - “duane reade” (large, prominent label near bottom-left)
    - “best buy”
    - “olive garden italian rstrnt”
    - “paradise”
    - “serendipity”
    - “sports authority”
    - “starbucks”
    - “tcby”
    - “ups store”
    - “vitamin shoppe”
    - “home depot inc”
    - “imax theater”
    - “kings pharmacy”
    - “morgan & finnegan library”
    - “el loco burrito”
    - “cafe . century 21”
    - “avis rent a car”
    - “all car”
    - “fed ex kinko’s ofc & print ctr” (repeated)

- **Right Panel (Text List):**
  - A clean, white-background panel listing business names in black sans-serif font.
  - The list includes:
    - “duane”
    - “reade”
    - “el loco burrito”
    - “fed ex”
    - “kinko’s ofc & print ctr”
    - “gray’s papaya”
    - “home depot inc”
    - “imax theater”
    - “kings pharmacy”
    - “morgan & finnegan library”
    - “olive garden”
    - “italian rstrnt”
    - “paradise”
    - “sears roebuck & co”
    - “serendipity”
    - “sports authority”
    - “starbucks”
    - “tcby”
    - “ups store”
    - “vitamin shoppe”
  - Note: “duane reade” is split across two lines as “duane” and “reade”, possibly due to formatting or truncation.
  - Some entries appear truncated or abbreviated (e.g., “rstrnt” for restaurant, “ofc” for office).

**Technical Relevance:**

This figure serves as a visual representation of localized commercial infrastructure, potentially used for:
- Urban planning analysis
- Business density mapping
- Location-based services validation
- Comparative spatial analysis between physical layout and named entities
- Demonstration of geospatial data overlay techniques

The juxtaposition of the aerial imagery with the textual list suggests an intent to correlate real-world geography with categorical business data — a common application in GIS (Geographic Information Systems) or location intelligence platforms.

**Key Takeaways:**

- The image does not contain quantitative data, axes, legends, or mathematical operations — it is not a chart, plot, or diagram.
- It is a photographic illustration with superimposed textual annotations.
- The primary purpose is to visually associate named businesses with their geographic positions.
- Textual inconsistencies (abbreviations, splits, repetitions) suggest automated extraction or manual labeling rather than professionally curated cartography.
- No scale bar, coordinate system, or projection information is provided — limiting precise spatial measurement.

[Figure Type]: [Photographic illustration with overlaid business name annotations; demonstrates spatial correlation between geographic features and commercial establishments.]

Milgram's "psychological map of Paris" [10] uses words corresponding to Parisian attractions and word sizes relating to the number of people who identified the attractions as such. This inspired Jaffe et al.'s [1] tagmap work, in which Flickr tags from georeferenced photographs are placed on a map. This is viewable through the Yahoo Tag Map applet [11] which enables users to explore the tags by zooming and panning the maps and to view some photographs from Flickr associated with the tags. Rather than Milgram's discrete items, these tags correspond to localised spatial concentrations of tagged items. Spatial distributions of this nature are often modelled as density estimation surfaces; e.g. Mehler et al. [12] show the spatial concentration of keywords used in news reports as estimated density surfaces shown as continuously shaded maps. Just as tag clouds have diversified to show the prominences of words other than tags, tag maps could show the spatial prominences of other words, e.g. Mehler et al.'s news report keywords.

The automatic placement of words on maps such that they are legible is a well-established cartographic research area [13]. Interactive maps provide the challenge of realtime placement of labels appropriate to users' interventions, but also the opportunity to dynamically reveal detailed information for user-identified neighbourhoods in real-time [14]. Such label-placement issues also apply to tag maps; in particular, how to deal with spatially-coincident prominent tags or words.

The prominence of tags for inclusion in a tag cloud is usually computed as the number of times the tag is used for tagging, but other measures are possible. It is often constrained by time (e.g. occurrences over the previous month). In the case of tag maps, prominence is necessarily constrained by space - i.e. the number of times a tag or word is used within a localised area - in the same way that spatial densities are a function of area [15]. Thus, prominence is explicitly linked to scale. In addition to their use for visualizing geo-referenced text, interactive tag maps and tag clouds can be used for selecting data in both geographical space and information (tag) space and exploring these scale effects (Figure 2) as part of the exploratory process. We can consider this as a cycle of filtering by space and attribute using the two linked views. An interactive tap map in which prominences are calculated in real time across a geography appropriate for the map's changing viewing extent helps explore scale effects. Complementing this functionality with a linked tag cloud constrained to the current viewing extent, reveals the extent to which concentrations of tags within the viewing are localised.

Figure 2. Exploratory cycle - Geovisualization proceeds using interactive views that are spatial and aspatial for overview and filtering.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000002_31fc83b1e6c9b9dc444bcdb0dc3c287ba83f0337947504b68c8102d5947d58bf.png)

[Figure Type]: System Architecture Diagram

This figure illustrates a conceptual framework for integrating two distinct visualization paradigms — Geovisualization and Information Visualization — through bidirectional interaction, centered around two core components: Tag Map and Tag Cloud.

**Structure and Components:**

1. **Left Module: Geovisualization**
   - Central component: “Tag Map” (enclosed in a rounded rectangle).
   - Associated functions listed above the Tag Map:
     - “panning”
     - “zooming”
     - “spatial comparison & selection”
   - Label at bottom: “Geovisualization” (in teal/grey text), indicating the domain or category of this module.
   - Enclosed within a dashed-line boundary, suggesting it is a functional unit or subsystem.

2. **Right Module: Information Visualization**
   - Central component: “Tag Cloud” (enclosed in a rounded rectangle).
   - Associated functions listed below the Tag Cloud:
     - “ordering”
     - “thematic comparison & selection”
   - Label at top: “Information Visualization” (in teal/grey text), indicating the domain or category of this module.
   - Also enclosed within a dashed-line boundary.

3. **Bidirectional Interaction:**
   - Two large curved arrows connect the two modules:
     - One arrow flows from the Geovisualization module (Tag Map) to the Information Visualization module (Tag Cloud).
     - The other arrow flows in the reverse direction, from Information Visualization back to Geovisualization.
   - These arrows indicate a cyclical, interactive relationship between the two visualization types, implying that insights or selections made in one can inform or trigger actions in the other.

**Key Takeaways:**

- The diagram proposes a hybrid system where spatially grounded data (via Tag Map) and thematically organized data (via Tag Cloud) are dynamically linked.
- Functional capabilities are explicitly assigned to each visualization type:
  - Tag Map enables spatial navigation and spatial-based filtering/selection.
  - Tag Cloud enables thematic organization and thematic-based filtering/selection.
- The bidirectional flow suggests an iterative analytical process: users may explore spatial patterns via the Tag Map, then switch to thematic exploration via the Tag Cloud, and vice versa — with each informing the other’s context or focus.
- No numerical data, axes, legends, or quantitative metrics are present; the figure is purely conceptual and structural.

**Technical Relevance:**

This architecture likely supports exploratory data analysis in domains such as geographic information systems (GIS), social media analytics, or knowledge discovery, where both spatial and categorical attributes of data points (e.g., tags, labels, metadata) need to be simultaneously or alternately examined. The integration allows for richer user interaction and deeper insight synthesis across different data dimensions.

These views and links are prototyped here using widely available technologies, which we evaluate informally in the context of exploratory geovisualization.

## 2. Data, Context and Approach

This work arose from a wider challenge to develop visualization techniques to explore a large data set with rich temporal, spatial and aspatial components. We also wanted to investigate the potential of combining a set of freely available network-friendly technologies that use de facto data standards with published APIs, for rapidly prototyping the techniques. This approach has become known as a 'mashup' [16]. Mashups often use mapping or graphical technologies as the basis for integration and can provide a more flexible alternative to single proprietary Geographic Information Systems for geovisualization. An advantage of this approach is that a prototype can be rapidly produced by selecting and flexibly combining a set of tools which work well together in a network-based environment. This approach has considerable potential for supporting the visualization process that requires flexibility and can benefit from rapid development and reusing data and code as the process progresses.

## 2.1 Data Set

A log of 1.42 million proximity-based requests for businesses and services made by mobile telephone users was supplied by go2 5 , a US-based mobile telephone service. The requests were made over one month in 2005, and each request contained the business name queried and the locations and times at which each query was made.

## 2.2 Basic Requirements

The implementation of interactive tag maps linked to tag clouds requires the means to compute spatial and aspatial prominence with the ability to constrain by time, at a number of scales in real time, and at a speed that does not hinder visual thinking. Using these computed values, the means to position text at particular locations, at particular sizes and with some control over the colour symbolism used, is required. As the user zooms in and out, more words need to be revealed as the scale of spatial prominence changes. The linked tag map and tag cloud views required the means to trigger the generation of each view type in response to user actions.

## 2.3 Enabling Technologies

Two readily available spatial information clients were used to implement interactive tag maps - Yahoo!'s tag map applet 7 [1] and Google Earth 8 . The former is a Macromedia Flash applet, designed specifically for tag maps, that runs directly in most web browsers and which can read a stream of input data from a customised XML-based web service [11]. The latter is a widely-used general-purpose geobrowser that can display spatial and temporal data specified in KML [17] (an XML-based grammar). Geobrowsers such as Google Earth are helping enable the deployment of Internet GIServices [18] through their ease of use and access to high resolution geographic information [19].

Both browsers fulfil the basic graphical and user interface requirements stated in section 2.2. Both also provide contextual data and gazetteers; the former uses multiscale mapping and the latter provides access to a rich variety of additional high resolution datasets.

MySQL 9 is a free, fast and widely-used relational database, which together with the server-side scripting language PHP 10 , fulfils the storage and computational requirements stated in section 2.2, enabling us to store 1.42 million records, retrieve spatio-temporal subsets and generate the XML-based outputs required by the Yahoo! Tag Map applet and Google Earth.

5 http://www.go2.com/

7 http://developer.yahoo.com/yrb/tagmaps/

8 http://earth.google.com/

9 http://www.mysql.com/

## 3. Implementation and Preliminary Findings

We present our technique and implementation and informally evaluate these through what we subjectively consider to be 'successes' assessed according to our expectations and basic requirements, before discussing limitations and associated issues that have arisen and which require further consideration. We also suggest some insights gained through the visualization. Typically, in the case of preliminary findings, insights relate to the nature of the data and the ways in which it models the phenomena of interest.

## 3.1 Successes

Storage and retrieval - The 1.42 million records were stored using MySQL, a task well within the capability of comparable relational databases. SQL provided the flexibility required to query, sort and retrieve data from these records and the speed to support real time interaction and visualization in both browsers.

Spatial aggregation - Jaffe et al. [1] calculated spatial prominence by using a spatial clustering algorithm for identifying local concentrations of tags. This technique involves starting with one tag, and iteratively grouping tags of the same value to form clusters until the maximum distance between the tags in the group is appropriate for a particular spatial scale. The iterative nature of this approach does not lend itself to its real time execution for any given spatial scale. Jaffe et al [1] therefore precomputed a hierarchical set of clusters to achieve the levels of interaction required.

In order to compute real-time spatial prominence, we implemented a computationally-efficient algorithm that counts tags of the same value contained within regular grid cells in the same way that a series of density estimation surfaces might be generated for each tag. This prominence measure is scale-dependent. The size of cells is arbitrary, but computing the cell width as a proportion of the width of the viewable map display allows the scale dependence to be interactively explored. The algorithm was implemented as an optimised SQL query that processed only those records that lie within the currently viewable geographical extent.

10 http://php.net/

Speed - MySQL and PHP enabled us to dynamically generate tag maps and tag clouds at any spatial scale in response to user interaction. Both browsers can report their viewable geographical extents, which are used by PHP to set the cell resolution and query the database. The database ran at 2.4GHz on a Pentium Xeon dual core, and after optimising the queries and building an index, a tag map could be generated in less than one second for high zoom levels and in ten seconds for the entire country - speeds that we found acceptable for the interactive exploration that is fundamental to visualization.

Cartography / Representation - Both clients enabled us to place suitably sized text at specific geographic locations and to update this information as the maps were panned and zoomed (Figure 3). The XML language used by Yahoo!'s tag map applet provided just enough control over text formatting for our requirements.

Figure 3. Tag maps of the most prominent word in each (identically-sized) grid square; Yahoo!'s tag map applet (left) and Google Earth (right).

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000003_db7be40bbf25902a6128254bfbd7e6a41e4237fc8d1a5708948ef5b186ad815b.png)

[Figure Type]: Side-by-side comparison of two map-based visualizations, likely from a technical or scientific document discussing geospatial data rendering, label density, or visualization techniques.

Left Panel:
- Displays a standard street-level map view (resembling Google Maps or similar platform) with numerous business names overlaid as semi-transparent white text.
- Visible labels include: “olive garden italian rest”, “domino’s pizza”, “fed ex kinko’s ofc and print ctr”, “haagen-dazs ice cream”, “subway sandwiches and salads”, “starbucks”, “old navy”, “rent-a-center”, “verizon wireless”, “ruby tuesday”, “quiznos sub”, “daysinn factory direct store”, “krispy kreme and print ctr”.
- The map background shows roads, water bodies (blue), and landmasses in beige/green tones.
- Text labels are densely packed, overlapping, and partially obscured due to low contrast and lack of spatial optimization — indicating poor readability under high label density.
- A small “Map” button is visible in the top-left corner; “Yahoo!” logo appears at bottom-right.

Right Panel:
- Shows an aerial/satellite imagery base layer (Google Earth-style) with red grid lines overlaying the terrain.
- Business names are rendered as bold, black, sans-serif text with white outlines for enhanced legibility against varied backgrounds.
- Labels include: “home depot”, “circuit city”, “pronto pizza & pasta”, “domino’s pizza”, “chase”, “fed ex kinko’s ofc & print ctr”, “nextel retail”, “hsbc”, “white castle”, “barnes & noble booksellers”, “blockbuster video”, “radio shack”, “home depot”, “ruby tuesday”, “commerce bank”, “verizon wireless”, “daysinn”, “reebok factory direct store”.
- Red grid lines suggest a coordinate system or sampling framework — possibly indicating spatial bins, clustering zones, or algorithmic segmentation.
- “Google” watermark is present in bottom-right corner.

Key Observations:
- Both panels depict the same geographic area (likely a commercial district near a waterfront, given proximity to water and concentration of retail/food services).
- The left panel demonstrates unoptimized label placement — typical of naive geospatial annotation systems where labels are placed without considering occlusion, overlap, or visual hierarchy.
- The right panel illustrates an improved rendering strategy: higher contrast, consistent font styling, and use of a grid structure — suggesting application of advanced cartographic algorithms such as label placement optimization, clustering, or spatial binning to manage information density.
- The red grid may represent a computational partitioning scheme used in large-scale map rendering or real-time navigation systems to manage rendering load or organize data spatially.
- This figure likely serves to illustrate the impact of visualization design choices on usability, readability, and scalability in geospatial information systems.

Technical Relevance:
- Demonstrates challenges in managing label density in dense urban environments.
- Highlights importance of visual hierarchy, contrast, and spatial organization in map interfaces.
- Suggests potential applications in GIS software development, autonomous vehicle mapping, location-based services, or urban planning analytics where clarity under high data volume is critical.

Conclusion:
The figure contrasts two approaches to displaying business location data on maps — one unoptimized (left) and one enhanced with structural and stylistic improvements (right). It underscores the necessity of deliberate design in geovisualization to ensure effective communication of spatial information under complex conditions.

KML [17] allows much more control over formatting, including a wider range of text sizes, colour and transparency. We reduced the opacity of the more prominent (larger) words in the tag maps - a useful technique for developing visual hierarchies in dense and overlapping text. Semi-opaque backdrops were used to diminish the prominence of the aerial photography and ancillary spatial data and to visually synthesize tag maps with continuous data such as the density surface of tag prominence (Figure 4).

Figure 4. Tag map of the 20 most prominent business requests and their aggregate densities as a high resolution raster surface.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000004_7a30890f1dd865d22a8abbb2aaee2e94b7d33bde6b3d3f92feba9242994dbe97.png)

[Figure Type]: This is a satellite imagery-based map overlay, not a chart, plot, data visualization, system architecture diagram, flowchart, photograph, microscopy image, or illustration in the traditional sense. It is a geospatial data visualization combining aerial/satellite imagery with labeled commercial and retail establishment locations.

Detailed explanation:
The figure displays a geographic region of the northeastern United States — specifically focusing on Long Island, New York, and adjacent coastal areas including parts of Connecticut and Massachusetts — rendered as a satellite image base layer. Overlaid on this base are numerous text labels identifying specific commercial establishments, primarily large-format retail stores and service centers. These include:

- “wal-mart supercenter” (appearing multiple times, notably in central and southern Long Island)
- “lowe’s” (located near the eastern tip of Long Island)
- “home depot” (multiple instances across the region)
- “bank of america” (two visible locations)
- “radio shack” (two instances)
- “circuit city”
- “mc donald’s”
- “u-haul co”
- “target”
- “best buy”
- “blockbuster video”
- “banko’s ofc & print ctr”
- “home depot” (again, near center-left)
- “wal-mart” (smaller version, possibly indicating a standard store vs. supercenter)

Red pixelated blocks are scattered across the map, particularly concentrated around labeled locations such as “wal-mart supercenter,” “lowe’s,” and “home depot.” These red pixels likely represent heat map data, crime statistics, traffic density, or some other aggregated metric associated with those locations — though no legend or axis labels define what the red pixels quantify. The yellow lines trace roadways or boundaries, possibly highways or municipal borders.

In the bottom right corner, the Google logo and copyright notice “©2007 Google” indicate the source and year of the underlying satellite imagery. A small watermark at the bottom left reads “©2007 Europe Technologies,” suggesting the provider of the satellite data or mapping service.

Key takeaways:
- The map serves as a spatial distribution tool for major retail and service establishments in the northeastern U.S., particularly Long Island.
- The red pixel clusters suggest an underlying quantitative dataset (e.g., foot traffic, sales volume, incident reports) mapped to specific locations, but without a legend or scale, their meaning remains ambiguous.
- The presence of multiple “wal-mart supercenter” labels indicates high concentration of large-format retail in this region.
- The 2007 copyright date situates this visualization within the mid-2000s commercial mapping era, predating modern real-time geospatial analytics platforms.
- No numerical values, confidence intervals, or axis units are provided; thus, no quantitative trends can be rigorously reported beyond qualitative clustering patterns.

This figure functions as a locational reference map enhanced with categorical labels and possibly anonymized or aggregated spatial metrics, useful for urban planning, retail analysis, or demographic studies — but lacks the formal structure of a scientific chart or diagram due to absence of legends, scales, or defined variables.

Ancillary data - Both browsers have contextual data and built-in gazetteers. The Yahoo! Tag Map applet has street-level mapping and Google Earth has access to a range range of data including high resolution aerial photography, administrative boundaries, geo-referenced photographs 11 and elevation data. This ancillary data, considered through visual synthesis, contributed significantly to our understanding when visually analysing the go2 data set and resulted in the development of a number of ideas.

Linking and interactions - Panning, zooming and interacting with the various graphics is accompanied by automatic map updates in both viewers. This supports the visual exploration of tags in their geographical context (tag map), and provides an information summary of selected geographic areas (tag cloud). This is where the limits of interaction in Yahoo's tag map applet are currently reached. In Google Earth, hyperlinks in tag maps can be used to trigger the generation of HTML tag clouds that are displayed in Google Earth's integrated web browser. Hyperlinks in the tag clouds can also trigger further HTML or KML. It is this hyperlinking between tag maps and tag clouds that facilitates the cyclical exploration process shown in Figure 2.

Figure 5. Filtering by geography and attribute.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000005_f1dbccf5e642b814268f71464e8953bb2c6ac27decdbe4bf9a07cb0888bd1724.png)

[Figure Type]: The image displays two composite panels, each juxtaposing a satellite/aerial photograph (left) with a corresponding textual list of business names (right). This is not a chart, plot, data visualization, system architecture diagram, or flowchart. Instead, it is a comparative visual-documentation figure likely used in geospatial analysis, location-based services research, or urban mapping studies.

**Detailed Explanation:**

Each panel consists of two side-by-side components:

- **Left Component (Satellite/Aerial Imagery):**
  - Top-left panel: Shows an aerial view of a commercial area with overlaid text labels identifying businesses such as “american eagle outfitters,” “walgreens,” “jamba juice,” “sizzlin hair salon,” “target,” “washington mutual,” and “enterprise rent-a-car.” The imagery includes roads, parking lots, and building footprints. A Google watermark is visible at the bottom right.
  - Bottom-left panel: Shows another aerial view, this time featuring “patelco credit union” and partially visible text “california check cashin” (likely “California Check Cashing”). The scene includes residential or mixed-use buildings, streets, and green spaces. A Google watermark is also present.

- **Right Component (Textual List):**
  - Top-right panel: Contains a vertically scrolling list of business names, many of which are highlighted in blue boxes. Notable entries include “california check” and “cashing store,” both highlighted. Other businesses listed include “america bed bath & beyond,” “blockbuster,” “bubble lounge,” “chili’s grill & bar,” “del taco,” “footaction usa,” “gamestop,” “happy nails,” “hyatt hotels & resorts,” “ikea,” and “jamba juice.” The list appears to be extracted from a directory or search result interface.
  - Bottom-right panel: Displays a similar textual list but with larger font size and different emphasis. Prominent entries include “blue plate,” “bubble lounge,” “california check,” “cashing store,” “firestone tire & auto ctr.,” “patelco credit union,” “starbucks,” and “washington mutual.” The layout suggests a filtered or ranked list, possibly from a map application or business directory API.

**Technical Relevance:**

This figure illustrates the spatial correspondence between physical locations (as captured in satellite imagery) and their digital representations in business directories or location-based search results. The highlighting of “california check” and “cashing store” in both panels suggests these entities are focal points of the study — perhaps demonstrating how unstructured or semi-structured textual data can be georeferenced and visually anchored to real-world coordinates. The presence of financial institutions (“patelco credit union,” “washington mutual”) alongside retail and service businesses indicates a mixed-use commercial zone.

The juxtaposition implies a methodological approach: using geospatial data to validate, locate, or contextualize textual business listings — potentially for applications in urban planning, competitive intelligence, fraud detection (e.g., verifying legitimacy of check-cashing stores), or location-based marketing.

**Key Takeaways:**

- The figure demonstrates alignment between geospatial imagery and textual business data.
- Specific businesses (“california check,” “cashing store,” “patelco credit union”) are emphasized across both modalities, suggesting they are key subjects of analysis.
- The use of Google imagery indicates reliance on publicly available geospatial datasets.
- The structure supports comparative analysis between physical presence and digital representation of businesses.

No numerical values, axes, legends, or mathematical operations are present — thus, no quantitative trends or confidence intervals can be reported. The figure is qualitative and illustrative in nature.

For example, Figure 5 shows the map and spatial tag cloud for San Francisco. Larger words in the tag cloud draw attention to potentially interesting patterns or outliers. Here the details of the 'california check cashing store' tag can be inspected by clicking on the tag in the tag cloud, triggering the generation of KML that zooms to the spatial extent of this tag in the tag map (lower image), a small area in this case. The tag map and tag cloud can be subsequently updated. Inspecting the temporal properties of this tag through additional graphics showed that these requests were made at exactly the same time from the same location. This leads to questions about information seeking behaviour, its representation in the database and ways of associating records with the needs and behaviours of individual users [20]. The updated tag map and tag cloud can be further queried to promote additional insights into the nature of the spatial distribution of tags - particularly important when exploring large datasets that require aggregation, selection or summary.

11 http://www.panoramio.com

Timestamps can be associated with KML elements, causing Google Earth to display a scaled timeline that can be used to interactively filter data by date and time (see upper right of images in Figure 6). For example, tags of log requests can be constrained by the time at which they were made using the timeline. It is also possible to map other ordinal data to the timeline. Figure 6 maps the days of the week as dates, but original times are retained. Sunday is 10 th January through to Saturday as 16 th January. The tag map for Friday evening to early Saturday morning (18:01 to 06:23, top) shows service requests that focus on eating and accommodation whilst on Saturday between 09:22 and 14:03 (bottom) the emphasis is on finance and jobs at home.

FIZZAWOU

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000006_d0d0c16e85dce043075608f0ed978b0335e260b4fa685ba3f60f0f1c1df358fe.png)

[Figure Type]: Satellite imagery map with overlaid geographic and commercial point-of-interest labels, timestamped navigation controls, and grid overlay.

Detailed explanation:
This figure is a satellite-based geographic visualization, likely extracted from Google Earth or a similar geospatial platform. The base layer is grayscale satellite imagery showing terrain features — possibly urban or suburban areas with visible road networks, building footprints, and vegetation patterns. Overlaid on this are red grid lines forming a coordinate system, likely representing latitude/longitude or a projected coordinate system used for spatial referencing.

Numerous commercial and civic landmarks are labeled in white sans-serif text, including:
- “REGIONS” (likely a bank)
- “CAR MAX AUTO SUPERSTORE”
- “RED ROOF INN”
- “WAFFLE HOUSE”
- “DRAGO’S SEAFOOD RESTAURANT”
- “HAMPTON INN”
- “SHELL” (gas station)
- “taco bell”, “QUIZNO’S SUB”, “PIZZA HUT”, “cvs pharmacy”, “BURGER KING”, “ATLANTA GAY MENS CHURCHES”, “APPLE’S NEIGHBORHOOD GRILL”, “CRESCENT COIN LAUNDRY”, “WAL-MART SUPERCENTER”, “DAYS INN”, “METRO”, “BANK OF AMERICA”, “GOOD YEAR AUTO SVC STR”, “MEXICAN RESTAURANT”, “PIZZA HUT”, “CIRCUS CIRCUS”, “PIZZA HUT”, “PIZZA HUT”

These labels indicate the image was used for location-based analysis, possibly for business intelligence, urban planning, or emergency response mapping.

In the top-right corner, there is a black rectangular overlay containing:
- A circular icon (possibly indicating current position or target)
- A horizontal timeline slider with two timestamps: “15 JAN 2008 6:01pm” and “16 JAN 2008 6:23am”, suggesting temporal navigation capability within the dataset.
- A small triangular marker aligned with the timeline, indicating the current view’s temporal position.
- A copyright notice “©2007” and “Google” logo in bottom-right, confirming source attribution.

Technical relevance:
The combination of satellite imagery, POI labeling, and temporal controls suggests this is part of a dynamic geospatial dataset used for time-series analysis of land use, commercial activity, or infrastructure changes. The red grid may represent a sampling or zoning framework for quantitative analysis. The presence of multiple fast-food chains, hotels, and auto dealerships indicates high-density commercial zones, potentially useful for economic or demographic modeling.

Key takeaways:
- Image type: Geospatial satellite map with annotated POIs and temporal controls.
- Source: Google Earth or derivative platform (©2007).
- Temporal range: January 15–16, 2008.
- Geographic context: Urban/suburban area with dense commercial infrastructure.
- Potential applications: Business site selection, urban analytics, disaster preparedness, or historical land-use comparison.

No speculative interpretation beyond visual evidence is provided. All elements described are directly observable in the image.

Figure 6. Interactive timelines for exploration. Tags are constrained to Friday night (top) and Saturday morning and early afternoon (bottom).

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000007_00f0d6f0550162ac5ab655c6fd325581e3597fdbf9c77f1c01645d8f4672c2ed.png)

[Figure Type]: Satellite imagery map with overlaid commercial/business labels and a time-stamped navigation control bar.

Detailed explanation:
The image displays a grayscale satellite or aerial photograph of a geographic area, overlaid with red grid lines forming a coordinate or zoning system. Numerous business and location names are superimposed in white sans-serif text across the map, including: “TUMBLEWEED SOUTHWEST GRILL,” “PUBLIC STORAGE,” “BEST BUY SUPPLY INC,” “wal-mart,” “NATIONWIDE INSURANCE,” “SOUTHRUST BANK,” “WAFFLE HOUSE,” “REGIONS,” “NAPA AUTO PARTS,” “kfc,” “starbucks,” “T-MOBILE,” “CROSS CREEK STEAKHOUSE & RIBS,” “CAR SPA INC,” “bank one,” “NEXTTEL,” “AUTOZONE,” “HOME DEPOT,” “BELK,” “IOWA’S,” “PIZZA HUT,” “ZEBBY’S,” “CASH ANY CHECKS,” “NEXTEL RETAIL,” “FRESH-IT-A,” “IMAGE ©2005,” “IMAGE ©2005 GOOGLE,” and “Google” logo in bottom-right corner.

In the top-right corner, there is a black rectangular overlay containing a timeline slider interface. It shows two timestamps: “16 JAN 2005 9:22am” on the left and “16 JAN 2005 2:03pm” on the right, with a vertical slider bar between them indicating a temporal range. A small circular marker is positioned near the left end of the slider, suggesting current or selected time point. The slider includes tick marks and directional arrows, implying interactive functionality for navigating through time-series imagery.

Technical relevance:
This figure appears to be a screenshot from a Google Earth or similar geospatial visualization tool, capturing a specific moment in time (January 16, 2005) within a historical imagery timeline. The presence of business labels suggests this may be used for urban planning, commercial site analysis, or historical land-use comparison. The red grid lines may represent property boundaries, survey lines, or administrative zones. The timestamped slider indicates the capability to view changes in the landscape or built environment over time — a key feature in remote sensing and GIS applications.

Key takeaways:
- The image is not a chart, plot, or diagram but a geospatial visualization with temporal navigation.
- All visible text is in English; no other languages are present.
- The date range (Jan 16, 2005) and time precision (to the minute) suggest high-resolution temporal indexing.
- Business names indicate commercial density and land use patterns at that time.
- The “©2005 GOOGLE” watermark confirms origin and copyright year.
- No quantitative data (e.g., measurements, statistics) is presented — purely qualitative spatial and temporal representation.

Figure 6 also illustrates how further symbolism can be introduced to convey additional information about tags in tag maps. Upper case is used to show positive deviations from expected occurrences of words based upon their spatial and temporal aggregate ratios. This and other information can also be conveyed in colour (specified in KML), using a continuous rather than binary encoding.

## 3.2 Limitations / Issues

The mashup approach has enabled us to rapidly prototype a set of techniques, to test different solutions and to identify issues that warrant further research. Although we have found that Yahoo!'s Tag Map applet and Google Earth provide accessible, useful, and flexible functionality, we have also found some limitations. In particular, the balance of map legibility with positional accuracy and data omission is an issue that requires further consideration.

Text placement - The grid-based approach computes the prominence of words for each cell as simple frequencies. As many words as can be displayed legibly should be shown in the resultant tag maps. Yahoo!'s Tag Map applet displays all the words it is given, often resulting in completely illegible maps (Figure 7, top left). This problem was addressed in Figure 3 by only displaying the most prominent word in each grid cell for display, but as the figure shows, this does not necessarily prevent the map from being cluttered because it is hard to predict whether words will overlap. Google Earth reduces cluttering by automatically and selectively culling words. Those with the same formatting style (size, colour, opacity) are not allowed to overlap.

Figure 7 (top left) shows that plotting words at the centres of grid squares results in extensive illegible overplotting in Yahoo!'s tag map applet and mass culling in Google Earth (top right). Randomly locating words within cells gives much better results in Google Earth as more space is available and so fewer words are culled (centre right). A Gaussian distribution around grid centres was also tested to address possible edge effects, which may help interpretation by reducing the likelihood of words being placed close to cell boundaries (bottom). However, the spatial focus of the Gaussian distribution may result in more words being culled by the Google Earth browser than occurs with the more dispersed rectangular random distribution. There is evidently a cartographic trade-off here that can be overcome to an extent through interaction and by providing alternative versions of the tag maps. A grid showing the boundaries of cells used in the aggregation, provides important information about word distribution (implemented in Google Earth as a KML 'layer' - see Figure 7, right).

Figure 7. Word placement in Yahoo!'s tag maps applet (left) and Google Earth (right). Words are located at cell centres (top), randomly within cells (centre) and using a Gaussian random function around cell centres (bottom).

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000008_70ee3fb0c196bebee920894189832b10ad8df9b5e3c1be7691abce2b6fee3c5a.png)

[Figure Type]: This is a composite figure composed of six panels, each displaying a satellite or aerial map view overlaid with semi-transparent, horizontally scrolling text strings. The images are arranged in a 3x2 grid. Each panel shows a different geographic region with visible place names (e.g., "New York," "Boston," "Chase," "CVS Pharmacy") and road networks, indicating they are geospatial data visualizations. The overlaid text appears to be generated algorithmically—possibly representing data streams, search queries, or anonymized user activity logs—and is not part of the original map data. The red grid lines in some panels suggest coordinate overlays or segmentation for analysis.

Key takeaways:
- The figure illustrates the superposition of dynamic textual data onto static geospatial backgrounds.
- Place names such as “bank of new york,” “chili’s grill & bar,” “cvs pharmacy,” and “pottery barn” indicate commercial or institutional locations, suggesting the text may represent point-of-interest data or consumer behavior patterns mapped to real-world coordinates.
- The scrolling nature of the text implies temporal or sequential data flow, possibly simulating real-time data ingestion or visualization from a distributed system.
- The presence of red grid lines in certain panels suggests spatial binning or zoning for analytical purposes, common in GIS (Geographic Information Systems) or urban analytics applications.
- No explicit title, legend, axis labels, or quantitative metrics are provided; thus, the figure serves more as a conceptual or demonstrative illustration rather than a quantitative chart or plot.

This figure likely originates from a technical document discussing data overlay techniques, geospatial analytics, or visualization of large-scale textual datasets on maps—potentially in contexts like urban planning, retail analytics, or privacy-preserving data display.

Culling - Overplotting can be addressed by modifying the position of tags or by culling tags when generating KML. We have also seen that Google Earth employs a tag culling algorithm to reduce clutter. In this section, we refer to the effects of this when the maps is zoomed and panned using the same data, i.e. in a mode in which the tag map is not automatically updated for the new viewing extent. The way in which Google Earth selects words for culling is not documented and we found a lack of consistency in tags displayed chosen between zoom levels and panned views. Figure 8 shows the same KML file at different Google Earth zoom levels, in which the sample of visible words is very different, though this discrepancy is less marked where fewer words compete for space. A similar effect is evident when panning.

Dealing with culled and obscured tags - The Yahoo! Tag map applet displays all the tags it is given, however illegibly. This might be used as an indication that there is too much information to synthesise all at once and that one needs to zoom or filter the results. However, the issue is left to the XML web service; e.g. the web service used in Figure 3 (left) only supplied one tag per grid square. Google Earth's tag culling algorithm operates dynamically as it places words on the map. As discussed, this is achieved using means that are undocumented without indication to the user and produces results that are not consistent between views. This is of particular concern if the culled selection is as a result of some artefact of the data such as the word length or the first letters of words, because this would introduce undesired bias. If culling were completely random then every static view of a tag map might be seen as a random sample. Were this the case, repeated panning, zooming and tag map regeneration would result in the user being exposed to multiple random samples, revealing the degree of culling taking place and the diversity of tags.

home depot Alternatively details can be provided on demand. Google Earth can automatically collapse multiple spatially coincident items, 'exploding' these when clicked [14]. In Figure 9, grid-squares have symbols at their centres. When these are clicked all the tags contained in the grid square are revealed.

Figure 8. The same data at different zoom levels. The lower view is zoomed to the box extent.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000009_15d6db40b5478c584fd843d8c60ef306cac0282bf4da75e055d45628e75630d8.png)

[Figure Type]: This is a comparative map visualization, likely from a geospatial or urban planning context, showing two overlapping layers of commercial and institutional point-of-interest (POI) data over a grayscale satellite or aerial imagery base. The top panel displays a subset of POIs within a black rectangular bounding box, while the bottom panel shows a broader regional view with additional POIs outside that box. Both panels are overlaid with a red grid, suggesting a coordinate system or zoning framework.

Detailed Explanation:

1. **Top Panel (Zoomed-in View):**
   - A black rectangle highlights a specific area containing the following labeled entities:
     - luigi’s christian book store
     - ikea new haven
     - office max
     - doan’s auto sales
     - home depot
     - marriott hotels & resorts
     - ny city department of finance
     - children’s place
   - Surrounding this box, other visible labels include:
     - home depot (north)
     - sprint pcs
     - di franco realty inc
     - i-mobile
     - dunkin
     - queen’s pizza
     - wal-mart supercenter
     - autozone
     - strawberry music & video (faintly visible as watermark)
     - aaa travel agency
     - duffer’s tavern/mazda
     - foodtown of odison
     - tiffany & co.
     - leverex
     - percenter
   - The red grid lines form a regular lattice, possibly representing census tracts, planning zones, or GPS grid cells.

2. **Bottom Panel (Regional Context):**
   - Shows a wider geographic area with many more POIs, including:
     - friendly’s
     - olive garden italian
     - advance auto
     - balise ready credit union
     - popeyes chicken & biscuits
     - eblens inc
     - sovereign
     - target
     - fast go muffler tire & brake
     - reed’s grocery
     - wal-mart supercenter
     - nextel communications
     - nextel retail
     - nextel store
     - office max
     - carvel ice cream bakery
     - chance theatre
     - acr qwik lube & repairs
     - lowes’s
     - outback steakhouse
     - pizza hut
     - finish line
     - best buy
     - wal-mart
     - tgi fridays
     - bj’s wholesale
     - domino’s pizza
     - china king chinese take out
     - dunkin donuts
     - general nutrition ccty hall garden
     - boat street records
     - sprint
     - pizza bella
     - lir inc c inc
     - marriott hotels & resorts
     - playboy billiards & table
     - showtim linens ‘n things
     - ny city department of finance
     - t mobile
     - hop
     - wrap & roll grill
     - kohls
     - courtyard by marrick
     - western beef supermarket
     - trendy restaurant
     - allen canvas & marine
     - target (again, near bottom right)
   - The same red grid is present, indicating spatial alignment between panels.
   - Faint blue water features (possibly rivers or streams) are visible in the upper left quadrant of the bottom panel.
   - Watermarks such as “strawberry music & video” and “Google” appear faintly across both panels, suggesting source attribution or overlay artifacts.

3. **Technical Relevance:**
   - The figure appears to be used for spatial analysis, possibly comparing localized vs. regional business density, evaluating service coverage, or assessing competition among retail chains (e.g., multiple Home Depots, Wal-Marts, Nextel stores).
   - The presence of government entities (NY City Department of Finance), educational/cultural institutions (Luigi’s Christian Book Store, Chance Theatre), and major retailers suggests multi-sector mapping.
   - The red grid may represent administrative boundaries, transportation corridors, or analytical sampling units.
   - The zoomed-in box in the top panel isolates a cluster of businesses for detailed examination — perhaps for site selection, market saturation analysis, or demographic targeting.

Key Takeaways:
- The figure provides a layered geospatial dataset combining satellite imagery with annotated POI labels.
- It enables comparison between a focused area (top) and its broader context (bottom).
- High concentration of big-box retailers (Home Depot, IKEA, Office Max, Best Buy, Walmart) indicates a commercial hub.
- Presence of diverse sectors (automotive, dining, finance, entertainment) reflects mixed-use urban development.
- Grid overlay suggests structured spatial analysis methodology.
- Watermarks indicate potential use of Google Maps or similar platforms as base layer.

This visualization serves as a tool for urban analytics, business intelligence

Figure 9. The user-initiated inspection of all tags in a specific grid square.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000010_4e6daecf8b2d48f108cccc1f1980aa1ecfeadc0ce56f6f91e0435feffb4c44e0.png)

[Figure Type]: This is a geospatial map visualization, specifically a satellite imagery base layer overlaid with commercial point-of-interest (POI) data and a red grid system. It functions as a location-based data display rather than a traditional chart or diagram.

**Detailed Explanation:**

1.  **Base Layer:** The background consists of satellite imagery showing landmasses, water bodies (likely coastal areas), and urban infrastructure. Faint green lines delineate administrative boundaries or regions.
2.  **Overlay Data:** Numerous yellow pushpin-style markers are distributed across the map. Each marker is labeled with the name of a specific business or service establishment. Examples include:
    *   Fast food: Popeyes Chicken & Biscuits, KFC, Dairy Queen, Blimpie Subs & Salads
    *   Retail: Target, Wal-Mart, Best Buy, Circuit City, Home Depot
    *   Services: AAA Driving School, Continental Car Svc, Nextel Service Ctr, Nissan Authorized Dealer-Lynne
    *   Other: Sports Authority, Boston Market, Dante Tuxedos, Buster Video, El Siglo XX, Taboo, Duane Reade, Subway
3.  **Grid System:** A prominent red grid overlays the entire image. The grid lines appear to be evenly spaced, suggesting a coordinate system (possibly latitude/longitude or a projected coordinate system) used for spatial referencing or analysis.
4.  **Text Labels:** All labels are in English and represent real-world businesses. Some text appears slightly distorted or cut off at the edges of the image frame (e.g., "salads", "kfc", "home depod", "duane reade", "subway", "buster video").
5.  **Connectivity Lines:** Thin white lines connect some of the central POIs (like Target, Best Buy, Wal-Mart) to surrounding locations, possibly indicating proximity, service areas, or network connections, though their specific meaning is not defined within the image.

**Key Takeaways:**

*   **Purpose:** The figure visualizes the geographic distribution of various commercial establishments within a specific region, likely for market analysis, competitive intelligence, or urban planning purposes.
*   **Data Type:** It presents categorical data (business types) mapped onto a continuous spatial domain.
*   **Visual Encoding:** Location is encoded via coordinates on the map; category is encoded via text labels; density or clustering may be inferred from the concentration of pins in certain areas.
*   **Technical Context:** The presence of a grid and precise labeling suggests this is part of a larger analytical workflow involving GIS (Geographic Information Systems) or spatial statistics. The distortion at the edges indicates this is a cropped section of a larger dataset.
*   **Limitations:** Without a legend defining categories beyond the names themselves, or a scale bar, quantitative comparisons (e.g., distance, density per unit area) cannot be rigorously performed from this single image alone. The white connecting lines lack explicit definition.

Culling and spatial dilution - Figure 10 shows a tag map and a linked tag cloud of the twenty most popular text strings occurring in queries centred on South Manhattan. The tag map is dominated by a large 'duane reade' tag, but 'starbucks' is not visible, despite being prominent in the associated tag cloud. Either the 'starbucks' tag has been culled by the browser or it may be the result of its spatial dilution (low frequency over a wide area). Generating a tag map of these two key words shows that both explanations play a role, but the main effect seems to be that the sources of 'starbucks' queries are more widely distributed, suggesting that our tag map and tag cloud combination has identified a geographic effect. Using both the tag map and tag cloud in combination enables us to explore the distributions of these words in geographical space and information space and identify differences in the geographic nature of particular queries.

Figure 10. Spatial dilution. Tag map (left) and associated tag cloud (centre) with tag map of only 'starbucks' and 'duane reade' tags (right).

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Slingsby2007_artifacts/image_000011_812231b06a312b0410fa3ff170bbe4a593c9a864229aaa6149e6e7c838ff1093.png)

[Figure Type]: This is a composite image composed of three distinct panels arranged horizontally, illustrating the application of text overlay on satellite imagery. The central panel is a grayscale text list, while the left and right panels are satellite maps with overlaid text labels.

**Detailed Explanation:**

The figure demonstrates the process of georeferencing or labeling specific locations on a map using textual data.

*   **Central Panel (Text List):** This panel displays a vertical list of business names and locations in a sans-serif font against a light gray background. The list includes entries such as "amalgamated bank of new york," "associated supermarket," "atomic wings," "autozone," "barnes & noble booksellers," "best buy," "blimpie subs & salads," "boston market," "duane reade," "edible arrangements," "enterprise rent-a-car," "famous original ray's pizza," "fed ex kinko's ofc & print," "ctr fy e mail boxes," "etc sports authority," "starbucks," "ups store," and "victoria secret." The text is arranged in a column, suggesting it serves as a source dataset for the labels applied in the other panels.

*   **Left Panel (Satellite Map with Overlays):** This panel shows a grayscale satellite image of a geographic area, likely an urban or suburban environment with roads, buildings, and water bodies. Overlaid on this map are several text labels in a white, semi-transparent font. Visible labels include "simple subs & salads," "associated supermarket," "mail box," "victoria secret," "sharper image," "enterprise rent-a-car," "famous original ray's pizza," "fed ex kinko's ofc & print," "subway sandwiches & salads," "toby," "ups store," "duane reade," and "bank of america." The placement of these labels corresponds to specific points on the map, indicating their real-world locations.

*   **Right Panel (Satellite Map with Overlays):** This panel presents another view of a satellite map, also in grayscale, showing a different section of the landscape, possibly near a coastline or river. Similar to the left panel, it features overlaid text labels. Visible labels include "starbucks," "duane reade," and partially visible text at the top right that appears to be "starb...". The layout and style of the overlays are consistent with the left panel, reinforcing the theme of mapping textual data onto geographical coordinates.

**Key Takeaways:**

1.  **Data Integration:** The figure illustrates the integration of unstructured textual data (the list in the center) with geospatial data (the satellite maps).
2.  **Labeling Application:** It demonstrates how textual information can be visually represented on a map by placing labels at their corresponding geographic locations.
3.  **Visual Consistency:** The use of similar fonts, colors, and transparency levels across the labeled maps suggests a standardized approach to data visualization.
4.  **Geographic Context:** The satellite imagery provides the necessary geographic context for the textual labels, allowing viewers to understand the spatial distribution of the listed businesses and landmarks.

## 4. Conclusions and Ongoing Work

We enhance tag clouds with tag maps and use freely available network-friendly technologies to dynamically link the two for selection and filtering. By spatially 'grounding' textual information, we show how data can be filtered and selected in both geographical space and in tag space to reveal characteristics of each at different scales and at different times. Tag maps allow us to browse and generate spatial tag clouds. Tag clouds allow us to select aspects of information space and see the geography. Technologies such as MySQL, PHP and spatial XML dialects provide simple yet powerful means of doing so. Yahoo! Maps and Google Earth are examples of freely available spatial browsers that make a wide range of geographical information available for visual synthesis to empower and stimulate geovisualization. Such tools are updated regularly and possibilities change rapidly resulting in unexpected opportunities, but also some risks when undertaking geovisualization in this way. For example, at any time, more control may be provided over name placement priority in Google Earth and Yahoo! may provide additional options for text symbolism. Both organisations are associated with active user communities with which they appear to be well engaged. Consequently, specific results reported in papers such as this are subject to change (and may indeed affect change). Our key findings, however, relate to the more general opportunities for synergy between information and geovisualization to support exploration and the development of bespoke visualization techniques such as interactive tag maps and tag clouds using widely available technologies. The configuration we describe has helped us identify structure and anomalies, detect spatial and temporal patterns and effects and to develop hypotheses in our exploration of a large multivariate spatial dataset in which text plays an important role. The ancillary data available in Google Earth was particularly useful for context and ideation prompted by visual synthesis.

Work continues on techniques that support geovisualization using this technological configuration. The cell-based approach for generating tag maps is computationally efficient and can be computed for any required spatial scale - important characteristics for real time multi-scale visualization. However alternative nonraster approaches to spatial aggregation may address some of the artefacts of grid-based sampling. Hierarchical schemes, such as the Hungarian clustering algorithm mentioned in section 1.3, are potentially useful sources of information about relationships between spatial scales - investigating cluster composition, for example. In terms of cartography, colour can be used to show characteristics of words other than their under or over-representation in a spatial sample. For example, symbolizing temporal frequency or geographic extent can be achieved and may be useful. Whilst we have developed methods to address some of the browser behaviours in terms of the selection and culling applied, our investigations into these are ongoing and involve isolating the effects and assessing their implications. One approach is to let the user control spatial tag sampling where tags overlap and employ a multiple random method where tags on a tag map are particularly dense. Our tag clouds are arranged alphabetically, but other orderings may be beneficial [2,7]. Tag maps and tag clouds can be used to explore a range of text-rich spatial data sets including spatially referenced news items [12], the origins of family names 12 and spatial tags [1]. KML can be used to generate abstract spatial graphics representing the multivariate nature of numeric datasets as well as textual information for display in Google Maps and Google Earth.

12 http://spatial-literacy.org/UCLnames/

Importantly, the open and accessible methods reported here provide the flexibility to develop such bespoke combinations of layout, symbolism and interaction for visualization in a way that cannot be readily achieved with off-the shelf GIS software - interactive tag maps were rapidly and effectively implemented for real time geovisualization. The specific techniques presented here allow us to visually explore the relationships between the frequencies, times and locations of the requests, and through these, to interactively constrain the data by spatial and temporal extent for visual analysis. The interactive tag maps allow us to explore patterns at different spatial and temporal scales. Linking the tag clouds to the tag maps provides a nonspatial and non-temporal view of the same data. Our preliminary findings indicate that this combination provides an intuitive and powerful means to explore a large spatio-temporal dataset with a strong textual component with methods drawn from information visualization and geovisualization.

## Acknowledgements

We gratefully acknowledge the support of Lee Hancock and go2 Directory Systems (http://www.go2.com) for permission to use the query data and help with this work. The Leverhulme trust funded Keith Clarke's sabbatical at City University. Four anonymous reviewers provided informative suggestions that have resulted in significant enhancements to the submitted draft of this paper.

## Large, high resolution colour figures

http://www.gicentre.org/papers/gIV07/

## References

- [1] Jaffe, A., and Naaman, M., "Generating Summaries and Visualization for Large Collections of Geo-Referenced Photographs", MIR 2006: 8th ACM SIGMM International Workshop on Multimedia Information Retrieval, Santa Barbara, CA, ACM, 2006.
- [2] Hassan-Montero, Y., and Herrero-Solana, V., "Improving Tag-Clouds as Visual Information Retrieval Interfaces", InScit2006: International Conference on Multidisciplinary Information Sciences and Technologies, Mérida, Spain. 2006.
- [3] Hammond, T., Hannay, T., Lund, B., and Scott, J., "Social Bookmarking Tools (I)", D-Lib magazine, v11(4). 2005.
- [4] Russell, T., 2006, "Cloudalicious: folksonomy over time", 6th ACM/IEEE-CS Joint Conference on Digital libraries (JCDL '06), Chapel Hill, North Carolina, p. 364, 2006.
- [5] Kerr, B., 2006, "Sketches: worth a thousand words: TagOrbitals: a tag index visualization", ACM SIGGRAPH 2006 Sketches SIGGRAPH '06, Boston, Massachusetts. 2006.
- [6] Wise, J.A., Thomas, J.J., Pennock, K., Lantrip, D., Pottier, M., Schur, A., and Crow, V., "Visualizing the Non-Visual: Spatial Analysis and Interaction with Information from Text Documents", in Card, S.K., Mackinlay, J.D., and Shneiderman, B., eds., Readings in Information Visualization: Using Vision to Think, San Francisco, Morgan Kaufmann, pp. 442-445, 1999.
- [7] Dubinko, M., Kumar, R., Magnani, J., Novak, J., Raghavan, P., and Tomkins, A., "Visualizing Tags over Time", WWW 2006, Edinburgh. 2006.
- [8] Havre, S., Hetzler, E., Whitney, P., and Nowell, L., 2002, "ThemeRiver: Visualizing thematic changes in large document collections". IEEE Transactions on Visualization and Computer Graphics, v8, p. 9-20. 2002.
- [9] Skupin, A., 2000, "From Metaphor to Method: Cartographic Perspectives on Information Visualization", IEEE Symposium on Information Vizualization, Salt Lake City, Utah, p. 91. 2000.
- [10] Milgram, S., 1977, "Psychological Maps of Paris, The Individual in a Social World", Addison-Wesley, pp. 68-90.
- [11] Yahoo! Inc., "TagMaps Web Services : Roll Your Own API - Yahoo! Developer Network". http://developer.yahoo .com/yrb/tagmaps/tagapi.html
- [12] Mehler, A., Bao, Y., Li, X., Wang, Y., and Skiena, S., "Spatial Analysis of News Sources", IEEE Transactions on Visualization and Computer Graphics, v12, pp. 765-772. 2006.
- [13] Van Dijk, S., Van Kreveld, M., Strijk, T., and Wolff, A., "Towards an evaluation of quality for names placement methods", International Journal of Geographical Information Science, v16, p. 641-662. 2002.
- [14] Fekete, J. D. and C. Plaisant. "Excentric Labeling: Dynamic Neighborhood Labeling for Data Visualization". CHI 99: the CHI is the limit, human factors in computing systems, Pittsburgh; PA, New York. 1999.
- [15] Goodchild, M., and Quattrochi, D., "Scale, multiscaling, remote sensing and GIS", in D.A. Quattrochi and M.F. Goodchild (eds), Scale in Remote Sensing and GIS, London, CRC Press, p. 1-11. 1997.
- [16] Miller, C. "A Beast in the Field: The Google Maps Mashup as GIS/2", Cartographic, v41(3), pp. 187-199, 2006.
- [17] Google Inc., 2007, KML 2.1 Reference - Google Earth. http://earth.google.com/kml/kml\_tags\_21.html
- [18] Zhang, T., Clarke, K.C., and Guan, Q., "The GIS Web Portal: Beyond Data Services", AutoCarto, Vancouver, WA. 2006.
- [19] Clarke, K.C., Guan, Q., and Zhang, T., "The Anatomy and Physiology of the GeoGrid", AutoCarto, Vancouver, WA, 2006.
- [20] He, D., Goker, A., Harper, D., "Combining evidence for automatic Web session identification", Information Processing and Management 38(5), pp. 727-742, 2002.

Slingsby, A., Dykes, J., Wood, J. and Clarke, K., "Interactive Tag Maps and Tag Clouds for the Multiscale Exploration of Large Spatio-temporal Datasets", Information Visualization 07, (E. Banissi, Eds.), pp. 497-504, IEEE Computer Society, Zurich, 2007.