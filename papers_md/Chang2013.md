## Exploring Entities in Text with Descriptive Non-photorealistic Rendering

by

Meng-Wei Chang

A thesis submitted in conformity with the requirements for the degree of Master of Science Faculty of Science University of Ontario Institute of Technology

Copyright c© 2012 by Meng-Wei Chang

## Abstract

We present a novel approach to text visualization called descriptive non-photorealistic rendering which exploits the inherent spatial and abstract dimensions in text documents to integrate 3D non-photorealistic rendering with information visualization. The visualization encodes text data onto 3D models, emphasizing the relative significance of words in the text and the physical, real-world relationships between those words. Analytic exploration is supported through a collection of interactive widgets and direct multitouch interaction with the 3D models. We applied our method to analyze a collection of vehicle complaint reports from National Highway Traffic Safety Administration (NHTSA), and through a qualitative evaluation study, we demonstrate how our system can support tasks such as comparing the reliability of different makes and models, finding interesting facts, and revealing possible causal relations between car parts.

Keywords: Illustrative Visualization, Integrating Spatial and Non-Spatial Data, Text Visualization, User Interfaces

## Acknowledgements

I would like to thank my supervisor Dr. Christopher Collins for his guidance and support throughout my graduate studies. I would like to thank my thesis committee members for their feedback and helpful comments.

I would also like to thank my friends in the vialab (Rafael, Brittany, Erik, Zack and Tanvir), who gave me valuable ideas about my thesis and being there for me when I needed a break from work.

## List of Publications

The following publication resulted from the research presented in this thesis:

Meng-Wei Chang, Christopher Collins. Exploring Entities in Text with Descriptive Nonphotorealistic Rendering. (To Appear) In Proc. of the 2013 IEEE Pacific Visualization Symposium (PACIFICVIS '13). 2013.

## Contents

| 1 Introduction   | 1 Introduction    | 1 Introduction                      | 1 Introduction                                                       |   1 |
|------------------|-------------------|-------------------------------------|----------------------------------------------------------------------|-----|
|                  | 1.1               | Motivation . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . .                    |   2 |
|                  | 1.2               | Approach . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . .                    |   2 |
|                  | 1.3               | Contribution . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . .                    |   3 |
|                  | 1.4               | Organization . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . .                    |   4 |
| 2                | Literature Review | Literature Review                   |                                                                      |   5 |
|                  | 2.1               | Fundamentals . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . .                    |   5 |
|                  | 2.2               | Descriptive Rendering . . .         | . . . . . . . . . . . . . . . . . . . . . . . . .                    |   7 |
|                  | 2.3               | Non-Photorealistic Rendering        | . . . . . . . . . . . . . . . . . . . . . . . .                      |  10 |
|                  | 2.4               | Integrated Visualization . .        | . . . . . . . . . . . . . . . . . . . . . . . . .                    |  13 |
|                  | 2.5               | Focus+Context Techniques .          | . . . . . . . . . . . . . . . . . . . . . . . . .                    |  15 |
|                  | 2.6               | Design for Touch Interface .        | . . . . . . . . . . . . . . . . . . . . . . . . .                    |  17 |
| 3                | Problem Analysis  | Problem Analysis                    |                                                                      |  19 |
|                  | 3.1               | Problem . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . . . .                    |  19 |
|                  | 3.2               | Use Case: Vehicle Complaint Reports | . . . . . . . . . . . . . . . . . . . .                              |  21 |
|                  |                   | 3.2.1                               | Requirements and Tasks . . . . . . . . . . . . . . . . . . . . . . . |  21 |
| 4                | Data Processing   | Data Processing                     |                                                                      |  23 |
|                  | 4.1               | Entity Vocabulary . . . . .         | . . . . . . . . . . . . . . . . . . . . . . . . .                    |  23 |
|                  |                   | 4.1.1 .                             | Keyword Hierarchy . . . . . . . . . . . . . . . . . . . . . . . . .  |  24 |
|                  |                   | 4.1.2 . . . . .                     | Refinement . . . . . . . . . . . . . . . . . . . . . . . . .         |  25 |
|                  |                   | 4.1.3 . . . . .                     | Limitations . . . . . . . . . . . . . . . . . . . . . . . . .        |  25 |
|                  | 4.2               | Semantic Relations . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . .                    |  26 |
|                  |                   | 4.2.1 . . . . . . .                 | Tagging . . . . . . . . . . . . . . . . . . . . . . . . .            |  26 |

|     |                                                                              | 4.2.2 .                                                                      | Scoring . . . . . . . . . . . . . . . . . .                                  | . . . . . . . . . . . . . . 27   |
|-----|------------------------------------------------------------------------------|------------------------------------------------------------------------------|------------------------------------------------------------------------------|----------------------------------|
|     |                                                                              | 4.2.3                                                                        | Limitations . . . . . . . . . . . . . . . .                                  | . . . . . . . . . . . . . . 28   |
|     | 4.3                                                                          | Model                                                                        | Segmentation . . . . . . . . . . . . . . .                                   | . . . . . . . . . . . . . . 28   |
| 5   | Designing                                                                    | Descriptive                                                                  | Non-photorealistic Rendering                                                 | 29                               |
|     | 5.1                                                                          | 3D Visualization .                                                           | . . . . . . . . . . . . . . . .                                              | . . . . . . . . . . . . . . 30   |
|     |                                                                              | 5.1.1                                                                        | Rationale . . . . . . . . . . . . . . . . .                                  | . . . . . . . . . . . . . . 30   |
|     |                                                                              | 5.1.2                                                                        | Visual Mapping . . . . . . . . . . . . . .                                   | . . . . . . . . . . . . . . 32   |
|     |                                                                              | 5.1.3                                                                        | Stylized Rendering . . . . . . . . . . . .                                   | . . . . . . . . . . . . . . 33   |
|     |                                                                              | 5.1.4                                                                        | Selection . . . . . . . . . . . . . . . . . .                                | . . . . . . . . . . . . . . 34   |
|     |                                                                              | 5.1.5                                                                        | Design Trade-offs . . . . . . . . . . . . .                                  | . . . . . . . . . . . . . . 35   |
|     | 5.2                                                                          | Lens Widget . . . . . . . .                                                  | . . . . . . . . . . . .                                                      | . . . . . . . . . . . . . . 37   |
|     |                                                                              | 5.2.1                                                                        | Spatial Interaction . . . . . . . . . . . .                                  | . . . . . . . . . . . . . . 39   |
| 5.3 | Heatmap Widget . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Heatmap Widget . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Heatmap Widget . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 39                               |
|     |                                                                              | 5.3.1 Layout . . .                                                           | . . . . . . . . . . . . . . . .                                              | . . . . . . . . . . . . . . 41   |
|     | 5.4                                                                          | Document Widget . . . . . . . . . .                                          | . . . . . . .                                                                | . . . . . . . . . . . . . . 42   |
|     | 5.5                                                                          | Data Filters . . . . . . . . . .                                             | . . . . . . . . . .                                                          | . . . . . . . . . . . . . . 43   |
|     |                                                                              | 5.5.1                                                                        | Time Widget . . . . . . . . . . . . . . .                                    | . . . . . . . . . . . . . . 43   |
|     |                                                                              | 5.5.2                                                                        | Hierarchy Widget . . . . . . . . . . . . .                                   | . . . . . . . . . . . . . . 44   |
|     |                                                                              | 5.5.3                                                                        | Compact View . . . . . . . . . . . . . .                                     | . . . . . . . . . . . . . . 44   |
|     | 5.6                                                                          | Design for Touch                                                             | Surface . . . . . . . . . . . . .                                            | . . . . . . . . . . . . . . 45   |
|     |                                                                              | 5.6.1                                                                        | Semantic Zones . . . . . . . . . . . . . .                                   | . . . . . . . . . . . . . . 45   |
|     |                                                                              | 5.6.2                                                                        | Gesture Design . . . . . . . . . . . . . .                                   | . . . . . . . . . . . . . . 46   |
|     |                                                                              | 5.6.3                                                                        | Visual Feedback . . . . . . . . . . . . . .                                  | . . . . . . . . . . . . . . 49   |
| 6   | Enabling Analysis                                                            | Enabling Analysis                                                            | Enabling Analysis                                                            | 51                               |
|     | 6.1                                                                          | Heatmap Perspective .                                                        | . . . . . . . . . . . . . .                                                  | . . . . . . . . . . . . . . 51   |
|     | 6.2                                                                          | Comparison . . . .                                                           | . . . . . . . . . . . . . . . .                                              | . . . . . . . . . . . . . . 54   |
|     | 6.3                                                                          | Aggregation . . . . . .                                                      | . . . . . . . . . . . . . .                                                  | . . . . . . . . . . . . . . 55   |
| 7   | Implementation                                                               | Implementation                                                               | Implementation                                                               | 59                               |
|     | 7.1                                                                          | Environment and Architecture . . . . . .                                     | . . . .                                                                      | . . . . . . . . . . . . . . 59   |
|     | 7.2                                                                          | Implementation Challenges . . . . . . .                                      | . . . . .                                                                    | . . . . . . . . . . . . . . 60   |
|     |                                                                              | 7.2.1                                                                        | Order Independent Transparency . . . .                                       | . . . . . . . . . . . . . . 61   |
|     |                                                                              | 7.2.2 Cache and Stabilization                                                | . . . . . . . . .                                                            | . . . . . . . . . . . . . . 62   |

|                   | 7.2.3 Multi-Touch Heuristics . . . . . . . . . . . . . . . . . . . . . . . . 63 Scenarios and Evaluation 65 8.1 Scenarios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 65   |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                   | 8.1.1 Spatial Exploration . . . . . . . . . . . . . . . . . . . . . . . . . . 65                                                                                                                       |
|                   | 8.1.2 Vehicle Comparison . . . . . . . . . . . . . . . . . . . . . . . . . . 66                                                                                                                        |
|                   | 8.1.3 Retrospective Analysis . . . . . . . . . . . . . . . . . . . . . . . . 66                                                                                                                        |
| 8.2               | Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 67                                                                                                                    |
| 8.2               | 8.2.1 Methodology . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 67                                                                                                                         |
| 8.2               | 8.2.2 Data Collection . . . . . . . . . . . . . . . . . . . . . . . . . . . . 69                                                                                                                       |
| 8.2               | 8.2.3 Discussion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 69                                                                                                                      |
| 8.2               | 8.2.4 Participant Feedback . . . . . . . . . . . . . . . . . . . . . . . . . 71                                                                                                                        |
| 8.2               | 8.2.5 Summary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 72                                                                                                                         |
| 8.2               | 9 Conclusion and Future Work 74                                                                                                                                                                        |
| 8.2               | 9.1 Contributions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 74                                                                                                                 |
| 8.2               | Limitations                                                                                                                                                                                            |
|                   | 9.2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 75                                                                                                                             |
|                   | 9.3 Future Work . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                    |
|                   | 75                                                                                                                                                                                                     |
| Bibliography      | 77                                                                                                                                                                                                     |
| A Study Procedure | 83                                                                                                                                                                                                     |

## List of Figures

|   2.1 | WordsEye. . . . . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . 8   |
|-------|---------------------------------------------------|-------------------------------------|
|   2.2 | Wordle. . . . . . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . 9   |
|   2.3 | Importance-Driven Volume Rendering. . . .         | . . . . . . . . . . . . . . . . 12  |
|   2.4 | CarComVis. . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . 14  |
|   2.5 | Extended Excentric Labelling. . . . . . . . .     | . . . . . . . . . . . . . . . . 17  |
|   3.1 | Complaint Report. . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . 20  |
|   3.2 | NHTSA Complaint Search Interface. . . . .         | . . . . . . . . . . . . . . . . 21  |
|   4.1 | Meronomy Structure. . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . 24  |
|   5.1 | Interface Overview . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . 31  |
|   5.2 | Interactive Selection . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . 34  |
|   5.3 | Trade-offs . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . . . . . 36  |
|   5.4 | Lens Interaction . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . . . . . 37  |
|   5.5 | Lens Depth . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . 38  |
|   5.6 | Heatmap schematic . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . 40  |
|   5.7 | Document Widget . . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . 42  |
|   5.8 | Interactive Filters . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . 43  |
|   5.9 | Compact Filters . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . 43  |
|  5.10 | Visual Feedback . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . 48  |
|   6.1 | Heatmap Perspectives. . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . 52  |
|   6.2 | Comparison View. . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . 56  |
|   6.3 | Aggregation View. . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . 57  |
|   7.1 | System Architecture. . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . 60  |
|   7.2 | Order Independent Transparency. . . . . . .       | . . . . . . . . . . . . . . . . 61  |

| 8.1     | Study Setup. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 68                                                                                   |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8.2 9.1 | Widget Usage Visualization. . . . . . . . . . . . . . . . . . . . . . . . . . 71 Other Uses. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 76 |

## List of Tables

|   2.1 | List of Visual Variables. . . . . . . . . . . . . . . . . . . . . . . . . . . . 6   |
|-------|-------------------------------------------------------------------------------------|
|   6.1 | Sample Perspective-based Scores. . . . . . . . . . . . . . . . . . . . . . . 53     |

## Chapter 1

## Introduction

Many types of text data are generated and archived on a daily basis, such as diaries, blogs and incident reports. These documents contain a wealth of information that can be extracted and analyzed such as various statistical measures, grammatical structures and lexical semantics. The field of Information Visualization (InfoVis) deals with the visual representation of these documents to amplify human cognition [11], in particular, to summarise and explore the dataset. While there are a broad range of InfoVis techniques for text documents, few visualization applications leverage the fact that text documents can have real-world dimensions such as words referring to physical subjects or inherent spatial structures. Rather then showing these dimensions in a recognizable form, these applications present abstract renderings that are out of context.

Consider a review article of a bicycle, it contains words referring to bicycle parts that have real-world counterparts, there are also inherent spatial relations among different bicycle parts. Now, consider the popular technique of word-clouds (e.g., [50]): the visualization arranges words with respect to frequency, including the physical words which describe the bicycle components. However, the rendering is rather arbitrary, the final product does not resemble a bicycle and the placement of the words do not suggest any spatial relationships.

In this work, we introduce descriptive non-photorealistic rendering, a hybrid approach for text analytics that leverages the real-world dimensions in text document. This process creates information-rich visuals such that the significant parts appear to "popout" to the viewers, while retaining shapes and forms that are easily recognizable and in context with real-world expectations.

## 1.1 Motivation

There are many text collections about physical things, and information visualization generally summarizes these documents with an abstract presentation. While these visualizations are easy to understand, they are typically disconnected from the real world and have no physical resemblance to the subject matter in the text. In another words, we do not seem to be taking advantage of existing familiarity of the subject matter. Creating this link may have several benefits; first it is immediately obvious upon viewing what the text documents are about; and second, it opens up a wide array of exploration opportunities because the physical/spatial dimension becomes available. Many applications already exhibit these properties, though not necessarily for text visualization. For example consider map applications with a point-of-interests overlay, the map exposes the spatial attributes while the point-of-interests provides the abstract semantics.

The second part of our motivation came from illustrations of objects found in technical or medical materials, these illustrations are often drawn in a way to attract the viewer's attention to specific parts of the illustration. This stylistic approach, known as Non-Photorealistic Rendering (NPR) outshines traditional photographic pictures in its capability to carry a specific message to the viewers. For example, putting emphasis on sub sections of the image such that they pop-out visually, thus making the region more salient while retaining enough visual information that the object is easily recognizable. This type of technique is fairly common in the Scientific Visualization community where volumetric data are often differentiated with colour and texture. However, such techniques are less commonly used in InfoVis as most illustrations do not depict physical objects.

In this work, we want to explore ways of combining our two motivations together into a single interactive visualization: a system that can be used to summarize text documents pertaining to physical artifacts by means of NPR techniques.

## 1.2 Approach

There are several challenges that need to be addressed to successfully merge abstract text visualization with NPR illustrations: finding a way to formally define the subject matter, encode the NPR graphics, and finally create interactions to navigate and to explore the underlying dataset.

For the first problem, we extracted from the text documents the physical noun keywords that make up the subject matter. A meronomy (part-of) relationship is used to link the noun entities together to from a hierarchy representing the physical parts of the subject. We then segmented 3D models that represent the subject into different geometric groups to match our hierarchy, creating a 1-to-1 mapping between the keyword ontology and the 3D model components.

Second, we defined the semantic relations that we want to visualize, which are occurrence and co-occurrence relations of the physical entities in the text. We created a mapping function that takes the entity relations as parameters and outputs a stylized graphical effect which is applied to the geometric components, this is used to denote the level or strength of the semantic relations. The subject matter can then be reconstructed with the aforementioned hierarchy of parts, creating the main view of our visualization that showcases the entities with highly scored relations.

Lastly, to enable exploration of data, we designed a set of widgets to perform filter and drill-down operations. The widget are built to take advantage of the exposed spatial dimensions, by operating over regions of space as well as over individual entity elements.

We call our approach descriptive non-photorealistic rendering, as we combined the summarization of thousands of documents with the message-carrying nature of nonphotorealistic illustrations.

To demonstrate our application in a realistic context, we applied our methods to analyze a text corpus of vehicle complaint documents from the US National Highway Traffic Safety Administration (NHTSA). We conducted a system evaluation study with 12 participants. Our goal is to asses if, and how a person can use the visualization to facilitate his/her analytical tasks.

## 1.3 Contribution

This work describes descriptive non-photorealistic rendering, a novel approach for visualizing text documents with both concrete and abstract attributes. By combining the different semantics into a single view and using non-photorealistic rendering techniques, we created an engaging visualization that can be related to the real world.

## 1.4 Organization

Chapter 2 provides a literature review that discusses related work and research that served as our inspirations. Chapter 3 discusses the problem and our solution, it also introduces our working dataset for the remainder of this work. Chapters 4, 5 and 6 discuss our visualization designs. In Chapter 7 we describe our system architecture and solutions to usability issues encountered during implementation phase. Chapter 8 contains our evaluation and use case scenarios. Finally, in Chapter 9 we summarize our contributions and discuss avenues for future work.

## Chapter 2

## Literature Review

There are primarily six different research areas that are relevant to our work. The fundamentals of information visualization, a process of transforming data into interactive graphic, forms the basis of our work on text summarization. Section 2.2, Descriptive rendering, reviews several text-to-scene applications. A discussion of why NPR is beneficial is next, followed by recent examples of visualizations that combine abstract and real-world concepts. Next, we review the role of using lens as a focus+context interaction technique. Finally, we review in brief the designs for touch interfaces.

## 2.1 Fundamentals

Visualization revolves around the process of mapping and representing data or concepts graphically such that they are visible to the human eye. Visualization, in theory, takes advantage of the human perceptual system to rapidly understand what the data is communicating to the readers.

Foremost we want to recognize that human visual system is limited; we can only perceive a small fraction of the entire spectrum of light, and of our field of vision, only a small area is truly in focus. However, there is a small set of visual properties that can be detected extremely rapidly (comparatively to other sensory systems) and accurately by low-level perceptual system known as preattentive processing [53]. In theory, this perceptual system deals with the extraction of specific graphical features without the need to consciously focus attention on the details, allowing viewers to spot salient and outlier data in a single glimpse. For example, picking out a red circle out of a group of blue circles is considered instantaneous, barring any visual abnormalities. In terms of design, exploitation of preattentive processing can greatly increase the rate of comprehension and ease of use.

For establishing clear visual communication, it is crucial to have a set of visual building blocks that can be grouped and arranged to convey information. Much of the initial work came from the field of cartography, particularly with the ideas of marks and visual variables from Bertin [6]. Bertin defined seven variables, including position, size, shape, value, colour, orientation and texture. Each visual variable can have certain characteristics that can be used to determine which of the seven visual variables is the most appropriate visual representation. These characteristics include properties such as selective, associative, quantitative, and ordered. A summary table below outlines the relationship between each variable and its attributes.

Table 2.1: List of visual variables and their characteristics, adapted from [12]

|              | Position   | Size   | Shape   | Value   | Colour   | Orientation   | Texture   |
|--------------|------------|--------|---------|---------|----------|---------------|-----------|
| Selective    | Yes        | Yes    | Maybe   | Yes     | Yes      | Yes           | Yes       |
| Associative  | Yes        | Yes    | Maybe   | Yes     | Yes      | Yes           | Yes       |
| Quantitative | Yes        | Maybe  | No      | No      | No       | No            | No        |
| Ordered      | Yes        | Yes    | No      | Yes     | No       | No            | No        |

With the building blocks in place, the next step is a formal process for building a visualization system. There are several key contributions in this area. More specifically, the visualization pipeline from Card et al. [11] describes a step-by-step process of data manipulation and mapping as follows:

- Analysis: Normalization of raw data for visualization
- Filter: Select subsections of data to be visualized
- Mapping: Find the appropriate visual representations
- Rendering: Transform data into image data

For an interactive visualization, these stages are not a linear, one-off process. The stages of Filter, Mapping and Rendering form a repetitive loop as the users change parameters to explore different parts of the visualization. The next part is finding interesting information within the visual presentation, it is often through exploration that enables users to find and extract interesting data. One process of facilitating useful graphical-based exploration is advocated in Shneiderman's "information seeking mantra" [44] and can be broken down into these specific tasks:

- Overview: See and summarize the entire collection
- Zoom: Zoom in on items of interest
- Filter: Removal of uninteresting items
- Detail-on-Demand: Select item/group and get details when needed
- Relate: View how an item relates to others
- History: Keep a history of actions to support undo and redo
- Extract: Allow extraction of subsections

Each task can then be further broken down by different types of interaction techniques. Careful consideration should also go into each task to determine if it is actually appropriate for the data and problem at hand.

## 2.2 Descriptive Rendering

Descriptive illustration can be considered to be a sub-field of computer graphics, which focuses on static illustrations or an animated sequence of images based on text input. It can be considered as a text-analytic tool because it renders the text in a literal sense or through some kind of interpretive representation. Systems that attempt to do literal renderings are concerned with understanding of natural languages, whereas interpreted rendering systems tend to involve user intentions. Here we look at several examples.

Though strictly speaking not a text-to-scene application, the IBIS application from Seligmann and Feiner renders a 3D scene based on a set of user-provided rules [43]. These rules specify which object and locations in the 3D scene have higher degrees of interest. The application itself evaluates these rules and determines the optimal viewing perspective, andd the application adjusts the lighting conditions as a way to draw attention to specific details in the scene. To our knowledge this is one of the first systems where a preconstructed scene can be modified by text input.

One of the most fully-realized text-to-scene generation applications is WordsEye [15]. WordsEye uses a combination of grammatical rules and heuristics to determine subjects and their actions. These subjects are mapped against a large repository of 3D models, and the verb actions are mapped to predefined poses. One of the interesting features WordsEye strives for is the preservation of spatial relations among subjects in the text, for example: "The cat is on the table. The cup is on the cat." will render a cup on top of a cat on top of a table (See Figure 2.1). However, WordsEye is limited by the inherent ambiguities in written language and the accuracy of its semantic interpretation. WordsEye also works best for a single document, and is not meant for collections of text.

Figure 2.1: WordsEye rendering of "The cat is on the table. The cup is on the cat."

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000000_55f044103776c8aa4e0ac6c364361604a0e78112ca3b0454526e4425078a40d8.png)

[Figure Type]: Illustration

This figure is a 3D-rendered illustration depicting a stylized black cat standing on a white, octagonal-topped pedestal table with three curved legs. The background consists of a flat gray plane representing the ground and a solid light-blue rectangle above it, likely symbolizing the sky or a simplified horizon. A vertical white cylinder (possibly representing a lamp post or structural element) rises behind the cat, partially obscured by its body.

Technical relevance:
- The scene appears to be a test render or conceptual visualization, possibly for evaluating rendering engines, object placement, occlusion handling, or lighting in a virtual environment.
- The lack of texture, shadows, or environmental detail suggests this may be a low-fidelity mockup or early-stage design asset.
- The composition centers the cat as the focal point, with the table providing scale and context. The blue-gray background division may indicate a separation between sky and ground planes, common in basic 3D scene setups.
- No text, labels, or annotations are present; thus, no quantitative data or system architecture can be inferred.

Key takeaways:
- The image serves as a visual representation rather than a data-driven or functional diagram.
- It may be used for illustrative purposes in technical documentation related to computer graphics, virtual environments, or product prototyping.
- The simplicity of the scene emphasizes form and spatial relationships over realism or detail.

Another example of text-to-scene generation is CarSim [36], which uses a similar logical processing and rendering process, but is specifically designed to deal with the recreation of car accidents by parsing traffic accident reports. Where CarSim differs is that it tries to generate an animated sequence by inferring the speed and direction of vehicles from the text content. However, it is less concerned with the literal representation of the car, but rather it concentrates on the situation surrounding the incident.

On the interpretive side, a popular example is the web-based application called Wordle [50] (See Figure 2.2). Unlike previous systems mentioned above, Wordle does not perform any semantic inferences on the underlying text, it rather collects frequency statistics of each word token and encodes the frequencies as font sizes. Unlike the closely related tag cloud, Wordle offers more creative freedom in varying typography and colours, which are all interactively chosen by the user. Thus it is possible to create interpretive art works based on social and cultural norms, for example using the green colour to represent topics about money and finance. Later variations such as Tagul took this idea further by binding the placement of the words to specific geometric shapes and outlines, which further strengthens how people can create their own interpretations and expose the underlying themes [1]. For example, a text article about love can be place inside a shape of a heart, instilling the idea that it is emotionally based. However, because these creations are not usually linked to their original text, it can be questionable whether these are proper tools for text analysis.

Figure 2.2: A Wordle rendering of a vehicle complaint report.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000001_8263c858809c4819a16954d56bb87064e6bb5dddfa65de06b3cf50433d3bd6f6.png)

[Word Cloud]: The image displays a word cloud composed of various terms related to automotive electrical and mechanical issues, particularly concerning fuel pumps. Key terms include "pump," "fuel," "electrical," "mechanic," "discovered," "causing," "time," "top," "fix," "problems," "stated," "Sebrings," "Dodge," "shorted," "caused," "install," "heat," "small," "causes," "plastic," "connection," "connecting," "sealed," "saturated," "recall," "large," "contacted," "ruling," "drawing," "new," "well," "circuit," "price," "burned," "pulled," "advised," "ignited," "open," "plug," "due," "melt," "stalling," "hole," "connectors," "models," "Calibur," "Chrysler," "potential," "experiencing," "purchase," "contacts," "dollars," "many," "way," "therefore," "happened," "nearly," "amps," "Sebrings," "Dodge," "shorted," "caused," "install," "heat," "small," "causes." The words vary in size, with "pump" and "fuel" being the most prominent, indicating their central importance in the context of the document. The word cloud suggests a discussion around issues related to fuel pumps, electrical problems, and mechanical failures, possibly involving specific car models like Dodge and Chrysler. The presence of terms like "shorted," "caused," and "heat" implies a focus on electrical faults and their consequences. The word "recall" suggests that there might be a product recall or a known issue with certain vehicles. Overall, the word cloud provides a visual summary of key topics and concerns related to automotive fuel pump and electrical system issues.

Another example is calligraphic packing [58], which takes a more liberal, artistic approach. This research visualizes single words by distorting individual glyphs to fit into 2D regions. Creative freedom is given to the people to choose which image best represents the word, as well as the amount of acceptable distortion. However, due to concentration on artistic style, the legibility of the actual words after the distortion transformation is not guaranteed.

## 2.3 Non-Photorealistic Rendering

Since the infancy of computer graphics, researchers have long been looking at ways to render photorealistic images that are nearly indistinguishable from a photograph taken by a camera. In recent years, however, another area of computer graphics research has been looking in the opposite direction: Non-Photorealistic Rendering. Non-Photorealistic Rendering can be described as any computer generated graphics that do not involve the accurate simulation of the behaviour of light. While photorealism has long been the holy grail in graphics research, there are compelling reasons for using NPR techniques. First, NPR images are judged based on their ability to communicate a specific message to their viewers, thus they are driven to emphasize features in a scene or some underlying attributes [23]. This is in contrast with photorealistic rendering where the goal is to compare the rendering against a ground-truth image. Second, often times it is undesirable to preserve a high degree of realism, reflections, shadows and other natural lighting phenomena may obstruct or create false-positive surface details. NPR can choose to ignore the natural laws of physics, and instead choose to focus on different abstractions such that the illustration can be meaningful to people from different fields. Since there are multitudes of possibilities in NPR, this section solely focuses on prior works that related to our work here, or served as our inspirations.

Images found in technically written materials, or those of instructional manuals are quite different from those found in photo scrapbooks. The key point, as stated above, is that communication is valued above realism. Early works by Gooch et al. uncovered common themes in technical illustrations and ways to automate some of these properties [22]. Gooch et al. modified the conventional shading algorithm to use a two-tone approach that shifts from warm-colours to cool-colours, in addition, they added edge lines and removed shadows. Illustrations created in this fashion have major benefits over photography. One, strong lighting effects under the conventional shading model are reduced, thus preserving the surface details under the light patches. Two, the removal of shadow regions shows the hidden details that were not previously visible. Other NPR shading techniques also exist, for example those that emulate the simplistic cartoon styles known as cel-shading and toon-shading [29]. Generally speaking, cel-shading and toon-shading map the intensity of light from a continuous function into discrete values, creating distinct contours where the values change as if shaded by a marker. Still other works look at the simulation of physical materials, for example textures as halftones to simulate stylistic artistic sketches [20], and pen-and-ink illustrations [40]. However it is semi-automatic as some human input is required for the right combination of textures, normal maps and other special effects.

Another major benefit of NPR is that it can be used to simplify or accentuate geometric features. By taking advantage of visual perception capabilities of seeing continuities and surfaces as dictated by Gestalt Principals [53], humans can see and complete entire shapes with just a few geometric primitives. Feature extraction, which revolves around the detection and isolation of shapes and primitives, can be used to achieve this goal.

Feature extraction can be done in either 2D or 3D spaces. The 2D algorithm is image based, and based upon calculating the a discontinuity value of a pixel against its neighbouring pixels [21]. The discontinuity can take on several types, for example colour, normal and depth. A square matrix, called a kernel, is used as a convolution operator to evaluate a measure of discontinuity of each pixel in the image. Any pixels with a discontinuity measure that fall below a specified threshold are discarded, the remaining pixels are collected and aggregated into higher level geometric primitives. In 3D space, features can be classified under the broad categories of ridges, valleys and silhouettes. Ridges are formed by two front facing polygons with dihedral angle between 0 to 180, similarly, valleys are front facing polygons with dihedral angle between 180 to 360, both of these are exclusive, as an angle of 0 or 180 results in a flat surface. Lastly, silhouette edges are formed by the shared edge of front-facing polygons and back-facing polygons. Raskar [37] computes these 3D features without connectivity information by extruding additional faces per polygon. In addition, since the features are geometric quads, additional processing can be performed on these quads such that they can be rendered in a multitude of ways. However, because the extrusions are performed on all sides of the polygon, the algorithm introduces extraneous faces, which are hidden by existing geometries through back-face culling. Hermosilla [27] took this idea further by moving the extrusion process to modern graphic pipeline's geometry shader, removing the need to perform the computations on the CPU. It should be noted that in an interactive environment, geometric features are generally view dependent in both 3D and 2D scenarios, and this usually means that feature extraction operations need to run on a per frame basis.

When it comes to expressiveness, NPR rendering styles can be used to convey a variety of semantics. Of particular interest to us is the idea of uncertainty: graphics that are visible to the viewer, but also convey a sense of error and inaccuracy. Research in ancient architectural reconstructions found that straight, solid strokes convey a higher degree of certainty than strokes that are drawn faded and curved [30, 47]. The relevance here to our work is that we use this type of technique to convey objects that are not in the focused context.

Figure 2.3: Importance-Driven Volume Rendering [51]. c©2004, IEEE. Reprinted with permission.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000002_faeb9ada04135fe1bdeb731025daca63af5a7754818e3a2c9eb4ad327af1c23e.png)

[Figure Type]: Scientific illustration of a biological specimen (likely an insect or small arthropod) embedded within a transparent, segmented casing or container, shown in three sequential views from top to bottom.

Detailed explanation:
The image displays three horizontally aligned panels, each showing the same object — a yellowish-brown, elongated organism with visible segmentation and appendages — positioned inside a translucent green-tinted cylindrical or tubular structure. The structure appears to be a biological or experimental housing, possibly a larval case, pupal chamber, or artificial rearing tube. In each panel, the organism is oriented similarly, suggesting a time-series or comparative view of its position or development stage.

Key visual features:
- The organism exhibits morphological details such as a head capsule, thoracic segments, and abdominal tapering, consistent with holometabolous insect larvae or pupae.
- The surrounding medium is semi-transparent, allowing visualization of internal structures while maintaining structural integrity.
- The green casing has reinforced or sealed ends, with one end appearing capped or closed, and the other open or fitted with a mesh-like interface.
- No text, labels, scale bars, or annotations are present in the image; therefore, no quantitative data, axis units, or legend categories can be extracted.

Technical relevance:
This figure likely originates from entomological, developmental biology, or pest management research. It may illustrate:
- Stages of metamorphosis within a protective casing.
- Effects of environmental conditions (e.g., humidity, temperature) on development, if the green tint represents a controlled atmosphere or chemical treatment.
- Structural analysis of natural or synthetic pupal cases using imaging techniques like micro-CT or confocal microscopy.
- Comparative morphology across developmental stages or treatment groups.

Without accompanying text or metadata, the exact context remains inferential, but the visual content strongly suggests a focus on internal morphology and containment dynamics in a biological system.

Key takeaways:
- The figure presents a static, multi-panel visualization of a single biological entity within a structured environment.
- Emphasis is on spatial relationship between the organism and its housing, not on quantitative measurement.
- Absence of labels implies this image is part of a larger figure set where context is provided elsewhere in the document.
- The consistent orientation and framing suggest controlled observation rather than random sampling.

Another branch of non-photorealistic rendering deals with semantic segmentation of objects in the scene, examples are illustrations found in science and medical literature where specific parts are accentuated using different colours. This is done in order to differentiate focus and non-focus regions in the final illustration. These types of NPR techniques are particularly prominent in the Scientific Visualization community, where they deal with visibility issues to ensure that semantically important objects are easily visible and to provide features to deal with occlusion. For example, Viola et al. used an importance-driven function to determine the visibility of objects [51]. In their work numerical scores are assigned to volumetric components such that more important objects are rendered more opaque than objects of lesser importance (See Figure 2.3). A screen door transparency technique is introduced to ensure overall visibility by rendering holes into the outermost volumetric layers. The idea of segmentation and context is taken further by Tietjen et al., who describe a segmentation scheme that partitions different volumes into focus, near focus and context categories [48], with the following semantics:

- Focus object: Current focus and is emphasized.
- Near focus object: Object for understanding spatial location or interrelations.
- Context Object: All other objects in the scene.

The segmentation allows for further accentuation of specific regions, while still providing enough background context to understand the subject matter.

## 2.4 Integrated Visualization

Traditionally, Information Visualization deals with abstract data, while Scientific Visualization deals with visualization of concrete subjects such as physical or anatomical objects. However, while these are two distinct communities, the division is not always obvious. Many applications combine elements and techniques from both fields, though the two sides remain separate disciplines. As data becomes more heterogeneous, new approaches for data visualization make the case of whether the boundary should exist or not, as illustrated by recent attention to discuss the similarities and differences between the two groups [24, 26]. The SciVis community in particular has adopted techniques and practices that are traditionally in the InfoVis community. A well-known example is the volumetric visualization from Doleisch et al., which uses multiple coordinated views in addition to linking and brushing techniques to further help the exploration process [16].

For a more hybrid space approach between InfoVis and SciVis, Balabanian et al. placed hierarchical renderings of human anatomy inside an interactive balloon-tree graph [3]. In this graph, each anatomical object occupies a node, and is arranged by logical hierarchy. The colours, size and arrangement of the nodes are dictated by abstract semantics, such as what is currently selected, filtering operations, and relations among the anatomical parts. The 3D rendering supports SciVis operations such as viewing, slicing and picking of objects. Changes are linked and propagated across relevant nodes and volume renderings.

In the InfoVis space, research by Sedlmair et al. examined enriching InfoVis visualizations with 3D models [42]. In this work, they presented two applications, CarComVis, which allows users to explore intercommunication among vehicle components, and LibVis, which explores environmental reading in a library setting. Neither one is explicitly about physical objects, but contains inherent spatial information for reconstructing a 3D representation: an automobile model for CarComVis and a virtual library environment for LibVis. Sedlmair et al. explore different types of integration techniques, including the usage of multiple coordinated views and a total immersion environment where the user is in a virtual world. Subjective feedback from their study suggested a strong desire for integration of 3D visualizations into traditional visualization and work flow. Our work in this thesis is perhaps mostly closely associated with CarComVis (see Figure 2.4), however our renderings are driven by unstructured text, and our interactions are directly applicable to the visualization itself rather than through multiple coordinated views.

Figure 2.4: User interface for CarComVis [42]. c©2009, Springer. Reprinted with permission.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000003_b1a3c94019319ced54036bdeda773933a427c816cd2f8f2ecdeb830be79f696a.png)

[Figure Type]: System Architecture / Diagnostic Interface Visualization

This figure presents a composite technical interface from an automotive diagnostic and visualization system, specifically tailored for BMW vehicles (as indicated by “BMW CarComViz” in panel c). The overall layout consists of three distinct panels labeled (a), (b), and (c), each serving a specific function in real-time vehicle communication analysis.

Panel (a) — Autobahn View:
- Title: “Autobahn View”
- Subtitle/Channel Label: “A-CAN EGS_EL, DKG”
- Description: This panel displays a timeline-based CAN bus message stream over time (horizontal axis), with vertical markers indicating specific timestamps. The timeline spans approximately 00:00:05.988 to 00:00:06.190 seconds.
- Message Channels: Multiple rows represent different CAN nodes or messages:
  - “JBBF”
  - “DME1, EGS_EL, EKP, GWS, DKG, PCU, EME, SME”
  - “EKP”
- A red cursor hovers at timestamp “00:00:06,046 434”, triggering a tooltip that shows:
  - “Klemmen” (Terminals)
  - “CAS”
  - Hexadecimal data: “78 8C 8A DD D2 01 C0 00”
- Bottom ruler: Time scale with millisecond precision, showing synchronized timestamps across channels.
- Technical relevance: This view allows engineers to inspect raw CAN bus traffic in real time, correlate messages across multiple ECUs (Electronic Control Units), and debug communication issues on the A-CAN bus (used for engine, transmission, and chassis systems).

Panel (b) — Messages from:EGS_EL, DKG:
- Title: “Messages from:EGS_EL, DKG”
- Table Columns:
  - “Time” (timestamp in HH:MM:SS,mmm format)
  - “Nachricht” (Message content — German for “Message”)
  - “N-Wert” (N-value — likely a parameter or identifier)
  - “Sender” (Source ECU, e.g., “EGS_EL,DK(Klemme)”)
  - “Klemme” (Terminal pin number)
- Sample entries include:
  - “Anforderung Drehmoment Kurb” (Torque request for crankshaft)
  - “Anzeige Drehzahl Motor Dynam” (Engine RPM display dynamic)
  - “Daten Getriebestrang” (Transmission shaft data)
  - CRC checks and status flags (“FF”, “0”, “827”)
- Technical relevance: This panel decodes and logs structured diagnostic messages received from specific ECUs (EGS_EL = Electronic Gearbox Control Unit, DKG = Dual Clutch Gearbox). It enables detailed inspection of control logic, sensor readings, actuator commands, and error codes — critical for validating ECU behavior during testing or debugging.

Panel (c) — BMW CarComViz:
- Title: “BMW CarComViz”
- Description: A 3D graphical representation of a BMW vehicle’s internal architecture, overlaid with real-time diagnostic data.
- Visual Elements:
  - Transparent wireframe model of a BMW sedan (likely 3-series or similar).
  - Highlighted subsystems: Transmission/gearbox area shown with red bounding box and internal components.
  - Two floating data boxes:
    - Top-left: “BN_DME1” with value “0.0” and label “empf. Nachr./Sek.” (received messages per second).
    - Bottom-left: “BN_DME1” with value “0.0” and label “Auslastung” (utilization/load).
  - Top-right inset: “Overview” window showing a full 3D model of the car.
- Technical relevance: This panel provides spatial context for diagnostic data, mapping abstract CAN messages to physical vehicle components. It helps engineers visualize which subsystems are active, overloaded, or communicating — essential for root cause analysis in complex mechatronic systems.

Key Takeaways:
- The system integrates real-time CAN bus monitoring (panel a), decoded message logging (panel b), and 3D spatial visualization (panel c) into a unified diagnostic environment.
- All panels operate synchronously around a common timestamp (~00:00:06.046 s), enabling correlation between raw bus activity, decoded semantics, and physical component states.
- Language used is primarily German (“Nachricht”, “Klemme”, “Auslastung”), reflecting the target market or development region (likely DACH — Germany, Austria, Switzerland).
- The system is designed for

## 2.5 Focus+Context Techniques

Focus+Context is a well-known and practiced technique in InfoVis; it is used to draw attention to particular areas of interest while maintaining a certain degree of contextual information. There are various ways to discriminate these areas. For example Hauser reviewed the general approaches and demonstrated the usage of colour, spatial-location, opacity, and other resource [25]. One interesting use of the focus+context technique is the idea of using lenses; the lens traces back to a real world metaphor of a magnification lens, where the area directly under the lens are distorted and enlarged by the optics. In interactive visualization, the lens acts as a specialised user interface widget, where the data graphics under the lens undergo a graphical transformation in order to represent different semantics.

Fisheye Lens is a technique for enlarging details on a 2D image, for example on digital maps and circuit diagrams [41]. Much like its real world counterpart, a fisheye lens technique creates an ultra-wide viewing perspective that creates a distortion displacement under the lens. The amount of displacement is controlled via a drop-off function that determines the degree of enlargement and shrinkage, typically with the central part of the lens enlarged while area regions near the circumferences shrink to compensate. There are a few usability issues with a fisheye lens, and likely the same issue applies to all lenses that undergo geometric distortion: distorted graphics are more difficult to read, and it is harder to tell where the focus is, because the lens itself may occlude nearby objects which the viewer use as navigational cues.

Although not directly a focus+context scenario, the original publication of using a flexible and multipurpose virtual lenses likely came from Bier et al.'s Magic Lenses [8]. The lens is composed of various widgets arranged on a semi-transparent overlay, where the interaction with a widget affects the immediate graphical region beneath it, for example changing the colour or size of the graphical region.

NPRLens follows up on the MagicLens metaphor from Bier et al., allowing users to interactively create images in a non-photorealistic style [34]. NPRLens performs image processing on the 2D projections of objects in 3D space. Graphical data points are first projected to screen space, collected and aggregated into higher level graphical constructs such as line segment and curve primitives. These can then be further manipulated such as stretching, shrinking or changing the stroke styles of each primitive unit.

3D MagicLens [49] is likely the first foray of the lens idea taken into three dimensional space, and unlike the previously mentioned works, MagicLens works with viewing volumes rather than 2D image maps. The lens in this scenario slices the scene into different frustum volumes, each volume is then rendered separately and then recomposed together to create the final scene. This technique allows people to create interesting effects, for example exposing the skeletal structures of multi-layered objects. With more advanced hardware features, it is possible to buffer the rendering into textures and combine them at a later stage, rather than physically cutting the scene in volumes, this is the technique that we use in our work.

Other than stylization and distortion techniques, the same lens metaphor can also be used as a way to augment information seeking. In this context the lens is an exploration device that exposes hidden data points, or data points that cannot be feasibly displayed in a readable manner. Generally these cases arise because of overlapping points, or when there are too many points on the screen, making labelling of all points impractical as they introduce too much visual clutter. Excentric Labeling [18] uses the lens metaphor to deal with densely populated data points on a 2D illustration. Data points are not labelled, instead, when the lens is hovered over the locations that contain data points, line segments are extended from the data points outward towards the circumference of the lens. The actual text labels and descriptions are drawn along the circumference, allowing viewers to make the connection between graphics and text. The lens itself is movable which allows for exploration of interesting regions. Extended Excentric Labeling [7] (Figure 2.5) further extends on the idea by creating additional interactions with the lens, dynamic overviews are shown inside the lens as miniature graphs summarizing of objects under the lens. The labels are scrollable to allow exploration of dense areas without overcrowding screen space, the layout of labels and the extending lines are also altered to minimize crossings which can cause additional visual complexity.

While the techniques described above are largely applied to 2D applications, there are applicable 3D focus+context techniques. Sonnet et al. created a medical volume rendering system where the lens takes the form of a 3D cursor [46], although viewers cannot see into the cursor itself, the cursor creates a spherical volume that pushes other volumetric objects away from the center, thus creating more space for labels and annotations, and reduces the occlusion issues that come naturally with 3D environment. Another system is BrainGazer, a volumetric visualization application that allows users to draw a query path onto a segmented volume data [10]. The path exhibits lens like behaviour, that is, the systems queries the objects that are in proximity to the path drawn. Additional information about these objects is then shown in a separate user interface panel. Our system uses a similar approach, in that the scene we render is pre-segmented into regions of different semantics, though we use an actual lens as the querying tool, and we deal with geometric rather than volumetric data.

Figure 2.5: Extended Excentric Labelling [7]. c©2009, The Eurographics Association and Blackwell Publishing. Reprinted with permission.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000004_1d11211dadcc701323622635aa4c87b8898b0e8ca9e80fd967315edeef5a8082.png)

[Figure Type]: Data Visualization (Bubble Chart / Scatter Plot with Clustering)

This figure is a bubble chart or scatter plot visualizing the distribution and clustering of executable file names (labeled as .exe files), likely representing software processes, applications, or system components. The visualization uses circular markers (bubbles) of varying sizes and colors to represent individual entities, with lines connecting specific labeled items to their corresponding bubbles in the plot.

Key structural elements:

1. **Labels and Grouping**:
   - On the left side: A group of 10 labeled executables, including "winword.exe", "hpqimzone.exe", "hprblog.exe", "acrord32.exe", "nlnotes.exe", "notes.exe", "xcopy.exe", "cscript.exe", "jfpreview.exe", and "verclsid.exe". These are connected via thin gray lines to specific bubbles within the chart.
   - On the right side: A larger group labeled “25 more labels” (with an additional note “46 more labels” below it), indicating that only a subset of labels is shown for brevity. Examples include "adobe gamma load...", "opcdaserver.exe", "launchtouchmon.e...", "lppa.exe", "photoshop elemen...", "apdproxy.exe", "llanc_x_serveur....", "pgptray.exe", "reporting.exe", and "scan32.exe".
   - The labels are presented in blue-outlined boxes with black text, suggesting they are user-defined or system-identified categories.

2. **Plot Structure**:
   - The main plotting area is enclosed within a large circle, which may represent a normalized space, a confidence region, or simply a visual boundary for the dataset.
   - Two distinct red-shaded triangular regions are overlaid on the plot:
     - One large red sector occupies the lower-left quadrant of the circle.
     - A smaller red wedge is located in the upper-right quadrant.
   - These red areas likely denote clusters, anomalies, high-density regions, or filtered subsets of data points — possibly indicating suspicious activity, grouped behavior, or statistically significant groupings.

3. **Data Points**:
   - Numerous small light-blue dots are scattered throughout the circular area, representing individual data points (each likely corresponding to one .exe file or process instance).
   - Some larger, darker-colored bubbles (purple/dark blue) are visible, particularly near the center-left and bottom-left, suggesting these represent higher-weighted, more frequent, or more significant entities.
   - The size variation among bubbles implies a quantitative attribute (e.g., frequency, duration, resource usage, or risk score) is encoded by bubble area.

4. **Connections**:
   - Thin gray lines connect each labeled .exe filename to its corresponding bubble(s) in the plot, enabling direct mapping between textual identifiers and spatial positions.

5. **Visual Encoding**:
   - Color: Light blue for general data points; dark purple/blue for prominent/high-value points; red shading for clustered/filtered regions.
   - Size: Varies significantly — larger bubbles likely indicate greater magnitude of the underlying metric.
   - Position: Spatial arrangement suggests multidimensional clustering (possibly based on similarity metrics, execution patterns, or behavioral profiles).

Inference and Technical Relevance:

This visualization appears to be part of a cybersecurity, system monitoring, or behavioral analysis tool. The presence of known Windows executables (e.g., winword.exe, cscript.exe, notes.exe) alongside less common or potentially suspicious names (e.g., llanc_x_serveur, apdproxy.exe, launchtouchmon.e...) suggests the chart is used to identify anomalous or unauthorized processes. The red-shaded regions may highlight areas where unusual clustering occurs — potentially indicating malware families, coordinated attacks, or policy violations.

The “10 more labels” and “25 more labels” annotations suggest this is a zoomed-in or filtered view of a larger dataset, with full labeling truncated for readability. The “46 more labels” note further implies extensive underlying data not fully displayed.

No axis labels, units, or numerical scales are visible, so quantitative interpretation beyond relative positioning and clustering is limited. However, the spatial grouping and color coding strongly imply unsupervised learning or anomaly detection algorithms were applied to group similar behaviors or attributes.

Takeaways:

- The chart maps executable names to behavioral or contextual clusters.
- Red regions likely signify high-risk or high-density groupings requiring investigation.
- Bubble size encodes a quantitative metric (e.g., occurrence count, execution time, or threat score).
- The visualization supports forensic or operational analysis by linking human-readable labels to abstract data points.
- It is designed for exploratory data analysis in security or system administration contexts.

Final Note: Without explicit axis definitions or legend keys for color/size encoding, precise quantitative conclusions cannot be

## 2.6 Design for Touch Interface

As the cost of touch surface computing becomes cheaper, we are gradually seeing interactive surfaces introduced into public areas, office work environments and personal spaces. Interactive interfaces bring new possibilities of exchanging information in a walk-by scenario [52], allowing people to interact with data without the need of peripheral hardware devices such as the mouse or keyboard. Instead, people utilize their hands and fingers as interactive mediums.

Though much of the work today deals with either collaborative or distributed environments, the focus in this work deals with designing surface-based gestures for a large display space. Gesture design and classification have been looked at via crowd sourcing approaches, leveraging public opinions to come to a consensus as to which action should be associated with what gestures. For example, Wobbrock et al. conducted experiments where the consequences are given, and participants had to come up with their own appropriate gestures to cause the said actions [57]. Others, such as Hinrichs and Carpendale, looked at how environmental and social context affect how people perform gestures [28]. In both cases, experimental results converge and they were able to create high-level classifications. On the other hand, these classifications are derived from independent, low-level tasks, where our prototype looks at a specific problem from end-to-end. As such, these classifications serve as inspirations rather than dictating our gesture design.

Aside from classification, there are many other nuances and device specific attributes in gesture design that one needs to pay attention to make them more user friendly. Providing appropriate visual feedback, dealing with false-positive/false-negative touches, and target acquisition are some of important details for natural interactions. Much of the intricacies are outlined by Wigdor and Wixon, where they discussed design principles and other guidelines [55].

## Chapter 3

## Problem Analysis

A purely abstract visualization may not be the best data representation if the underlying data has inherently physical/spatial dimensions. In this chapter, we discuss why this is the case. Here, we also present our use case dataset of vehicle complaint documents, which we will use through out the remainder of this thesis.

## 3.1 Problem

When it comes down to navigating, exploring and querying large bodies of text, traditional visualization techniques often approach the problem from an abstract perspective. These techniques explore the context of words in the sentence of the documents. For example Word Tree [54] allows people to explore the most frequently occurring sentence structures within a document. Other types of visualization look at summarizing the underlying text: popular visualizations on the web today such as tag-clouds and word-cloud emphasize the most frequently occurring words or phrases, thus revealing possible themes in the text. Still, other techniques look at the language semantics, for example DocuBurst spatially organizes words based on the "IS-A" relationship [14].

Looking at the underlying semantics helps us understand the content and themes in the text documents. However, there is another type of word context that is not fully explored in the visualization community. Within any text document which describes physical objects, each word that describes a tangible object has relation to its physical, real-world counterpart. The entities also have relation to each other in terms of their respective spatial positions. For example, the sentence "Automatic door locks when used, will not release from any of the four doors when engine is turned off." contains not only The car is wandering sideways and you have to really control and focus on keeping the wheel straight to stay on lane. The best way to describe it is like you are always driving on windy weather with severe wind gusts. This happens on highway, with a speed of 60 MPH or higher. The assistant service manager said it could be the wheel alignment but after they aligned it and checked it, the problem remains. I live in an area where we get significant amount of snow during winter and I am afraid of my safety because of this problem.

Figure 3.1: An example of a complaint summary text.

a co-occurrence relationship among the entities "door" and "engine," but also relates to where the doors and engine are located on a real-world automobile.

Revealing the spatial dimensions has several potential benefits. Foremost, the familiarity of the form makes the subject matter immediately recognizable to experts and novices alike. Exploration of data can leverage previous experiences with the subject matter, using visual examination of graphics rather than reading textual data. Second, it is possible to conduct a different type of data exploration: the spatial dimension allows us to explore proximal relations and filter by spatial volumes, possibly allowing new insights to be formed.

So far, we are not aware of any exploratory visualization which approaches text analytics by visualizing the real-world spatial context of the words in text. Thus, our work looks at revealing these real-world relations in a manner that is useful for conducting text-analytic activities. By preserving the physical attributes in the text documents, and combining them with NPR illustration style rendering, we argue that this approach creates a rich and engaging experience.

Consider product quality reports for a musical instrument such as the trumpet. Visualizing these reports could allow one to see the exact location of the problems on the 3D model, such as which valves are failing. Seeing the instrument in physical form may promote conjectures that are less apparent with text or abstract visualization, for example, perhaps the valves failed because they are encased in a faulty housing. There are many applicable datasets which carry this sort of physically mappable vocabulary: consumer product reviews, technical manuals, and technical support logs are examples.

Figure 3.2: Web-based NHTSA complaint search interface [35].

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000005_676b674bfd9e8b3aa57a9e257f5267345bcecf2114ced0aefa58b5b7f918a1b9.png)

[User Interface Screenshot]: The image displays a software interface for selecting vehicle attributes, likely part of a complaint reporting or database system. The interface is structured with five sequential selection steps labeled 1 through 5: Type, Model Year, Make, Model, and Component. Currently, the user has navigated to step 4 (Model), as indicated by the blue highlight on the "Model" tab.

The "You Selected" section confirms the prior selections:
- TYPE: VEHICLE
- MODEL YEAR: 2009
- MAKE: TOYOTA

Below this, a dropdown menu labeled "Model:" shows the selected value "COROLLA". Two action buttons are present: "Submit Model" and "Clear Entry".

A note at the bottom states: "NOTE:: When a product (e.g. Make/Model/Model Year, etc.) combination does not appear on the pick list, there are no Complaints associated with that product."

This interface is designed to guide users through a hierarchical selection process to narrow down vehicle specifications before proceeding to component-level complaint data. The current state reflects a completed selection of a 2009 Toyota Corolla, ready for submission or further refinement. No quantitative data or trends are presented — it is purely a form-based input screen.

## 3.2 Use Case: Vehicle Complaint Reports

We choose to demonstrate our approach on a dataset of vehicle complaint reports. Each year thousands of reports are submitted to the NHTSA database, consisting of consumer complaints, defect reports and manufacturer recalls. Each report has fixed fields describing the details of the incident (date, make, model, etc.), and a free-form text field, typically containing several sentences which describe the incident in detail, including what physical parts were damaged or broken. A sample of the text description, which we use to drive our visualization, can be seen in Figure 3.1. Collectively, the metadata and free text offer a wealth of information on safety and reliability issues of vehicles. Consumers can access this data online to support car-buying decisions. The current interface (see Figure 3.2) uses a conventional search form, returning long lists of textual results; there are no mechanisms to support concise overviews or dynamic details-on-demand.

## 3.2.1 Requirements and Tasks

We start our initial requirement gathering by looking at what people say, and how they use vehicle safety related information. Our sources include websites dedicated to vehicle owners and potential car buyers, expert columns, question and answer forums, car-buying tips and product rating websites such as Consumer Reports [38] and Edmunds [17]. Data collection was done manually by browsing forum posts and annotating the types of questions being asked; for the product rating sites we noted what type of things they gave a grade to and how they were rated.

Our findings revealed that safety and reliability is a big concern, next to vehicles prices. In general, people want to know which brand/make they can trust. Forum posts referred to vehicle issues, with existing owners asking whether the problems are isolated events or if the issues are widely spread, this indicates a need and willingness for detailed exploration. Finally, car buying guides often advocate conducting thorough research on the vehicle and brand history, as well as leverage the experience of other owners.

Based on these findings, we propose the following four design requirements for our visualization prototype:

- R1: Provide an intuitive representation and make important items clearly visible;
- R2: Facilitate finding of trends, interesting facts and causal relations in the reports;
- R3: Allow multiple types of comparisons across different data dimensions; and
- R4: Provide for reading of original complaint report text in the context of the visualization.

The types of tasks we want to support are based on the seven analytical tasks for streaming data from Rohrdanz et al.. [39]. Though the vehicle complaint dataset is not real-time it is temporal in nature and shares many of the same concerns as real-time applications. Some sample tasks are:

- Decision Making: Which vehicle should I buy? Are there enough reports and evidences to warrant a full scale investigation or a recall?
- Historical Retrieval: Are there any major concerns with vehicle X over the last five years?
- Exploration: How does vehicle X compare to other vehicles in the same category?
- Monitoring: Are there any new complaints relating to vehicles of make Y?
- Change and Trend Detection: For this type of vehicle, are the rate of complaints per month increasing or decreasing?

## Chapter 4

## Data Processing

Data is received in a textual list of records consisting of metadata and the text description of the complaint. We apply several processing steps to each document to first extract the physical entity keywords, and then to calculate the semantic scores. For this dataset, we have chosen the semantics of entity occurrences in the documents and the entities' co-occurrence relations. Finally we segment 3D models to match our keyword ontology. Each of the steps are explained in greater detail below.

## 4.1 Entity Vocabulary

The first issue was to devise a method for extracting physical entities; a document can contain multiple entities, but not all of which are related to the subject matter. In addition, many entities can have implicit hierarchical relations, such as the relation between component and its subcomponents. This relation is important because it enables logical groupings which are useful for high level overviews.

Before any semantic processing can take place, we performed preliminary analysis, looking at the data text, their format and how they have evolved over the life span of the data repository. We performed several normalization tasks: One, we used regular expressions to convert the text from all capital cases to normal case format. Two, we remove suffix characters that car appear at the end of a report, these characters are not any English words and thus we do not believe they contribute to the event described by the report. Although we changed the underlying text, the normalization process improves readability, and enables us to receive more meaningful outputs from natural language parsers.

Figure 4.1: An example of the meronomy with synset structure.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000006_a020fb8a0fedaae07bd1b127c3ffdb8bb47a3d7b567711d396219d1d087d5a01.png)

[Figure Type]: System Architecture Diagram

This figure presents a hierarchical decomposition of the "Car" system, illustrating its constituent subsystems and components through a tree-like structure. The diagram uses bracketed lists to denote synonyms or alternative terminology for each component, enhancing semantic clarity and interoperability across different technical domains.

**Structure and Hierarchy:**
- Root Node: "Car" — represents the entire vehicle as a top-level system.
- First-Level Subsystems (directly connected to "Car"):
  - [windshield, windscreen]
  - [foot_lever, treadle, pedal, foot_pedal]
  - [internal-combustion_engine, engine, ICE]
  - [parking_brake, emergency_brake, emergency, hand_brake]
  - [fuel_system]
  - [electrical_system]
  - [drive_line_system, drive_line]
  - [engine_cooling_system, cooling_system]
  - [car_wheel, wheel]
  - [brake_system, brakes, brake]
  - [window, car_window]
  - [seat, car_seat]
  - [door, car_door]
  - [air_bag]
  - [gun, throttle, gas, gas_pedal, accelerator_pedal, accelerator] ← *Note: This appears to be an outlier; likely a mislabeling or contextual anomaly given the other automotive components.*

**Second-Level Components (connected via horizontal lines from first-level subsystems):**
- From [fuel_system]: [accelerator, throttle, throttle_valve]
- From [electrical_system]: [ignition_system, ignition]
- From [drive_line_system, drive_line]: [transmission_system, transmission]
- From [engine_cooling_system, cooling_system]: [pump]
- From [seat, car_seat]: [seatbelt, seat_belt], [backrest, back]

**Observations and Technical Relevance:**
- The diagram emphasizes modularity and component synonymy, which is critical in engineering documentation for cross-referencing, legacy system compatibility, and international standardization (e.g., ISO/SAE terminology).
- Some entries reflect regional or colloquial variations (e.g., “windscreen” vs. “windshield”, “ICE” for internal-combustion engine), indicating attention to linguistic diversity in technical communication.
- The inclusion of [gun, throttle, gas, gas_pedal, accelerator_pedal, accelerator] under the root “Car” is anomalous and may represent either:
  - A labeling error (possibly meant to be grouped under [fuel_system] or [drive_line_system]),
  - Or a deliberate inclusion for comparative analysis (e.g., military vehicles or metaphorical usage), though no context supports this.
- The connection from [seat, car_seat] to both [seatbelt, seat_belt] and [backrest, back] suggests that seating systems are decomposed into safety and ergonomic subcomponents.
- No quantitative data, axes, legends, or directional flows are present — this is purely a conceptual taxonomy, not a performance or operational flowchart.

**Key Takeaways:**
- The diagram serves as a semantic map of automotive subsystems, useful for knowledge representation, ontology construction, or educational purposes.
- Synonym clustering enhances searchability and reduces ambiguity in technical databases.
- The outlier entry ([gun, ...]) warrants verification against source material to determine if it’s intentional or erroneous.
- Absence of functional relationships (e.g., signal flow, power transmission) limits its use for dynamic modeling but supports static classification tasks.

[Figure Type]: System Architecture Diagram

## 4.1.1 Keyword Hierarchy

Our entity extraction process leverages the WordNet database, a lexical English database that stores nouns, verbs, adjectives and their relations among each other [32]. In order to get a comprehensive list of physical entities, we use the meronym relation in WordNet. A meronym describes a "part-of" relationship between two nouns, for example, a key is a part of a keyboard, and a keyboard is a part of a computer. All together, the meroynomy relationship forms a hierarchical structure where the most general part forms the root node, while the most specific parts form the leaf nodes. We use two common words pertaining to the subject matter of our dataset to bootstrap the creation of the hierarchy: "car" and "vehicle". From this, we recursively extracted child entities using the meronomy relationship until we have two tree structures, which we then merged together.

Relying on the meronomy relations alone did not produce enough keywords to cover our dataset, as revealed through a sample screening of several hundred randomly selected document reports. The primary reason for this is due to the use of synonyms in the document text. To alleviate this situation, we additionally extracted the synset relations from WordNet for each keyword. A synset is a set relationship that describes words that are semantically equivalent to one another, for example "limo" and "limousine" are different words, but both describe the same type of object and thus belongs to the same semantic group. For each word in our original vocabulary, we replace it with its synset. Figure 4.1 illustrates what hierarchy structure looks like.

## 4.1.2 Refinement

The addition of synsets into the vocabulary gave us a comprehensive number of keywords, however it also included words which are not vehicle parts in their most common meaning. Another screening against sample data reports reveals that there are still disconnects between our dictionary vocabulary and the real world vocabulary. As an additional step to augment our keywords, we perform two manual steps:

- Noise Removal: Delete nouns that are too generic from the vocabulary.
- Augmentation: Preprocess the documents and mine for any missing nouns.

The first step dealt with the removal of keywords that are not considered to be physical objects under typical usage, for example the WordNet hierarchy of a "vehicle" contains "first", "second", "third" and "fourth", which describes the first, second, third and fourth gears respectively. Including these words will likely result in over-counting the number of occurrences of gears because they are used in every day speech, but not typically with respect to car gears. We also removed several acronyms that will likely cause ambiguities, for example "ICE", which is short for internal-combustion-engine, will cause issues if the document is about ice, the solid state of water. They are therefore removed from the keyword vocabulary.

The second step dealt with any possible missing entity words that are not in WordNet at all. We attempted to detect these semi-automatically with natural language processing techniques. We first perform part-of-speech (POS) tagging on our document corpus. POS taggers look at the grammatical structures of text and break down sentences into lexical categories such as nouns, verbs, and adjectives. We use the POS output and tie them back to the original text, extracting the nouns and compound-nouns. We perform this step for all the documents in the corpus and count the number of occurrences for the nouns and compound-nouns. We then manually examined the top occurring nouns and added them into the hierarchy where we believe would be appropriate.

## 4.1.3 Limitations

While we believe this extraction process is a reasonable method for building the vocabulary, we acknowledge that WordNet is not the definitive authority for our problem domain, nor would it be for any specific domain. The automatic extraction can be used as a starting point. The keyword vocabulary should be extended and further refined by consulting experts that works in the problem field.

## 4.2 Semantic Relations

We chose to look at two semantic relations in our dataset: occurrence and co-occurrence relations. The occurrence relation is a measure of how frequently a particular entity was mentioned throughout the corpus, and is an indication of how important the entity is overall. The co-occurrence relation is also a frequency measure; it measures how frequently an entity is mentioned along with other entities in the same document, indicating possible causal relations. For example: "Engine failed because radiator overheated" has a cooccurrence relation between engine and radiator.

Semantic relations are defined as document-entity pairs, that is to say, there is a oneto-many relation between a document and our keyword ontology. Detection of keywords in documents is done through a tagging process. In the sections below we describe this process in detail, as well as formalizing the semantic scoring function.

## 4.2.1 Tagging

Straight-forward string matching is used for tagging of each document. First, document text is segmented into word tokens, then for each token we search for a string match against the entity keywords. When a match is found, we store a triple that describes the document identifier, the keyword and the indexed position of the word in the document. In the aforementioned example above, we would store (Doc0, engine, 0) for the engine entity, and (Doc0, radiator, 3) for the radiator entity.

In the actual string matching, we use an open source, off the shelf snowball stemmer [9] to normalize each word token. Stemming is a process of reducing the words to their root forms (e.g. doors to door). Finding the root is important because it unifies various conjugations without the need to add additional vocabulary to our keywords. We performed stemming on both the word tokens as well as our vocabulary of keywords.

For the document text, stemming is performed on all string tokens and not limited to nouns. This has both positive and negative effects. In our data, there are many word tokens with both noun and verb forms, for example "braking malfunction" can be correctly associated with the keyword "brake" with stemming. On the other hand this also introduced false positives, the word "lock", which refers to the component, is falsely picked up when the text describe components "locking up".

In addition, we have also looked at tagging explicit casual relations instead of all cooccurrences. Using the dependency parser extension [?], the output is a tree-like structure that can be used to infer word dependencies. In practice this did not work very well; informal language, spelling mistakes and grammatical errors resulted in incorrect dependency parse trees. We ultimately opted to use a more general approach, where we tag each physical entity as well as all co-occurring entities within the same document.

## 4.2.2 Scoring

Once all documents are tagged, the occurrence and co-occurrence scores can be computed.

Let G be a (possibly empty) set of objects that are in the keyword hierarchy and c be a single object in the hierarchy. We define a scoring function S(c, G) to be the total number of documents that have at least a single mention of c and G. Thus when G is the empty set the score is the occurrence score (every document contains an empty set). When G is non-empty the score reflects the co-occurrence strength among a set of components. For clarity we illustrate this with a few examples:

- S(engine, {}): The number of documents that mentions the entity "engine".
- S(engine, {brake}): The number documents that mention both "engine" and "brake".
- S(engine, {brake, window}): The number documents that mention both "engine," "brake" and "window".

Each document is only counted once per physical entity, this was done to discourage biases coming from longer documents where the entities are repetitively mentioned.

Unlike the tagging process, scores are not stored, but rather evaluated on a demand basis. The numerous combinations that make up the set G alone makes storage impractical as the number of possibilities is a permutation of all available entities.

Upon retrieving the entity scores during runtime, each score is normalized to show relative strength with respect to each other. First, the system finds the highest score within a subset of the data being visualized, then it uses the score as a divisor so the scores are normalized to a range between 0 and 1.

## 4.2.3 Limitations

For this prototype, we gave the same score weighting to each object. This is a subjective measure because not all parts are of equal importance when it comes to vehicle safety. For example, if window is mentioned 10 times and the engine mentioned a single time, does that mean we should pay more attention to the window component? One could argue that the engine component is more vital than the window component. A simple extension to this work would be to devise an appropriate weighting scheme by consulting the domain experts.

Another limitation is the vocabulary set itself, while we are only storing nouns it would be interesting to look at verbs as well. For example, "stalled", "stalling" are typically associated with the engine object. Adding verbs into our dictionary would give more flexibility and accurate results.

## 4.3 Model Segmentation

We use geometric models that compose of triangular mesh groups, where each mesh group can be uniquely identified and semantically mapped to our keyword ontology. The segmentation is done manually, with consultation of car schematics when it was not clear where the parts located. Where the model is missing parts, we add placeholder geometries.

We have chosen to use a sedan model as the starting point of our visualization. This was chosen based on the fact that sedans are the most common class of vehicles and best represent our data. We acknowledge that different types of vehicles may have different spatial arrangement of their components, we hope to remedy this as more vehicle models are processed.

## Chapter 5

## Designing Descriptive Non-photorealistic Rendering

This chapter covers our visual design process and the rationales of our design decisions. The system interface, as seen in Figure 5.1, is composed of four major components:

- 3D Visualization: The central view of the visualization system is a stylized rendering representing the physical entities in the text documents, the visualization can be zoomed and rotated to explore different viewing perspectives. Each entity is rendered with respect to a function which denotes its importance. We explore different rendering styles to take advantage of preattentive perception: a set of visual properties that can be detected rapidly before actual focused attention. allowing them to quickly uncover the important information.
- Lens Widget: The lens widget is a detail-on-demand tool. It is used to specify spatial regions on the 3D visualization. Entities under the specified space are considered to be in focus, and more information about these entities is shown beside the lens as heatmaps.
- Heatmap Widget: The heatmap displays time series data at the lowest granularity level in order to provide trend and pattern analysis. It is organized into a grid; each cell is shaded in accordance with its score of that time period. In addition, the heatmap identifies the entity names and their raw numerical scores.
- Document Widget: The document widget displays the source text documents. The panel displays documents relating to the currently selected objects and highlights all relevant keywords.

In addition, two domain specific widgets provide filtering functions to visualize subsets of the text corpus. These widgets are created from the metadata in the documents, they are:

- Time Widget: The widget is composed of two independent range sliders with different granularity: year and month. The widget allows viewers to adjust the time range for the visualization. Accompanying each range slider is a histogram showing the accumulated volume of complains over a time period. The widget itself is placed at the top-left of the display space.
- Hierarchy Widget: The hierarchy widgets are placed at the top portion of the display as a series of drop-down menus. The hierarchy widgets allow successive refinement of dataset by means of filtering on organizational hierarchies. Going top down, the system supports: Vehicle Manufacturer, Vehicle Make, Vehicle Model and Vehicle Year. The hierarchy widget is also used to select two different vehicle types when making comparisons.

The following subsections will describe each visualization components in greater detail, with respect to how each widget works and their design trade offs.

## 5.1 3D Visualization

This section describes how to perceive the 3D visualization, how it was designed, and discusses various design trade-offs.

## 5.1.1 Rationale

A major part of our design for this thesis is the mapping of abstract semantics onto realistic looking 3D models. But this can also be a source of complication. We have to deal with the additional difficulties of navigating in three dimensional space as well as work around limitations such as occlusion. So why use 3D models in the first place? Familiarity with the models and varied exploration methods were key motivations. The familiarity with how the physical entities look in real life means people do not have to learn additional visual mappings. Communication may be easier because there is a shared common ground among the different parties involved. Proximal relationships are also easily perceived if they have realistic spatial mappings and can encourage more thorough exploration of the dataset. These advantages are not readily present in abstract representations, while with careful design it is possible to overcome many of the pitfalls of perceiving 3D graphics. Lastly, we are not merely mimicking 3D objects, our visualization goes further to facilitate user oriented tasks [45]. We enhanced the rendering process with NPR techniques, along with interactions to explore the 3D space in an intuitive manner.

Figure 5.1: System Overview: (a) The 3D visualization, (b) lens widget, (c) heatmap widget, (d) document widget, and (e) filters.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000007_f124e3bd93496a5ef359acda729ccba1055fe80eb3ccac65abc314c05d82e119.png)

[Figure Type]: Data Visualization (Dashboard with Multiple Panels)

This figure is a composite dashboard visualization, likely from a technical or scientific document, designed to present multi-dimensional data related to vehicle maintenance, component reliability, and user-reported issues. It integrates textual logs, 3D modeling, bar charts, and heatmaps into a single interface.

---

**Panel d (Top Right – Textual Logs):**

- **Title/Context**: Three dated entries under “MFR1 – MAKE6 – MODEL60 – 1997”, “MFR1 – MAKE6 – MODEL8 – 1991”, and “MFR1 – MAKE6 – MODEL383 – 1997”.
- **Content**:
  - [2000-01-01]: Cruise control malfunction; inspection found cruise control not connected at time of purchase (1996 accident). Cruise control not used since.
  - [2000-01-02]: Written request submitted to mechanic for evaluation of transmission and peeling paint. Cost of repair/replacement of transmission not included on invoice. Peeling exterior paint not part of estimate. No documentation received for diagnosis or cost of repairs.
  - [2000-01-03]: First make6 with track bar design on steering. Over 150,000 miles on original steering components without complaint using past design. Track bar design used on these new vehicles. Truck purchased and front-end assessment at time showed it to be loose and defective causing steering to wander all over road. New tires and brakes installed to eliminate them as a factor. Original trackbar replaced with trw.

→ *Technical Relevance*: These logs document specific failure modes, customer complaints, and engineering decisions regarding vehicle components (cruise control, transmission, steering/track bar), providing context for reliability analysis and design iteration.

---

**Panel a (Left Side – Bar Chart with Aggregation Controls):**

- **Title**: Not explicitly labeled, but context suggests “Component Failure Frequency Over Time” or similar.
- **Axes**:
  - X-axis: Months (Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec) — labeled as “Jan” through “Dec”.
  - Y-axis: Numerical values ranging from 2.3k to 4.1k (e.g., 2.3k, 2.4k, ..., 4.1k).
- **Legend/Controls**:
  - “Scoring Mode”: OFF
  - “Aggregation”: Vehicle 1, Vehicle 2, None
  - “Component”: MFR1, None
  - Color scale: Red to white gradient (red = high value, white = low value).
- **Data Trends**:
  - Blue bars indicate selected aggregation (Vehicle 1, MFR1).
  - Values range from ~2.3k (Jan) to ~4.1k (Dec).
  - Peak in December (4.1k), trough in January (2.3k).
  - Gray bars represent other aggregations (Vehicle 2, None) for comparison.

→ *Quantitative Trends*: Monthly component failure counts (likely MFR1-related) show seasonal variation, peaking in winter months. Aggregation options allow filtering by vehicle or component type.

---

**Panel b (Center – 3D Vehicle Model with Highlighted Component):**

- **Visual**: Transparent 3D model of a car viewed from above-rear angle.
- **Highlighted Area**: Blue circle around rear suspension/engine bay area.
- **Zoomed-in Box**: Rectangular box labeled “b” showing close-up of red-colored component (likely engine or transmission) within the chassis.
- **Other Visible Components**: Wheels, suspension arms, exhaust system, interior structure.

→ *Technical Relevance*: Illustrates spatial relationship between components and highlights a specific subsystem (engine/transmission) for detailed inspection or failure localization. The red coloring may denote active/failing component.

---

**Panel c (Bottom Right – Component Reliability Heatmap):**

- **Title**: Not explicitly labeled, but context suggests “Component Failure Rate by Month” or “Reliability Index per Component”.
- **Components Listed (Left to Right)**:
  - windshield wiper (36/34)
  - brake (229/229)
  - wheel (55/55)
  - engine (257/257)
  - suspension (23/23)
  - bonnet (22/22)
  - radiator (12/12)
  - fan (9/9)
- **Visual Encoding**:
  - Each component has a horizontal bar divided

Yet another argument is that the use of a set of 2D images can also convey realism. Our opinion is that they lack the expressive power and playfulness of a fully rendered 3D model. Flat image representation would likely result in multiple images, used to cover different viewing perspectives. Mentally integrating them could result in more cognitive load due to viewers having to switch between images to see different data.

## 5.1.2 Visual Mapping

Because our visualization environment makes use of three dimensional space, extra care is taken into account for the selection of visual variables. Not all visual variables are appropriate: shape, position, and orientation are inherently used to represent the geometries on the virtual model, a double encoding of these variables, is likely going to lead to confusion, compromising the ability to interpret the visualization, or destroy any resemblance of the virtual model to its real world counterpart. Therefore such variables were rejected as ways to encode the score. Size is an interesting variable since in theory size can support most of the characteristics. However, it is implied that all the objects of the same value have the equal size, which is certainly not the case for physical objects with sub components. One also needs to have a mental image of the original size before encoding takes place. Colour and value variables are not used to represent the virtual model, since they are not a part of the basic geometry building blocks of vertices, line-segments, and polygons. We found colour and value to be appropriate for our visualization, although they do not provide a sense of quantitative measure, the capability to see ordering, make selections and associate similar colours and values makes them a logical choice for an overview visualization.

Lastly, textures present an interesting option, textures can carry additional characteristics, particularly descriptive attributes. It may be possible to use textures to simulate certain effects, for example a rusty surface. Nonetheless, texture does not possess inherent ordered or quantifiable characteristics in the generic sense of using varying texture patterns to encode component scores. While we can may make a case of perceiving order through varying density using the same type of pattern through out, we opted to not include it in our design, as overlapping textures would be difficult to read. However, it may be interesting to use textures for visualizing a document in order to simulate the conditions described within the text, the limitation of a single document is due to possible disagreement that may arise with multiple documents; we leave this idea as future work.

## 5.1.3 Stylized Rendering

In order to enhance the message carrying capacity of the visualization, we considered several NPR techniques as a medium to create more expressive illustrations. We associate the entity score with either an NPR technique, or use the score as a parameter into an NPR function. In accordance with our requirement, the encoding scheme should be clear and distinguishable by visual examination (R1) while maintaining the real world aspects. Our effects include varying stroke, halo/glow, colour variations, and transparency effects.

We chose colour mappings as our primary visual encoding which denotes the strength of non-zero score entities, and use other techniques to denote selection and overall context.

Designing a colour scheme for the encoding of the virtual component objects presented several design trade-offs. We colour each object by mapping its score to a linear diverging yellow-orange-red hue scale, which is further divided into six discrete scoring bins. While this setup has a limited granularity, it is easier to accurately perceive a small number of discrete colours than viewing a continuous scale [53]. We mitigate any ambiguities that may arise with the discrete scale by providing numerical values with the lens and heatmap widget, which we discuss later.

3D geometries may not be visible due to occlusion or containment. The first case can be partially solved by altering the viewing distance and viewing perspective on the visualization, whereas in the second case no amount of viewing adjustment will solve the occlusion issue. To address this problem, we double encoded the score as both the colour and transparency values. The transparency value of each geometric object is proportional to the entitys score, such that the higher scored entities appear more opaque, while the lower scored entities appear more transparent. The maximum and minimum transparency values are capped between 0.4 and 0.8 such that no objects are completely opaque or completely transparent. Our transparency scale is slightly weighted to give more emphasis for more frequently occurring entities. One challenge of rendering translucent geometries in 3D space is that the ordering of geometries becomes important for alpha-blending to work correctly; out-of-sequence geometries can lose their depth cues when blended together. We discuss this effect, and solutions in further detail in the implementation chapter.

Figure 5.2: The visualization changes to reflect co-occurrence relations. Left: showing cooccurrences with respect to windshield wiper. Right: showing co-occurrences with respect to both windshield wiper and window entities.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000008_d074f4202b0c1e54724d570bd7dfa803e87730b362098617f5ce4dd763236cc0.png)

[Figure Type]: Illustration of two 3D wireframe car models with highlighted interior components, likely representing different configurations or states of a vehicle’s cabin structure.

Detailed explanation:
The image displays two side-by-side 3D wireframe representations of a passenger vehicle, viewed from a high-angle perspective that reveals both the exterior outline and internal structural elements. The left model shows a more complete, semi-transparent rendering of the cabin, including seats, door panels, dashboard, and roof structure, with minimal color highlighting — primarily red outlines along the A-pillar and lower door frame area. The right model features selective coloring: large red-shaded regions cover the rear window, rear side windows, and portions of the front windshield and side windows, suggesting emphasis on glazing areas or structural zones related to those surfaces. Both models include visible suspension components, wheels, and chassis framing beneath the cabin, indicating an engineering or design-level view rather than a consumer-facing rendering.

Technical relevance:
This illustration is likely used in automotive engineering, safety analysis, or design documentation to compare or highlight specific structural or glazing elements within the vehicle cabin. The red highlights may denote areas under investigation for crashworthiness, noise insulation, thermal properties, or material substitution. The contrast between the two models suggests a before/after, baseline vs. modified, or component-focused comparison — possibly illustrating how certain parts (e.g., glass panels) are integrated into the overall body structure. The absence of text or labels implies this is part of a larger technical document where context is provided elsewhere.

Key takeaways:
- Two 3D wireframe car models shown side by side for comparative analysis.
- Left model: Full cabin transparency with minimal red outlining near A-pillar and door sills.
- Right model: Selective red shading over glazing areas (windshield, side windows, rear window), emphasizing glass or frame interfaces.
- Visible mechanical underpinnings (suspension, wheels, chassis) indicate engineering focus.
- Likely purpose: Structural or functional comparison of cabin components, possibly related to safety, acoustics, or material design.

The zero score has a special semantic in the visualization. When an entity's score is zero, this indicates that there are no known references of the entity in the documents. Not rendering them would reduce visual clutter, but comes at a cost of not having a background reference, which gives visual cues to not only what viewers are looking at, but also the placement and relative position among other entity objects. To show that these components are semantically different than others, the system renders them with outline styled edges in a just noticeable colour so they are visible but not overly distracting [4]. Our outlines are computed by checking dihedral angles between neighbouring polygons in the model's geometry [37]. It is worth noting that zero scored objects only provide graphical context, they do not partake in any user interactions.

## 5.1.4 Selection

Selection of entities is used to refine the visualization scope, for example selecting the windows entity tells the system to only visualize documents that refer to windows. The system provides several methods for selecting entities: selections can be made by directly interacting with the 3D visualization, or through interaction with the heatmap widget.

By default, the application has no entities selected, thus the visualization reflects the absolute number of occurrences of each entity. As selections are made, each entity's score is recomputed to show co-occurrence relations with the selection. Note since selected objects fully co-occurs with themselves, they are promoted to the highest bin. In this manner, high correlations are red and highly opaque, while low correlations are yellow and highly transparent. For example, if a person selects the windshield wiper, the visualization is rerendered to show entities that co-occur with the wiper component and the strength of this relation. If the same person then selects the windows, the visualization will show co-occurring relation to both windshield wiper and windows. This example is reflected in Figure 5.2. The rerendering process is facilitated by an animated transition that interpolates the graphical effects.

## 5.1.5 Design Trade-offs

We recognize that blending different hues in 3D space does not necessarily produce a result which preserves the original hues, and can potentially lead to distracting visual artifacts. Different hue preservation schemes exist [13] but were not implemented for this prototype due to the added performance complexity (hue adjustments are performed at per pixel level). Subjectively, we did not find any visual distractors and thus decided that this was not necessary. A single-hue scheme with varying saturation and opacity was tried as well, but we found it less eye-pleasing and lacks the pop-out effect that is more prominent on multi-hue colour schemes.

A second design trade-off was whether lighting effects should be used. Lighting effects such as specular lighting can create distractions because it can create highlights in places of little or no significance. Without any realistic or simulated lighting effects, the visible colour of the components exactly matches the colour assigned to the score and as seen on the legend. However, without any type of lighting, particularly some type of diffuse lighting, the 3D nature of the model, and the details of various components are not sufficiently visible. Adjacent objects that share the same score appear to be glued together as a single component; adding boundary outlines helps but creates undesirable visual clutter. When lighting effects are enabled, the objects are easily distinguishable as lighting provides a clear silhouette. However, this type of lighting modifies the colour based on the incidence angle of the light rays, thus it no longer matches the assigned colour. Ultimately, we decided that the benefits of objects recognition and familiarity outweigh the colour offsets. The results of our design choices can be seen in Figure 5.3.

Since the system visualizes 3D geometry, it can be tempting to apply other types of

Figure 5.3: Showing the visual design trade offs. Top left: single hue with flat shading. Top right: multi-hue with flat shading. Bottom left: single hue with lighting effects. Bottom right: multi-hue with lighting effects. The bottom right was selected as the final design; parts are not distinguishable in the top row, while the bottom left did not have a strong pop-out effect.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000009_ceb0509a061f2384e9018a95f4e45a2330d7a7406d77140add83f5d98978a61f.png)

[Figure Type]: Illustration of four transparent 3D models of a vehicle, each rendered with varying levels of opacity and color tinting to highlight internal components.

Detailed explanation:
The image displays four distinct views of a vehicle’s interior and structural layout, presented as semi-transparent 3D wireframe or mesh models. Each model is oriented similarly — angled slightly from the front-left perspective — allowing visualization of the cabin, chassis, suspension, wheels, and engine bay.

Key observations per quadrant:

Top-left: Rendered in grayscale with high transparency. Internal structures such as seats, dashboard, steering column, and undercarriage are visible but muted. No specific component is highlighted; serves as a baseline reference view.

Top-right: Rendered in pale orange/amber tint with moderate opacity. Red-colored elements appear at the wheel hubs (likely brake calipers or rotors) and possibly within the engine compartment. This suggests emphasis on thermal zones, braking systems, or powertrain components.

Bottom-left: Similar to top-left but with increased opacity and slightly darker gray tones. The same internal anatomy is visible, though with enhanced contrast. May represent a different material density, lighting condition, or simulation state.

Bottom-right: Rendered in beige/tan with higher opacity than top-left, and again features red highlights at the wheel hubs and potentially within the engine area. This may indicate a variant configuration, such as an active thermal state, emergency braking mode, or diagnostic overlay.

Technical relevance:
These illustrations are likely used in automotive engineering documentation, safety analysis, or user interface design for vehicle diagnostics. The use of color coding (especially red) implies functional highlighting — possibly indicating heat generation, mechanical stress points, or critical subsystems. The variation in opacity and tint across the four panels suggests comparative visualization — perhaps showing different operational states, material properties, or sensor data overlays.

No textual labels, legends, axes, or numerical data are present. Therefore, interpretation relies solely on visual encoding conventions common in technical CAD or simulation outputs.

Key takeaways:
- Four variations of a vehicle model emphasize different visual parameters (opacity, color, highlight intensity).
- Red highlights consistently mark wheel hubs and engine regions, suggesting focus on drivetrain or thermal systems.
- The progression from left to right may imply increasing emphasis on specific subsystems or states.
- Suitable for educational, diagnostic, or design-review contexts where internal architecture must be visually parsed without occlusion.

三

Figure 5.4: Interactions, from left to right: moving the lens, resizing the lens and adjusting the depth handle.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000010_6d796bcec840f222c47f0f56d83ac8a879682473737b53f832c30b408c1f893b.png)

[Figure Type]: Illustration of three distinct circular motion or rotational systems, each depicting directional movement and component interaction.

Detailed explanation:

The figure presents three separate schematic illustrations arranged horizontally, each representing a different configuration of circular motion or rotational dynamics. All diagrams use consistent visual conventions: blue circles denote primary circular paths or boundaries; gray wedge-shaped segments with internal white triangles indicate fixed or reference markers (possibly indicating orientation, phase, or sensor positions); green arrows show direction of motion or force vectors; and dashed blue concentric circles in the middle diagram suggest orbital or layered trajectories.

Left Diagram:
- Two overlapping blue circles intersect at a point near the center.
- A thick green arrow originates from the center of the left circle and points diagonally downward-left, suggesting a vector quantity such as velocity, force, or displacement originating from the center.
- Two gray wedges are positioned on the outer perimeters of the right circle — one at approximately 1 o’clock and another at 4 o’clock — each containing a small white triangle pointing inward toward the circle’s center. These may represent angular reference points, detectors, or actuator locations.
- The overlap region between the two circles is unmarked, implying interaction or coupling between the two circular domains.

Middle Diagram:
- Three concentric dashed blue circles centered around a common origin, suggesting nested orbits, layers, or radial zones.
- A solid green arrow points vertically downward from the bottom of the outermost circle, indicating a linear vector (e.g., gravitational pull, thrust, or output flow) directed away from the system.
- Two gray wedges are placed asymmetrically on the upper-right quadrant of the outer circle — one at ~2 o’clock and another at ~3 o’clock — each with an inward-pointing white triangle, similar to the left diagram but without overlap.
- No internal structure or additional vectors are shown within the concentric rings, emphasizing radial symmetry and external output.

Right Diagram:
- A single solid blue circle with no internal markings.
- Two gray wedges are attached externally to the right side of the circle — one at ~1 o’clock and another at ~4 o’clock — each with an inward-pointing white triangle.
- A curved green arrow arcs clockwise along the top-right portion of the circle, starting from the 1 o’clock wedge and ending at the 4 o’clock wedge, indicating rotational motion or cyclic process flow.
- A second curved green arrow (darker green) follows the same path but appears slightly offset or layered, possibly indicating dual-stage rotation, feedback loop, or comparative motion.
- The blue circle itself has no internal divisions, suggesting a unified domain undergoing rotational transformation.

Key takeaways:
- Each diagram illustrates a unique mode of circular dynamics: coupled/overlapping systems (left), radially symmetric output systems (middle), and rotational/cyclic processes (right).
- Gray wedges with inward triangles likely serve as fixed reference points, sensors, or actuators positioned relative to the circular boundary.
- Green arrows consistently indicate directionality — either linear (downward) or rotational (clockwise arc) — and may represent physical forces, data flows, or operational sequences.
- The absence of labels, units, or textual annotations suggests these are conceptual or symbolic representations intended for qualitative analysis rather than quantitative measurement.
- The progression from left to right may imply increasing complexity or abstraction: from interacting subsystems → isolated radial outputs → self-contained rotational cycles.

This figure is best interpreted as a comparative illustration of different types of circular motion architectures, potentially used in fields such as robotics, control theory, orbital mechanics, or user interface design involving circular navigation or state transitions.

techniques. For example we attempted to encode the importance and other numerical semantics into a geometrical distortion function that can be applied directly onto a 3D mesh. In practice, this does not work well for visual evaluation: in general, objects are of different shapes and sizes, applying a small distortion is not entirely obvious while a large distortion can destroy the familiarity of the form. It is also more difficult to recognize objects under distortion and to compare the degree of distortion among objects.

## 5.2 Lens Widget

Using a metaphor of looking through a magnifying glass to reveal better details about a specific subject, we created an interactive lens widget to extract and show detailed information about entities in the text documents. With respect to the information seeking process, this approach combines both filter and detail-on-demand phases.

The lens widget operates in a hybrid 2D and 3D space: the lens itself exists on the 2D image plane and it casts a cylindrical querying volume into the scene. When the lens is positioned over the visualization, the centroid of each entity object is tested to see if it belongs to the lens' querying volume. Entities that are under the lens' area of focus have detailed information, shown as heatmaps on the left and right side of the lens widget. Connecting line segments are drawn from entities to their heatmaps to show association: first the heatmap is connected back to the lens' circumference, then from the circumference back to the entity's projected centroid. Our labelling approach is similar to the technique presented in [18]. More advanced labelling algorithms exist and may produce eye-pleasing layouts [2, 19], though they are not implemented in our system and are considered future work.

1

Figure 5.5: The lens widget can be tuned to expose occluded geometries. Left shows the unaltered geometry. On the right, the lens cuts into the geometric shapes to expose the tree contained in the cylinder, which itself is contained in a box.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000011_58cf99e4ea00319d664993ae80f34d5e9fbcf3066aa499dd74e895b8e86acf5c.png)

[Figure Type]: Illustration of a 3D volumetric rendering showing two comparative views of a biological or material structure within a cylindrical container, enclosed in a transparent cube with a blue circular overlay.

Detailed explanation:
The image displays two side-by-side 3D rendered illustrations, each depicting a translucent brownish-orange cylinder situated inside a larger, opaque beige cube. A blue circle is superimposed on each view, highlighting the central region of the cylinder. Inside each cylinder is a complex, branching, tree-like structure rendered in reddish tones — the left version appears lighter and more diffuse (orange-red), while the right version is darker and more saturated (deep red). The structures appear to be embedded within or growing inside the cylindrical volume, suggesting a simulation or visualization of growth, diffusion, or structural formation over time or under different conditions.

Technical relevance:
This figure likely represents a computational model or simulation output — possibly from fields such as materials science, biology (e.g., dendritic growth, vascular networks, fungal mycelium), or fluid dynamics (e.g., crystal growth, phase separation). The difference between the two panels may indicate a comparison of parameters (e.g., temperature, concentration, time step, or algorithmic variation) affecting the morphology or density of the internal structure. The blue circle may denote a region of interest for quantitative analysis, such as measuring fractal dimension, volume occupancy, or growth rate. The transparency of the cube and cylinder suggests that the visualization is intended to show internal spatial relationships without occlusion.

Key takeaways:
- Two comparative 3D visualizations of an internal branching structure within a confined cylindrical domain.
- Visual contrast between low-saturation (left) and high-saturation (right) renderings may reflect differing physical or computational states.
- Blue circular annotation indicates a focused area for measurement or comparison.
- No textual labels, axes, legends, or numerical data are present; interpretation relies solely on visual morphology and context implied by rendering style.
- Likely used in scientific documentation to illustrate simulation results, experimental outcomes, or theoretical models involving spatially constrained growth or diffusion processes.

The lens widget utilizes its own rendering pipeline: object geometries are sent into the pipeline as normal, rendering results are then stored in an intermediate buffer and later combined in fragment shaders with the default scene. This is an independent process, and thus allows us to render the lens scene with a different rendering style and semantic. To visualize the lens widget itself, we draw a semi-transparent border around its circumference so viewers are aware of its extent. When interacting with the lens widget, the widget becomes active and the system renders the border blue, otherwise the default grey colour is used. The semantics of rendering within the lens is not impacted by whether the lens is active or inactive.

The lens enables three different actions, seen in Figure 5.4. The position of the lens can be moved by dragging within the lens, impacting the currently focused entities and the heatmap charts. The lens can be resized by dragging on the border of the lens, increasing or decreasing the query area. Lastly, the depth plane can be adjusted by rotating the depth selector tab around the circumference of the lens (see Figure 5.5). The depth plane function provides a method for people to reduce occlusion, as all entities that are the cut by the plane are drawn in an outline style, allowing viewers to see through them and into the object. Objects that are cut off are excluded from any scoring calculations, they also have their heatmaps hidden to reduce visual clutter. These three interactions can be combined together to create a rich, flexible query mechanism.

Multiple lens widget allow for simultaneous exploration of different parts of the visualization. For example, if the subject matter is of an elongated shape, it is possible to use two lenses to explore the entities positioned at either end. However, no semantics are currently defined for multiple lenses to co-exist in the same spatial location, that is, the lens widget has no defined behaviour when it is overlapped with another lens.

## 5.2.1 Spatial Interaction

Traditional systems use explicit queries as a mean to communicate with the underlying data such as through structured forms and search boxes. While this works well for task analysis, it has an implicit assumption that the person knows something about how the system works, and how the data is structured. Thus it can be a limiting factor that prevents a wider audience from using applications without prior training.

In this thesis we take a different approach. More specifically, the lens widget allows people to demand and filter detailed information by means of a visual query. Unlike explicit queries, visual query is performed more passively by moving the lens widget about the visualization. Points of interest, if any, are shown as heatmap charts without explicit requests. Thus a user is free to roam about the visualization without any specific goals or prior knowledge about the data, making the visualization more playful and open to unexpected discoveries.

In addition to the freedom of exploration, the lens has an additional benefit of allowing people to specify spatial regions. Imagine the case where a person is asked to investigate issues relating to the "front" of the vehicle. This query is difficult to formulate: components situated at the front need to be identified (which inconvenience a person with novice expertise), and "front" itself may be subjective depending on the person. By repositioning and resizing the lens, a person can identify the front, back, or any other spatial region quite easily.

## 5.3 Heatmap Widget

The heatmap is an interactive widget that shows entity-specific information over the selected time frame. Each heatmap is designed to communicate how the volume of complaints changed over time for individual entity components by fitting time series data onto a two dimensional grid. In this system, the heatmaps allows year-to-year and month-tomonth comparisons.

Figure 5.6: Heatmap schematics

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000012_df2b1876f58ce6f0ab61e7c2db896da22f36e36b1d91c0937ee6f742af9833a5.png)

[Figure Type]: Data Visualization (Heatmap)

This figure is a heatmap visualizing temporal co-occurrence and occurrence patterns across two categorical dimensions: “Wheel” (rows) and “Months” (columns). The vertical axis is labeled “Years,” indicating that each row represents a distinct year, while the horizontal axis is labeled “Months,” suggesting each column corresponds to a specific month within a year. The grid contains 3 rows (years) and 9 columns (months), forming a 3×9 matrix of color-coded cells.

Color intensity encodes frequency or magnitude:
- Lightest shade (off-white/cream): lowest value (likely zero or near-zero occurrence/co-occurrence).
- Intermediate shades (light orange to medium orange): moderate values.
- Darkest shade (deep red): highest values (maximum occurrence or co-occurrence).

Two annotations above the heatmap clarify the meaning of the data:
- “Co-Occurrence” points to the left portion of the header, specifically referencing the segment labeled “1234”.
- “Occurrence” points to the right portion of the header, referencing the segment labeled “5678”.

The header also displays “Wheel” on the left and “1234 / 5678” on the right, separated by a slash. This suggests that the heatmap may represent two different metrics or categories under the “Wheel” dimension — possibly two types of wheels or two measurement modes — with “1234” corresponding to co-occurrence and “5678” to occurrence. However, the visual layout does not explicitly separate the 3×9 grid into two sub-grids; instead, the entire grid appears to be a single composite visualization where color intensity reflects either co-occurrence or occurrence depending on context, or perhaps both are overlaid or compared within the same cell.

Key observations:
- In Year 1 (top row), the first cell (Month 1) is medium orange, Month 2 is off-white (lowest), and Months 8–9 are dark red (highest).
- In Year 2 (middle row), Month 2 is darkest red, Months 6–9 are uniformly dark red, and Month 5 is medium orange.
- In Year 3 (bottom row), Month 3 is darkest red, Months 1–2 are light orange, and Months 6–9 are medium to dark red.

Trend: There is a general increase in occurrence/co-occurrence toward later months (especially Months 6–9) across all years, with some variation by year. Year 2 shows the most consistent high values in the latter half of the months.

No numerical values, confidence intervals, or statistical measures are provided — only qualitative color gradients. The figure serves as a comparative visualization of temporal patterns across years and months for two implied categories (co-occurrence vs. occurrence) under the “Wheel” dimension.

Takeaway: This heatmap enables rapid visual assessment of when (which months) and how frequently (color intensity) certain events or associations occur over time (years), distinguishing between co-occurrence and occurrence via header segmentation. It is useful for identifying seasonal trends, anomalies, or persistent patterns in cyclical or periodic data.

The time segments are arranged chronologically onto a grid like a calendar, the months are arranged left-to-right in ascending order, and the years arranged top-to-bottom in ascending order (see Figure 5.6). The dimension of the heatmap's grid corresponds to the selected time on the time widget. Each cell then represents the entity score for the particular month. We use the same 6-bin colour encoding for the heatmap widget to keep a consistent colouring scheme throughout the system. The heatmap label, placed at the top of the widget, shows the entity name, co-occurrence score and occurrence score. Note the choice of the entity name is the first word in the keyword's synset, which may differ from the words used in the document. For example, the heatmap would display "engine" if "internal combustion engine" is in the text.

When examining the heatmap, trends and outliers can be detected visually. The grid-like view aligns both months and years spatially, allowing viewers to make yearly (row-to-row) and monthly (column-to-column) comparisons with relative ease. Two types of interactions are supported by the heatmap widget. Selecting the heatmap is equivalent to a selection on the 3D visualization. Performing a hold over an individual cell toggles a tooltip that displays the numerical score for that cell, a blue border is drawn around the cell, the same border is linked over all cells of the same month across visible heatmaps, allowing for a quick comparison.

## 5.3.1 Layout

With respect to heatmap placement, we have considered two types of layouts around the lens widget: A flush-left/flush-right layout that places the heatmaps on either left or right side of the lens, and a radial layout where each heatmap is placed around the lens circumference.

The radial layout uses the centre of the lens as an anchor point, heatmaps are positioned around the lens by extending an imaginary line from the anchor point through the entity centroids to the circumference. Subjectively, we found the result eye-pleasing, however the layout turned out to be unstable in practice: any lens movement, whether it is horizontal or vertical, may cause the heatmaps to slide along the circumference or swap positions with another heatmap. This layout behaviour made comparison and tracking difficult and thus was rejected.

For the flush layout, we take the objects contained by the lens, calculate their centroids in screen space, then sort these objects with respect to the centroids' Y-coordinates. Once sorted, we place the object heatmaps, in order, on the left/right side based on the heuristics below:

- Heatmap placement should always be outside of the axis-aligned bounding box of the entire 3D model.
- If the entity centroid is closer to the right edge of the bounding box above, it will be placed on the right, else left.
- If the heatmaps are off the screen space, pull them back to the edge of the display so they are visible.

Since there is no reliance on the centre of the lens for placement, movement of the lens widget will not cause drastic changes and thus is more stable when moving the lens over the visualization.

Due to limited display space, not all heatmaps are shown at once. A scrolling mechanism, shown as up and down arrows on the lens, are used to scroll through unseen entity objects; numerical indicators on each arrow provide a summary of how many entities are hidden in either direction. We set the maximum visible heatmaps to eight in this system.

[2001-01-02] MFR3 - MAKE12 - MODEL28 - 2000

While driving 55 mph appliedbrakes,andbrakingdistance was longer than usual. Engine started racing. Consumer put vehicle in neutral to slow down. *ak.

## [2001-01-02] MFR3 - MAKE10 - MODEL30 - 2000

Under visual inspection consumer noticed protective coating onbrakecable has been rubbed away. Dealer will not repair. *ak.

## [2001-01-02] MFR3 - MAKE10 - MODEL14 - 1988

Consumer experienced two accidents due tobrakefailure. Manufacturer notified. Please feel free to provide any further information on this matter. *ak.

[2001-01-02] MFR3 - MAKE12 - MODEL28 - 2000

While driving 55 mph appliedbrakes,andbrakingdistance was longer than usual. Engine started racing. Consumer put vehicle in neutral to slow down. *ak.

[2001-01-02] MFR2 - MAKE2 - MODEL63 - 1999

Vehicle has been to dealer 5 times. Fuel injector gets clogged, and vehicle will stall in traffic. Dealer says additives in gasoline clogs injector. *ak the engine stalling resulted in loss of steering power andbrakefailures. The manufacturer extended the warranty admitting the problem. The consumer finally turned in the vehicle to the manufacturer. *yh.

[2001-01-02] MFR3 - MAKE10 - MODEL93 - 2000

Anti-lockbrake systemdoes not work because abs warning light is illuminated on dash panel. Consumer was told this by dealer. *ak.

Figure 5.7: The document widget, the words highlighted in blue are selected. The words highlighted in grey are the co-occurring entities

## 5.4 Document Widget

The document widget is the final stage of our drill-down process by providing links to the raw text (R4). Each document is divided into two sections: the header section shows each document's meta attributes and the content section shows the raw text descriptions. We denote the selected entity words and co-occurring entity words using blue and grey highlights respectively to create contrast against the remainder of the text. Scrolling is enabled when text content overflows the display panel. A document widget in action is seen in Figure 5.7.

The document widget is toggle-based and is by default hidden from view to save screen space. Once activated, an animation will expand its dimension from a single pixel to its full size at the activation coordinate, a reverse animation is used to deactivate the panel. Once fully visible, the document widget embeds itself with two different interaction regions. The left region, which takes up 80 percent of the panel, is used for relocating the document widget to a different position. The right region is designated for scrolling through the documents.

Figure 5.8: Interactive mode. From left to right: time widget, legend and hierarchy widget.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000013_5cf5475c022afe3ca05ab2b94680ba42aad60da638c5622d592a66af7f6f18a7.png)

[Figure Type]: Data Visualization (Bar Charts with Filters and Scoring Controls)

This figure presents two horizontal bar charts, each displaying time-series data across different temporal scales, alongside a control panel for filtering and scoring configuration. The visualization is part of a system interface—likely from a data analytics or vehicle performance monitoring tool—where users can filter by vehicle make/model and adjust aggregation and scoring modes.

---

**Top Chart: Annual Data (1997–2004)**

- **X-axis**: Years from 1997 to 2004.
- **Y-axis**: Implicitly represents a quantitative metric (e.g., count, score, or frequency), though no unit label is visible.
- **Bars**:
  - 1997: 250 (blue)
  - 1998: 330 (gray)
  - 1999: 653 (gray) — peak value
  - 2000: 485 (gray)
  - 2001: 481 (gray)
  - 2002: 488 (gray)
  - 2003: 386 (gray)
  - 2004: 307 (gray)
- **Trend**: Sharp increase from 1997 to 1999, followed by a gradual decline through 2004. The blue bar in 1997 may indicate a different category or baseline condition compared to gray bars.

---

**Bottom Chart: Monthly Data (Jan–Dec)**

- **X-axis**: Months from January to December.
- **Y-axis**: Same implicit quantitative metric as top chart.
- **Bars**:
  - Jan: 18 (blue)
  - Feb: 8 (blue)
  - Mar: 35 (blue)
  - Apr: 14 (blue)
  - May: 15 (blue)
  - Jun: 30 (blue)
  - Jul: 41 (blue) — peak monthly value
  - Aug: 25 (blue)
  - Sep: 10 (blue)
  - Oct: 20 (blue)
  - Nov: 15 (blue)
  - Dec: 23 (blue)
- **Trend**: Seasonal variation with peaks in March and July; lowest in February and September. All bars are blue, suggesting uniform categorization under current filter settings.

---

**Control Panel (Right Side)**

- **Scoring Mode**: Set to “Component” (dropdown menu).
- **Aggregation**: Set to “OFF” (toggle switch).
- **Vehicle 1 Filter**: Set to “MFR3” (dropdown).
- **Vehicle 2 Filter**: Set to “None” (dropdown).
- **Filter Dropdowns**:
  - Under “MAKE15” (expanded):
    - All
    - MAKE10 (3648)
    - MAKE12 (631)
    - MAKE15 (260) ← currently selected (highlighted in blue)
    - MAKE17 (1)
    - MAKE22 (2)
  - Under “All” (expanded):
    - All
    - MODEL152 (3)
    - MODEL156 (14)
    - MODEL253 (13)
    - MODEL43 (140) ← appears highlighted or expanded
    - MODEL473 (2)
    - MODEL75 (88)

The color gradient on the left (red to white) likely corresponds to a scoring scale, where red indicates high scores and white low scores. The “Component” scoring mode suggests that individual components (e.g., vehicle makes/models) are being evaluated separately rather than aggregated.

---

**Key Takeaways**

- The visualization compares annual trends (top) with monthly fluctuations (bottom) for a specific vehicle configuration (MFR3, MAKE15).
- The highest annual value (653 in 1999) and highest monthly value (41 in July) suggest seasonal or cyclical behavior.
- The filter hierarchy allows drill-down from broad categories (“All”) to specific makes and models, with counts indicating population size or frequency.
- The “Aggregation OFF” setting implies that the displayed values are not summed across filtered groups but shown per group.
- The interface supports dynamic filtering and scoring customization, typical of enterprise analytics dashboards.

No units are explicitly labeled on axes; all values are raw counts or scores. No confidence intervals or statistical measures are presented.

Figure 5.9: Compact mode. From left to right: legend, time widget and hierarchy widget.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000014_15b56ed5d59ef6b78fed454170787b287ca29d6239839ef302ff34bd1bc1ab98.png)

## 5.5 Data Filters

In this section, we describe the time and hierarchy widgets. These are used to model the fixed fields (date, make, model, etc.) in the complaint documents. They are domain specific and are used to filter data into logical subsets. See Figure 5.8 for a close up of our data filters.

## 5.5.1 Time Widget

The time dimension is encoded as a histogram, with the height of each bar denoting the volume of unique complaints for that time period. There are several granularity options with our document collection: daily, weekly, monthly or yearly. From an analysis of the incoming volume of documents, we found that daily and weekly granularity levels resulted in too much noise, these are discarded in favour of months and years.

The widget is made up of two sliders. The top slider represents time period in years, and the bottom slider represents time periods in months. Labels at the top of each bar give the numerical representation of the volume of documents, note for the month slider the volume is the accumulated sum across selected years. Markers at the bottom of each slider are used to select contiguous blocks. Selections of months and years are independent, for example, a person can select January to June, between 2000 and 2005. This selection behaviour allows people to focus and filter based on seasons and other sectional based divisions.

Interactions with the sliders are done through dragging their markers as mentioned above, or directly on the histogram bars. A double tap action on the year slider's bar provides a shortcut to select the entire year. A blue fill colour is used to indicate selected years and months. An animated transition is used to interpolate the height of the histogram bars.

## 5.5.2 Hierarchy Widget

The hierarchy widget is designed to model inclusive relationship, in particular, it is specifically designed to address the need for comparison (R2) and trend finding (R3). For our problem domain, this relationship is represented as the organizational hierarchy. Our data contains four such fields: manufacturer, make, model and model year. For example: Honda (Manufacturer) owns Civic (Make). These widgets are shown as a variant of the combo boxes which supports single selection, each item in the widget shows the name and the number of documents associated with this organizational level. Rather than having the readers comparing items by reading the numbers in text format, we double-encoded the number of documents as a horizontal histogram in similar style as the scented widget approach [56]. The bar for each item in the widget is shaded in light grey, and turns blue when the item is selected.

Each level of the hierarchy is shown in an individual widget. We position the widgets left-to-right across the display space, from the most general to most specific classification. Each widget's content is dependent on the selection made on its parent. For example, the "make" selection widget will contain different makes if "GM" is the selected manufacturer than it would for "Chrysler." Non-top level hierarchy widgets remain hidden from view until it has selectable content, thus at the start, only the top level (manufacturer) widget is visible.

## 5.5.3 Compact View

The system provides a compact panel that encapsulates the legend, time and hierarchy widgets as a work-around to create more screen spaces for the main visualization. As seen in Figure 5.9, the compact view removes much of the interactive GUI elements and replaces them with textual summaries placed across the top of the display. It allows viewers to zoom in closer on the 3D visualization and place interactive widgets in spatial positions that would have otherwise caused occlusion issues. A swipe gesture is used to toggle between the two views.

## 5.6 Design for Touch Surface

Touch-enabled systems can be deployed in situations that are otherwise cumbersome for systems that use mouse/keyboard input. For example, a walk-up-and-use scenario in a public place or within a meeting in an office setting. Our visualization is designed for these settings where traditional input devices may not be available, in particular the visualization system is suited for large touch displays. In this section we describe the gesture and interaction designs.

## 5.6.1 Semantic Zones

Zones are used to segment our display space and to process touch events. Each zone consists of one or more polygonal defined areas with predefined semantics for handling touch-based gestures. In the event that the zones overlap each other and the system receives an event, the event will be propagated to the zone with the highest priority, the remaining zones will ignore the event. The priorities are fixed and predetermined.

When a touch point is registered by the sensor hardware, the coordinate of the touch point is checked to see which zone it is in, a coupling is created to identify the touch point with a specific zone, the coupling will remain until the touch point is removed. The reason for this approach is to allow higher error tolerance, we want to avoid sudden changes of semantics which would defy user expectations. This approach allows a subset of our dragging gestures (lens handle, slider makers, and scrolling) to continue to execute even if the actual touch point is moved off the predefined areas.

In the list below, we summarize the different zones in the system:

- Visualization Zone: The main visualization, handles selection and deselection semantics of 3D objects, as well as heatmap selection.
- Time Zone: Covers the year and month time sliders.
- Filter Zone: Covers the organizational hierarchy widgets.

- Lens Zone: Handles semantics for change the physical attributes of a lens widget
- Document Zone: Covers the document widget.
- Empty Zone: An empty zone is a specially designated zone that is none of the above. Empty zone handles gestures related to camera and miscellaneous functions.

The priority of the zones are in reversed usage order. The most data specific widget, the document widget, has the highest priority, followed by lens, and the visualization zone. The remaining ones have the same priority as they have static positions.

## 5.6.2 Gesture Design

While we tried to adhere to commonly accepted gestures for navigation and selection based tasks, our gesture design is also influenced heavily by the hardware and the perceived usage scenario: an infrared sensor overlay placed atop a large, nearly vertical display screen. The hardware setup has several design implications. The infrared sensor is imprecise because it senses movements that are near the display instead of real touches, as such it is possible to introduce false positives due to hand posture and orientation. Software heuristics can be used to mitigate the consequences of these untended noises, however, there are ambiguous cases where software logic cannot guarantee the correct outcome. For example, imagine a single handed gesture with the thumb and index finger, we have noticed through experimental trials that the knuckles on the other fingers are often picked up as extra touch points as well due to their proximity to the sensor. In this case, it is difficult to tell which points are intentional without additional information such as camera or depth image. As the sensor provides only the XY coordinates, we cannot infer hand orientations. Thus, we decided to abandon any complex, explicitly-singledhanded, multi-fingered gestures in favour of a simpler, less error prone-approach. The final gesture set is an accumulation of several design iterations. At each iteration, fellow lab members were asked to pilot-test the new gesture recognitions and heuristics, their reactions and feedback were then incorporated into the next design iteration.

Within the current iteration, there are two types of basic touch gesture semantics: a short-touch and a long-touch. A short-touch consists of any gesture where the initial position is held for less than a threshold of 450 milliseconds, while a long-touch is held for longer. The threshold is derived from the pilots studies. Using the short-touches and long-touches as building blocks, we constructed a more complex gesture set:

- Touch/Tap: A short-touch followed by disengaging the gesture.

- Hold: A long-touch followed by disengaging the gesture.
- Drag: A short-touch followed by some movement.
- Drag-Hold: A long-touch followed by some movement.
- Swipe: A fast drag event.

Gestures are designed to be discrete and cannot be transitioned from one to another. For example, a dragging gesture to change the selected months cannot be transitioned to making a selection on the 3D visualization without lifting the hand.

Below we summarize the system's interactions:

- Perspective Manipulation: Perspective manipulation consists of the rotation of a 3D model and camera zoom. Rotation is achieved with a single point horizontal or vertical drag gesture, which corresponds to rotation of the XZ and XY planes. Zooming events are triggered by bringing together two touch points closer together or further apart. Zooming gestures are similar to "pinch" and "spread", however the points are much further apart than normal to avoid the problems of singled-handed multi-finger gestures. All perspective manipulations must start in the empty zone.
- Entity Selection: Entity selection is triggered with a single tap on the mesh representing the entity or on the entity's heatmap.
- Tooltip: A hold gesture, or drag-hold gesture over the heatmap's cells will toggle the tooltip.
- Lens Manipulation: A lens widget is created by specifying its diameter with two hold points, for example using index fingers on left and right hand to create the diameter. We impose a minimum and maximum diameter length to keep the physical size of the lens within reason, with our display hardware, we use the range between 100 to 500 pixels. Dragging gestures performed on the inner part of the lens shift the lens' location, while dragging gestures performed on the border resize the lens with respect to the point's distance away from the centre. A resize that results in a diameter that falls below the minimum threshold removes the lens widget all together. The handle tab on the widget adjusts the depth parameter, dragging the handle counter-clockwise increases the cutting depth, while the reverse decreases the cutting depth. We modelled this behaviour after the zooming mechanism on the barrels of camera lenses.
- Text Browsing: The document widget is toggled with a hold gesture over the empty zone. An active document widget has two zones, the left-most 80 percent of the

Figure 5.10: Clockwise from top left: short touches, transitions, unrecognized points, long touches.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000015_ce1df935431def88e8ca1358c9a8116f5cf68d4b66b96137eda9cc0935b17a61.png)

[Figure Type]: Scientific Illustration / Diagram of Particle Dynamics or State Transitions

This figure is a four-panel scientific illustration, likely depicting different modes of particle motion, interaction, or state evolution in a physical or computational system. The panels are arranged in a 2x2 grid, separated by thin gray lines, and each panel contains stylized representations of particles (rendered as blue circular gradients) and their associated trajectories or structural configurations.

Panel 1 (Top-Left):
- Shows two identical, isolated, solid blue circular particles with radial gradient shading (darker center, lighter edges).
- No motion trails, orbits, or interactions are depicted.
- Interpretation: Represents static, non-interacting particles — possibly initial conditions, ground state, or equilibrium positions.

Panel 2 (Top-Right):
- Two blue gradient particles, each emitting a trail of progressively smaller, fainter, semi-transparent circles extending outward in curved paths.
- The trails suggest motion over time or decay of influence/radius.
- Interpretation: Depicts dynamic behavior — perhaps diffusion, emission, signal propagation, or orbital decay. The fading trail may indicate diminishing intensity, distance from source, or temporal evolution.

Panel 3 (Bottom-Left):
- Two blue gradient particles, each enclosed within a thin, incomplete circular ring (like a partial orbit or containment field).
- One ring is nearly complete; the other is more open, suggesting asymmetry or phase difference.
- Interpretation: May represent constrained motion, orbital resonance, or quantized states. The rings could denote potential wells, magnetic confinement, or periodic boundary conditions.

Panel 4 (Bottom-Right):
- A cluster of overlapping, thin-lined, hollow circles of varying sizes, arranged in an irregular, cloud-like formation.
- No filled centers or gradients — only outlines.
- Interpretation: Likely represents a statistical ensemble, distribution of positions, or final state after dispersion. Could model Brownian motion outcomes, particle collisions, or spatial uncertainty.

Overall Technical Relevance:
The figure appears to illustrate a progression or comparison of particle behaviors under different constraints or conditions:
- Panel 1: Static baseline.
- Panel 2: Dynamic emission or propagation.
- Panel 3: Constrained or resonant motion.
- Panel 4: Dispersed or randomized final state.

This could be relevant to fields such as:
- Physics (e.g., quantum mechanics, plasma dynamics)
- Chemistry (e.g., molecular diffusion, reaction kinetics)
- Computer Science (e.g., particle simulation algorithms, agent-based modeling)
- Biology (e.g., cell motility, protein folding pathways)

No axis labels, legends, titles, or numerical data are present — thus, quantitative analysis is not possible. The visual language suggests conceptual or qualitative representation rather than empirical measurement.

Key Takeaways:
- The figure uses consistent visual metaphors (blue gradients for particles, lines/rings for motion/constraints) to convey abstract physical concepts.
- Progression from static → dynamic → constrained → dispersed states implies a narrative of system evolution.
- Absence of text or scale indicates this is a schematic or conceptual diagram, not a data plot.

[Figure Type]: Scientific Illustration / Diagram of Particle Dynamics or State Transitions

document panel is used for reposition, while the right-most 20 percent for scrolling. Both reposition and scroll actions use the drag gesture.

- Hierarchical Widget: A single touch gesture is used to open, close and to make selections. Scrolling is achieved by performing a vertical drag gesture on the item list.
- Time Widget: Single touch gesture is used to send select events to individual time sliders. Dragging gesture is used to move the slider markers.

## 5.6.3 Visual Feedback

When using the keyboard, the mouse and other hardware peripherals, actions are rewarded with some type of haptic feedback, for example we know when a key on a keyboard is pressed of depressed. This behaviour allows people to be more keenly aware of the system's current state. This is not true with touch interfaces, with touch and sensing technology, it is possible for touch points to become lost during a gesture. This is due to the users unconsciously lifting their fingers. When this happens people can get confused because they may be not be aware that their touch points are lost since their fingers are still contacting the surface, there is no feedback system to alert the user that the actual touch point had disappeared. To accommodate the lack of physical responses, we implemented our own visual feedback. We created four different types of visual cues, which we summarize below and can be seen in Figure 5.10.

- Short Touch Point: Whenever a touch point is registered, we render a gradient circle at the XY screen coordinate as detected by the sensor. The radius of the circle is slightly larger than the average fingertip such that is is always visible (about 15 pixels on our display). The position of the circle is updated to synchronize with sensor updates, and is removed when the touch point is rescinded. This visual cue provides viewers immediate feedback of the active touch points.
- Long Touch Point: A long touch point has the same basic visual cue as a short touch point. A long touch starts off as a short touch point, a ticking timer running in the background determines when the short touch transitions into a long touch. We visualize this timing sequence as an arc outside of the circle, which expands with an increasing central angle and opacity that are mapped to the amount of time elapsed. A long touch gesture is achieved once the arc has travelled the entire circumference, becomes a ring and locks down. Any interruption during the transition phase will remove the animation, the gesture will return back to a normal touch point.
- Trails: The system keeps track of previous updates for all points. We visualize up to the last 10 most recent updates as breadcrumb trails. The trails serve as a reminder of the type of high level gesture that is being performed. Furthermore it serves as an additional visual cue to identify the current touch point location. The trail points are rendered as smaller versions of touch points.
- Unrecognized Points: These visual cues are used to denote points that were rejected by our evaluating heuristics. This cue gives the viewers some sense of the hardware

capabilities and deficiencies. We think this is useful as a learning device since viewers are able to see where they may inadvertently cause unwanted touch points and use this experience to adjust how they operate their gestures next time they interact with the display. We visualize this as unfilled circles that decrease in opacity and radius with time, they are removed from the system when the radius reaches zero.

An additional visual feedback was created to visualize processing time. Due the size of dataset, the system may incur a slight delay between re-evaluation of the visualization. We draw a small clock icon at the position where the last action was performed to indicate the system is processing, the clock fades into the background once the data processing is completed.

## Chapter 6

## Enabling Analysis

A comprehensive analytic system requires a variety of ways to manipulate and looking at data. In this section we describe solutions for trend detection, making comparisons and high level overview.

## 6.1 Heatmap Perspective

The heatmap widget has generic support for visualizing a time series data. It allows different time series to be interchanged within the heatmap itself, showing different perspectives. This was done to support the different types of analytical tasks discussed in Chapter 3. These tasks, such as finding seasonal trends of a component and finding the worst performing component, are quite different, requiring a localized view showing how a single component performed over time, and the other requires a very high level view designed to draw out outliers.

Our visualization provides several different perspective views as shown in Figure 6.1, all based on the occurrence score. The score of each entity of each month is transformed by a divisor, which determines the type of semantic we want to show. The available heatmap perspectives are listed below:

- Month-Max: A monthly perspective where the score of each month is divided by the maximum score for that month amongst all components in the selected time.
- Component-Max: An entity-level perspective where the score of each month is divided by the maximum month score of the entity over the selected time. This is the default perspective in the system.

Figure 6.1: The different heatmap perspectives. Left displays the monthly perspective, centre displays the component perspective, and right displays the global perspective

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000016_35bc04dd43a01adbce79822637b2db0c6d873285795a901149c4a65784d2da77.png)

[Figure Type]: Data Visualization (Heatmap Grids)

This figure presents three vertically aligned columns of heatmaps, each representing a different aggregation level: “Month Max,” “Component Max,” and “Global Max.” Each column contains five rows, corresponding to five distinct vehicle components: brake, wheel, engine, suspension, and accelerator. The labels for each row include the component name followed by a ratio in parentheses (e.g., “brake (24728/24728)”), which appears to represent a count or frequency metric — possibly indicating total occurrences or normalized values across time or samples.

Each heatmap consists of a 2x10 grid of colored squares (20 cells per component), where color intensity (from pale beige to deep red) visually encodes magnitude — likely representing maximum values observed within that aggregation scope. Darker red indicates higher values; lighter shades indicate lower or near-zero values.

Key observations per column:

- **Month Max**: Shows the highest intensity (darkest red) across nearly all cells for every component, suggesting that within each month, the maximum recorded value for each component was high and widespread. For example, “brake” shows full saturation (all 20 cells dark red), while “suspension” and “accelerator” show mostly light tones with only a few darker cells.

- **Component Max**: Displays significantly reduced intensity compared to Month Max. Only a few cells per component are moderately to darkly shaded, indicating that when aggregating maximums across all months for each component individually, the peak values are concentrated in fewer instances. For instance, “brake” has two dark cells, “engine” has three, and “suspension” has four.

- **Global Max**: Exhibits the lowest overall intensity, with most cells being very pale or empty. This suggests that when considering the absolute maximum across all time and components globally, the peaks are sparse and low in magnitude relative to the other aggregations. Notably, “brake” and “wheel” have one or two faintly shaded cells, while others like “engine” and “suspension” show almost no visible coloration.

Quantitative trends:
- The ratios (e.g., 24728/24728) remain constant across all three columns for each component, implying these are fixed denominators or totals used for normalization or scaling — not varying by aggregation level.
- The visual decay from Month Max → Component Max → Global Max reflects decreasing granularity and increasing sparsity of extreme values as the scope expands temporally or spatially.
- Component-specific patterns emerge: “brake” consistently shows the highest activity across all levels, while “suspension” and “accelerator” exhibit minimal activity even at the monthly level.

Technical relevance:
This visualization likely supports failure mode analysis, stress testing, or reliability engineering in automotive systems. It enables comparison of how frequently or intensely specific components reach their operational limits under different temporal scopes (monthly vs. component-wide vs. global). The consistent ratios suggest standardized data collection or simulation parameters across components.

No axis labels or units are explicitly shown, but the structure implies categorical comparison rather than continuous measurement. The absence of legends or scales necessitates inference based on relative coloring — a common practice in exploratory data visualization for qualitative pattern recognition.

In summary, this figure illustrates hierarchical aggregation of component-level maxima, revealing that while monthly peaks are broad and intense, global extremes are rare and localized — a critical insight for prioritizing maintenance, design robustness, or risk mitigation strategies.

- Global-Max: A global perspective where the month score is divided by the maximum overall monthly score.

Here we illustrate how the perspective scoring works with an example of a time over a period of three months: Suppose there are two entities, engine and brakes and their occurrences scores over the three months are (1, 10, 100) and (10, 15, 20) respectively. In Table 6.1 we show the entities' month score under each perspective.

The monthly perspective draws out the highest scored entity of each month, thus they are 10, 15 and 100 over the 3 months shown. Component view is localized for each entity, thus it is 100 for engine entity and 20 for the brake entity over the 3 months. Finally global perspective uses global maximum as the divisor, which is found in the engine entity in the third month.

Table 6.1: Sample perspective-based scores.

|        | Month Max   | Month Max   | Month Max   | Component Max   | Component Max   | Component Max   | Global Max   | Global Max   | Global Max   |
|--------|-------------|-------------|-------------|-----------------|-----------------|-----------------|--------------|--------------|--------------|
| Engine | 1/10        | 10/15       | 100/100     | 1/100           | 10/100          | 100/100         | 1/100        | 10/100       | 100/100      |
| Brake  | 10/10       | 15/15       | 20/100      | 10/20           | 15/20           | 20/20           | 10/100       | 15/100       | 20/100       |

Each of the perspectives above answers different questions and has its own advantages and disadvantages. The month-max perspective allows people to compare component-tocomponent by month, but comparison against adjacent cells are meaningless because each cell uses a different base value. The component-max perspective is the opposite, it allows us to see trends with a single entity, but it does not allow comparison across components. Lastly, the global-max perspective is good at showing the outliers and supports both month-to-month and component-to-component comparisons, but it is difficult to see overall trends because the outliers, if any, will dominate and push all non-outliers into the same scoring bin.

To put the different perspectives in better context, we compile a list of sample questions that can be answered with these different perspective views:

- Month-Max: In month X, which vehicle component had the most complaints?
- Component-Max: Are there more braking problems in the summer months or the winter months? Are the number of complaints for wheels increasing or decreasing?
- Global-Max: What are the most unreliable vehicle components?

Going back to Figure 6.1 as an example, one can make some interesting observations. From the component view in the centre, a person can see that there are two distinct outliers in the second and third months of the second year, in particular, one can see the scores getting lower, then there is a resurgence around July and August in the second year. Switching to the month-maxa perspective, one can observe that during the two year period, the most significant components seem to alternate between the brake and engine component, with the sole exception of accelerator appearing in a single month. Lastly, the global perspective yields three outliers, February and March from the brake entity and February from accelerator entity. However, note the rest of the cells are pushed into the lower brackets and not possible to detect any other trends.

The heatmap viewing perspective is at a global scope, thus a change in perspective will affect all visible heatmaps. This keeps the interface consistent and avoids viewers from switching to different modalities when they shift their attention from one heatmap to another. The view switching mechanism is realized as a drop-down control sitting atop the hierarchy widgets and shows the currently selected viewing mode.

## 6.2 Comparison

Comparison mode allows people to compare entity occurrences across two different subsets of the data. To select data to compare, we provide two sets of filter widgets which can be used to specify manufacturer, make, model and model year. Each set of filters specifies a query, which we will call Q1 and Q2, and each query is assigned a colour, which is used in the visualization. For example, we can compare Honda Civic (Q1) to Toyota Corolla (Q2), or we can compare Ford Focus (Q1) against all other Ford vehicles (Q2), by not fully specifying Q2.

Two separate measures are used to render the comparison view. The contribution sum is the aggregated component score from the two query sets: it reflects the overall importance of the component by emphasizing the most frequently occurring components matching Q1 and Q2. The percentage difference describes the relative frequencies of a component, whether it occurs more frequently under Q1 or Q2 relative to the total contributions from Q1 and Q2 respectively. The percentage score is calculated as the component score divided by the total contribution. Then the percentage difference follows as percentage score Q1 minus percentage score Q2, with the sign and magnitude indicating which query set has the stronger presence of that component.

We made the decision to use percentage-based comparisons because it enables the comparison of query results of different sizes. For example, we can compare a large manufacturer against a small manufacturer, even though we would expect the large manufacturer to have a greater number of complaint reports. These scores are used to render the 3D view. Using the percentage difference, the colour of the outline of a component indicates which query set has the higher rate of complaints, and the opacity of the outline indicates the strength of the difference. Using the contribution sum, the standard hue and opacity encoding is used to indicate the sum of the two query sets, giving an impression of the overall importance of that component. Thus, a highly problematic component from both queries will have a strong presence overall but with a faint outline, while a lopsided but infrequently mentioned component will have strong outline but barely visible interior colour.

As an example, see Figure 6.2. Vehicle A (pink) is compared first against vehicle B at the top and vehicle C at the bottom. We can observed that vehicle A has more complaints about the hood than both B and C. We can also infer that B has serious problems with brakes and C has serious problems with engine.

By default, comparison mode is turned off. It is activated when the viewer switches the second hierarchy widgets from the "None" position to a valid selection. Subsequent query modifications are carried out in comparison mode until the selection is turned to "None" again.

## 6.3 Aggregation

By default, the system treats each object individually rather than object groups. For example "seatbelt", "backrest" and "seat" are all processed separately, even though they are logically under the group "seat." This setting allows people to isolate and identify low-level problems accurately. There are times, however, when this level of information is unnecessarily detailed and a higher level of abstraction is desirable. For example, a consumer may only want to know about general problem areas rather than specific details about each component.

Aggregation mode mimics the type of high level rating system found on consumers review websites. When aggregation mode is enabled, individual objects, and their scores are aggregated up to the first level entities in the keyword hierarchy. In our specific case, the first level are the major sub-systems in a vehicle. Aggregated components responds to interaction events as a single group, thus, selecting the "seatbelt" will select the entire "seat" subsystem.

Figure 6.2: Top: Vehicle A (pink) versus vehicle B (green), the brake appears to be the dominant issue and B has the higher rate of complaints. Bottom: Vehicle A (pink) versus vehicle C (green), the engine is the dominant issue and B has higher rate of complaints.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000017_136c465f18ea90a3d764a24a272f77318943313ce56a17b4689c6adf602c11db.png)

[Figure Type]: Technical illustration of two vehicle powertrain configurations, presented as semi-transparent 3D cutaway models with color-coded subsystems.

The image displays two identical vehicle chassis layouts (top and bottom), each rendered in a wireframe-style 3D model with selective transparency to reveal internal components. The vehicles are shown from a front-three-quarter perspective, angled slightly upward, allowing visualization of the engine bay, cabin, drivetrain, suspension, and wheels.

Color coding is used to distinguish major subsystems:
- **Pink/magenta**: Highlights the front structural frame rails, bumper reinforcement, and possibly crash zones or mounting points for front-mounted components.
- **Green**: Outlines the passenger cabin structure, door frames, roof rails, and rear suspension linkage — indicating body-in-white or structural integrity zones.
- **Beige/tan**: Represents interior elements such as seats, dashboard, floor pan, and wheel hubs — likely representing non-structural or functional assemblies.
- **Red/brown (bottom image only)**: In the bottom configuration, the engine block is rendered in solid red/brown, contrasting with the beige engine bay in the top image. This suggests a comparison between two engine types or placements — possibly conventional internal combustion (bottom) versus electric motor (top).
- **Gray wireframe**: Underlying skeletal structure of the entire vehicle, including chassis rails, subframe, and exterior contours.

Key technical observations:
- Both configurations show a front-engine, front-wheel-drive layout.
- The top image features a compact, possibly electric motor assembly in the engine bay (no visible exhaust manifold or intake ports; cylindrical shape typical of EV motors).
- The bottom image shows a traditional V-type or inline engine with visible cylinder heads and intake/exhaust manifolds, colored red/brown to emphasize its presence.
- Suspension systems (control arms, struts) are visible at all four corners, with green outlines suggesting structural integration.
- Wheels are depicted with multi-spoke rims and brake calipers (red accents on front wheels).
- No text, labels, legends, or axis data are present — this is purely a comparative schematic without quantitative metrics.

Technical relevance:
This figure serves to compare two distinct powertrain architectures within the same vehicle platform — likely illustrating the transition from internal combustion engine (ICE) to electric vehicle (EV) design. The consistent chassis and cabin layout emphasize modularity and platform sharing, while the differing engine/motor configurations highlight how propulsion systems can be swapped without altering the overall vehicle architecture. The use of color-coding aids in identifying structural vs. functional components, supporting engineering analysis of packaging, weight distribution, or safety cell integrity.

No numerical values, confidence intervals, or directional flows are depicted — this is a qualitative comparative illustration grounded in automotive engineering design principles.

Figure 6.3: Top: Aggregation mode disabled. Bottom: Aggregation mode enabled, note that the seats now appear more prominent in the visualization. The accompanying tree diagram shows how entities are organized.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000018_368536c3221209db86596621e828b678bf8136289a7df17fe7c51ae984450e8d.png)

[Figure Type]: Illustration of a vehicle’s internal structure with corresponding hierarchical tree diagrams illustrating component grouping or abstraction levels.

The figure presents two vertically stacked illustrations, each combining a semi-transparent 3D model of a passenger vehicle (showing engine bay, cabin, seats, wheels, and chassis) with an adjacent blue-node tree diagram. The top illustration shows a more detailed interior with visible seats and dashboard; its tree diagram has nodes labeled 1 through 8, arranged in a binary tree structure rooted at an unlabeled white node. Node 1 branches to 4 and 5; node 3 branches to 6, which further branches to 7 and 8; node 2 is a leaf. The bottom illustration highlights seating areas with orange-tinted upholstery and a larger engine block; its tree diagram groups components into three rectangular regions labeled 1, 2, and 3. Region 1 contains a subtree with three nodes (rooted at a blue node with two children). Region 2 contains a single isolated blue node. Region 3 contains a subtree with four nodes (a root with two children, one of which has two children).

Technical relevance: This visualization likely serves to demonstrate hierarchical decomposition or modular organization of vehicle subsystems — possibly for software architecture, control systems, or design modularity. The trees may represent abstraction levels (e.g., top-level system → subsystems → components), where the bottom diagram emphasizes partitioning into functional modules (regions 1, 2, 3), while the top diagram shows finer-grained component relationships. The color coding (orange seats/engine in bottom view) may indicate active or highlighted subsystems corresponding to specific tree regions. No axis labels, legends, or numerical data are present — the focus is structural and conceptual mapping between physical vehicle parts and logical hierarchy.

Key takeaways:
- The vehicle models serve as contextual anchors for abstract hierarchical representations.
- Tree structures encode relationships: top diagram = flat/explicit parent-child; bottom diagram = grouped/clustered modules.
- Visual emphasis (color, grouping boxes) suggests functional or logical segmentation rather than geometric or spatial arrangement.
- No quantitative metrics or units are provided — interpretation relies on structural topology and visual grouping cues.

Figure 6.3 shows a before and after illustration of using aggregation mode. A default rendering is shown in the top portion, one can only observe that brakes is the most severe out of all components. The bottom shows the aggregated view, one can observe that on a higher level, the seat subsystem is quite problematic. Example schematic diagrams show how the entities are organized; at the top each entity is treated as unique individuals, at the bottom entities are grouped together to create subsystems.

Aggregation mode is enabled/disabled by a toggle switch located at the top portion of the display interface. Aggregation mode is not exclusive, both aggregation and comparison modes can be enabled at the same time, allowing viewers to make comparison of major component systems.

## Chapter 7

## Implementation

In this chapter we discuss the design of the visualization system in brief. We then look at some of the non-trivial issues that were encountered during the implementation phase, what are their impact on the visualization as a whole and our solutions.

## 7.1 Environment and Architecture

The implementation of this prototype is done in the Java programming language. Graphics are rendered through Java for OpenGL graphics library. A MySQL database is used to host the raw text and document tags. Our graphics hardware is a NVIDIA Quadro FX video card, and we were able to achieve a frame rate between 15 to 30 FPS. The prototype is designed to run on 1680×1050 screen resolution.

The application can be decomposed into two subsystems: a parser system for generating entity scores and a visualization system. A high level overview of the system architecture is shown in Figure 7.1. The entity parser consumes two inputs, the keyword hierarchy and the document texts, it then computes occurrence and co-occurrence scores and writes the results to the database. The parsing details are covered in Chapter 4.

The visualization system implementation uses a standard two-tier design: A persistence layer and an interface layer. The persistence layer is in charge of database transactions, cached resources and system states. The interface layer takes care of the rendering and any user triggered events. The visualization is state-driven and the current state is stored in the persistence layer. The reason for a state machine model is to allow us to programmatically alter the visualization, and allow the system to be deployed to different platforms without major changes.

Figure 7.1: High level system architecture.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000019_3e4ba43b65a454c3aa275e3a2bb25a767d4a3b2495cdf34cc74d915d9487f7c6.png)

[Figure Type]: System Architecture Diagram

This figure illustrates a layered software architecture for a system that processes and renders 3D models, likely within an educational or interactive context (e.g., a virtual lab or simulation platform). The architecture is organized into three main vertical layers: Interface Layer, Persistence Layer, and external data/model sources. Data flows are indicated by directional arrows.

**Layered Structure and Components:**

1. **Interface Layer (Leftmost container):**
   - Contains two primary components:
     - **Event Manager**: Receives user or system events and forwards them to the State Manager in the Persistence Layer.
     - **Render Task**: Represented as a stack of overlapping rectangles, indicating multiple concurrent or queued rendering operations. It sends rendering requests to the Cache Manager in the Persistence Layer.

2. **Persistence Layer (Middle container):**
   - Manages state, caching, and model data. Contains three sub-components:
     - **State Manager**: Receives events from the Event Manager; responsible for maintaining and updating application state.
     - **Cache Manager**: Receives render tasks from the Interface Layer and interacts bidirectionally with the Database (receives data from it, sends data to it). Also receives data from the Entity Parser.
     - **Model Manager**: Receives 3D Models directly from an external source and likely manages their loading, transformation, or display state.

3. **External Data and Model Sources (Right side):**
   - **Entity Parser**: Acts as a central ingestion point. It receives input from two document types:
     - **Vocabulary**: Likely structured text or metadata defining terms, labels, or semantic content.
     - **Documents**: General documents (possibly instructional, contextual, or descriptive) that feed into the parser.
     - The Entity Parser outputs parsed entities to the Cache Manager.
   - **Database**: A cylindrical icon representing persistent storage. It exchanges data with the Cache Manager (bidirectional arrow), suggesting read/write operations for cached or processed data.
   - **3D Models**: An external file or asset source feeding directly into the Model Manager, indicating that 3D geometry is loaded independently of document parsing.

**Data Flow Summary:**
- User/system events → Event Manager → State Manager
- Render tasks → Cache Manager ↔ Database
- Vocabulary/Documents → Entity Parser → Cache Manager
- 3D Models → Model Manager
- Cache Manager ↔ Database (bidirectional)
- All components within layers are logically grouped; cross-layer communication is explicit via arrows.

**Key Takeaways:**
- The architecture separates concerns: UI/event handling (Interface), data/state management (Persistence), and external asset ingestion (right-side components).
- The Cache Manager serves as a hub for rendering, database access, and parsed entity data.
- The system supports asynchronous or batched rendering via the Render Task stack.
- 3D models and textual/vocabulary content are ingested separately but converge at the Cache Manager for unified processing.
- No mathematical operations or numerical values are depicted — this is purely a structural and flow diagram.

The design suggests scalability (via Render Task stacking), modularity (clear layer separation), and integration of heterogeneous data sources (documents, vocabulary, 3D assets) into a cohesive runtime environment.

The major modules of our system, as well as their functionalities are listed below:

- Render Task: Each rendering task is responsible for rendering a functional part of the interface. We have four primary rendering tasks: 3D visualization, filters, lens, and visual feedback. All rendering tasks poll the persistence layer at the beginning of their draw-loop to check if there are any updates.
- State Manager: State Manager keeps track of all states used to calculate the current visualization, as well as the states of all interactive elements.
- Model Manager: The model manager stores the 3D model geometries, it allows access to 3D information at various levels: models, components, polygons, and finally vertices.
- Cache Manager: Cache Manager is responsible for handling all actions that impact the occurrence and co-occurrence scores, as well as any database queries.
- Event Manager: Event Manager listens to user interaction events, it communicate changes to the State Manager. All the hardware specific tunings reside in Event Manager.

## 7.2 Implementation Challenges

During the development of the software prototype, we have encountered several nontrivial problems. While these issues are not a part of our visualization design, they nonetheless impact overall user experiences via the degradation of aesthetic and usability of the system. In this section we discuss these problems and our proposed solutions.

Figure 7.2: The left image is rendered in correct back-to-front order. The right image is outof-order, the green square does not properly blend into the blue square.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000020_44dbbe52e43c3e6161cafa0b875e8f42e0edff877ce605b3ce84a5a96d412be4.png)

Figure Type: Illustration

The image displays two side-by-side abstract geometric compositions, each consisting of four overlapping translucent squares in distinct colors: red (bottom-left), green (middle-left), blue (top-right), and purple (center-right). The squares are arranged in a staggered, layered fashion such that their intersections produce blended hues due to transparency.

Left Composition:
- Red square (bottom-left) overlaps with green square → produces yellowish-green.
- Green square overlaps with blue square → produces teal/cyan.
- Blue square overlaps with purple square → produces dark indigo.
- Red square also partially overlaps with blue → produces muted magenta/pink.
- Central region where all four squares overlap is not explicitly shown as a single color; instead, pairwise and triple overlaps dominate the visual field.
- No text, labels, axes, or numerical data are present.

Right Composition:
- Identical arrangement of four colored squares (red, green, blue, purple) in the same relative positions.
- However, the central overlap region between green, blue, and purple squares now exhibits a distinct purple hue — suggesting either a different blending mode, opacity level, or intentional modification compared to the left composition.
- All other pairwise overlaps remain visually consistent with the left composition.
- Again, no textual elements, measurements, or scientific annotations are visible.

Technical Relevance:
This illustration likely demonstrates principles of color mixing under additive or subtractive blending models, transparency effects, or layer compositing in digital graphics. It may serve as a visual aid in explaining how overlapping translucent shapes interact optically or computationally — relevant to fields such as computer graphics, optical physics, or design theory. The difference between the two panels suggests a controlled variable (e.g., blending mode, alpha value, or color space) affecting the resulting composite color at the intersection point.

Key Takeaways:
- The figure uses color and transparency to convey information about layer interaction.
- The only discernible difference between the two panels is the color of the central overlapping region (teal in left, purple in right), indicating a change in one parameter affecting that specific area.
- Absence of labels implies the image is conceptual or demonstrative rather than quantitative.
- Structurally identical layouts suggest a before/after or comparative scenario focused on localized color transformation.

## 7.2.1 Order Independent Transparency

Chapter 5 mentioned briefly that rendering translucent geometries in 3D space can create artifacts, here we will describe this in greater detail and outline our work-around solution. There are two options in the graphics API that controls transparency effects:

- Enable Blending: This option allows foreground objects to blend with background objects.
- Disable Depth Testing: This option renders all geometries regardless of depth and overlaps.

Geometries are typically not sent to the hardware in sorted order, so they are neither front-to-back nor back-to-front. A hardware supported depth buffer resolves the out-oforder polygons by selecting the fragment closest to the eye position. With transparent effect in use, fragments are blended together rather than going through the selection process. Where the problem arises is that alpha-blending is not commutative, for example: red+green+blue is not equivalent to red+blue+green. The effects of out-of-order blending versus in order blending is shown in Figure 7.2.

The major problem of out-of-order blending is that objects that are supposed to be behind can appear to be in front, making it difficult for the viewers to judge an objects depth correctly. In the visualization, this is not only distracting, but can mislead viewers to select incorrect entity components.

Na¨ıvely, we can either sort the geometries or use space partitions to force geometric objects into depth order. However, these na¨ıve solutions tend to have very expensive computation, and are view-dependent, which results in re-computation whenever the viewing perspective changes. There are also pathological cases where polygons intersect each other, which cannot be solved with partitioning or sorting alone.

There are alternative blending algorithms that look at minimizing the effects of orderdependent terms in blending equations, but there is a threshold on the amount of transparency that can be applied [5, 31]. Other works use hardware features to allocate a buffer to emulate sorting operations [5, 33, 59], these algorithms produce more accurate results, albeit bounded by hardware constraints or the complexity of the scene itself.

In this prototype, we use an implementation of dual-depth-peeling [5], which "peels" the 3D scene apart layer by layer into textures, before recomposing these textures into a final texture in depth order. The implication of this peeling effect is that it effectively changes the rendering process from single to multiple passes, and that performance depends on the depth complexity of the scene. This method yields accurate and eye-pleasing results. While more performance-friendly methods exist, we decided that this was the most reasonable approach because the required features are available on most hardware at the time of implementation.

## 7.2.2 Cache and Stabilization

Because the size of the dataset used to render the visualization can vary greatly, database query performance tends to vary as well. To compound the problem, most queries in the system are aggregation-based queries and create additional performance overhead. Overall database execution time can vary from a few milliseconds to several seconds. We found this to be unacceptable because people should not have to deal with inconsistent processing times.

Here we introduce an intermediate in-memory cache to store the aggregated scores of each entity. The cache is created at system initialization, then queries are executed against the cache rather than the database. The cache organization is specific to this dataset, however the idea itself is generalizable.

The cache is realized as a hierarchy of lookup tables. It is modelled based on the time and hierarchy filters and how we perceive people use the visualization. The cache levels are, from most general to most specific: time period, entity, manufacturer, make, model and model year.

Each node in the cache hierarchy contains three things: a reference to all its direct children nodes, an aggregated score of all its children, and a reference to the documents that match the node which are used to calculate co-occurrence. For example, a node corresponding to (July 2010, engine) will have the following:

- An aggregated score total that indicates the number of occurrences of engine in documents relating to incidents during July 2010
- A listing of unique document IDs that match the above criteria
- References to children nodes (manufacturers) that match the above criteria

The overview visualization is then constructed by iterating over the desired time periods. We then apply the hierarchy filters to find the correct cache nodes for each entity part, and finally sum up the node's entity scores across the time periods. Because cache table lookup is close to constant time, our queries result in a much more stable performance compared against database queries. On average we found the cache queries take about 100 to 200 milliseconds to execute, which we found to be acceptable.

## 7.2.3 Multi-Touch Heuristics

Touch sensors have a few drawbacks; there is inherent noise that comes from performing gestures, in addition, our inability to hold our hands perfectly still accentuates this issue by creating jitters. In our particular use case, the upright display makes certain gestures difficult, for example, in an informal evaluation of the display we found that tracing certain curvatures introduced a lot of noise because the knuckles of other fingers are sensed as false-positives as result of drifting too close to the screen itself.

These noises degrades user experiences, as they trigger unexpected events within the system. We introduced a set of software heuristics as an intermediate step between when the points are sensed and when they are executed. In general, these heuristics remove unintended touches and prevent jittery animations that result from minute movements. While these are designed specifically to deal with our hardware issues, we believe rules are general enough that they can be adopted to other touch sensors.

Real Update: The muscle deformation when pressed against the display, paired with

- inability to keep still postures result in sensor registering jittery updates. This is undesirable because it induces a shaking effect, which is usually unnecessary because the updates are minute. To compensate, the system only accepts an update if it is at least P number of pixels away from the previous updated point.
- Coincidental Points: When a touch is initialized on the touch surface, there is a possibility that more than one touch point will be registered. This is similar to the case we presented above. To reduce this scenario from occurring, we store the XY-coordinate and the time that the touch point is created. If a touch point is created too close to any other touch point within a time threshold T, that point is rejected.
- Movement Buffer: When a gesture is in transition (moving), there are cases where other parts of the hand will inadvertently cause false-positives. We try to neutralize these occurrences by introducing buffer zones around touch points that are in motion. New touch points cannot be created if they fall within P pixels of a point that is in transition.
- Reinforce Intention: This heuristic deals with reducing jitters on the initial touch. This can be seen as a special case of the Real Update heuristic, but while Real Update tosses away extremely small updates in general, the first update can be quite large, probably due to the act of pressing the finger against the display, where the deformation of the finger is registered as the initial movement of the touch point. We made it such that the first update must be at least P pixels distance in magnitude. This heuristic is not applicable to the lens widget or the document widget because we want them to be immediately responsive to movement.
- Dead Zones: In some cases, the act of lifting up a finger to disengage a gesture will trigger a new touch point. This makes selection problematic, as selected entities will be deselected immediately. To resolve this issue the system imposes dead zones. When a touch is removed, the area around it will become unavailable for a small amount of time, during which all new touch points are ignored.

## Chapter 8

## Scenarios and Evaluation

In this chapter, we present several scenarios to show the possible uses cases for our visualization. Following that, in the second section we present a qualitative evaluation study of our system, discuss the study results and our observations.

## 8.1 Scenarios

We present three different scenarios to show how different facets of the visualization can be used to analyze data and facilitate decision making tasks. The first two are hypothetical scenarios and are used to demonstrate our system functions: spatial exploration and making comparisons. In the third and last scenario, we take a look at a real world event and see if the dataset reveals any interesting facts surrounding the event.

## 8.1.1 Spatial Exploration

This scenario describes how a regular consumer, Jason, may use the visualization to research a problem. Jason has about three years of driving experience but does not know a lot about cars. Recently, while driving, he noticed a rattling sound coming from the passenger side of his vehicle. He decides to conduct some research on his own before taking the car back to the dealership.

Using the visualization, Jason filters the dataset to focus on his vehicle model. Since Jason is not sure exactly where the noise came from, he uses the lens widget to focus on components near the front-passenger region. Using the lens, Jason can see that the suspension component has a higher number of complaints registered against it than the other components in the focused area. Jason then selects the suspension component using the heatmap, and toggles the document widget so he can read through the actual complaint reports. After a few minutes of reading, Jason notes that there are at least eight or nine reports that seemed to document similar noise issues and point to defective suspension setup. Jason decides that he should contact his dealership to have them check it out.

## 8.1.2 Vehicle Comparison

This scenario describes how our visualization may guide purchasing decisions. Sara just accepted a job offer across town, and is looking to purchase a car for her commute. She previously had her mind settled on a used Honda Civic, but her friends have been saying good things about Nissan Sentra. With the visualization system, Sara uses the comparison function to compare Civic to Sentra, she then turns on the aggregation mode function so the visualization shows the system level view.

Sara sees that engine and wheel components are both lightly shaded, which indicates that neither one had serious issues regarding these sub systems. However, she notices that there are dark green outlines around several components, using the lens she identifies them as parts of the transmission subsystem. It seems like Sentra had a much higher rate of transmission failure than Civic. Selecting the transmission, Sara reads through several complaint reports, Sara then decides that her original intuition about Honda Civic is correct.

## 8.1.3 Retrospective Analysis

In this scenario, we use our system to examine the Toyota recall. The Toyota vehicle recall happened between September 2009 to February 2010 and had to do with defective brakes and accelerators. We are curious to see if there are any patterns, in terms of leading or lagging indicators in the complaint data. We set the time sliders to show 2009 and 2010 as seen in Figure 6.1 and use the heatmap widget to observe for patterns.

The first thing we noticed is that the engine, usually one of the highest occurring components in the complaint reports, no longer dominated the visualization. Instead, two components pop out: brakes and accelerator. A closer examination with the lens widget raised more questions. The heatmaps show that there are two outlier months where a huge amount of complaints were registered: February 2010 and March 2010, after the recall was announced. Perhaps the widely publicized event triggered a loss in consumer confidence, which in turn led to an over-reporting of problems. This is supported by the sharp drop-off after March 2010.

## 8.2 Evaluation

We conducted an evaluation to see how the visualization is perceived and how people perform analytical tasks. In order to create a realistic scenario, we leveraged the vehicle complaint dataset. The study is framed around the idea of analysing safety and reliability concerns. Our evaluation is based on how participants interpret the visualization and whether their decisions are derived based on what the visualization is showing them. We also look at the process participants go through to complete more open-ended tasks.

We have considered performance measures, in particular, against existing applications that allow people to search and browse NHTSA dataset. However, as the application interfaces are vastly different than ours, we did not believe such comparison would be fair. Also, the tasks would be severely constrained to be possible on both interfaces that they may not yield any meaningful results.

## 8.2.1 Methodology

We recruited 12 participants from the student population. All participants had some type of experience with touch interfaces such as tablets and smart phones. Six had some experiences with 3D interfaces, through games or CAD-like software. For experiences relating to the automotive domain, two participants currently own a vehicle, while seven had previously investigated safety issues in some way.

The study took place in a controlled lab environment. The visualization ran on a 60 inch display fitted with a PQLabs infrared sensor overlay capable of multitouch recognition. To avoid personal bias that may came from prior domain knowledge, known identifiers were removed and replaced with placeholders. For example the model "Civic" was replaced with "Model1." The dataset for the study itself includes the top four occurring manufacturers, and we used a time frame between 1997 and 2004. Two pilot studies, both with lab members, were conducted beforehand to ensure the study was appropriate, and allowed us to tweak usability issues. Our setup can be seen in Figure 8.1.

Each session was recorded on video, and touch interactions were logged by the system.

Figure 8.1: A study session running on a 60 inch display with touch sensor overlay.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000021_8583f3a7d9bf099adc293e4e2b532103fe2c347e98f99249ccf43dab5410dc54.png)

[PHOTOGRAPH]: The image depicts a person standing in front of a large display screen, interacting with a software interface that appears to be part of a technical or engineering analysis system. The screen shows a 3D model of a vehicle chassis, likely for structural or mechanical evaluation. The interface includes dropdown menus labeled “Component,” “Vehicle 1,” and “Vehicle 2,” suggesting comparative or modular analysis capabilities. A color-coded legend on the left indicates varying levels of stress, strain, or material properties (red to yellow gradient), which are mapped onto the 3D model. On the right side of the screen, there is a text box containing detailed technical notes or reports referencing specific vehicle models (e.g., “1997-01-23 MFR1 - MAKE2 - MODEL26 - 1997”) and associated issues such as steering control failures, paint defects, and diagnostic costs. The environment suggests an industrial or laboratory setting, with visible equipment and documentation in the background. The overall setup implies real-time visualization and data-driven decision-making in automotive engineering or quality assurance workflows.

Each participant was compensated with a $10 gift certificate for their effort. Our complete study procedure can be found in Appendix A.

After a brief tutorial on how to interpret the visualization and how to use the interface, participants were asked to perform three sets of tasks. The first set consists of warmup exercises aimed to help participants become familiar with the interactions (these are excluded from our analysis). Next came a set of focused tasks with specific answers, they are intended to indicate whether the 3D visualisation can be accurately perceived. For example, one question may be "Select the most complained about component in the year 1999." Finally, the third set of questions is subjective in nature and has openended answers. For these, we presented participants with a view of the data and asked them to describe what they see, mentioning any trends or patterns, and lastly make a decision based on a comparison of two vehicles. For example: "Between 1997 and 2000, which of the vehicles X and Y would you purchase and why? Assume these vehicles are similarly priced." All tasks were computer-based and pre-programmed into the system, the interface was reset automatically between tasks. After these tasks were completed, we conducted a semi-structured interview to solicit opinions from participants about their experiences.

Each study session took approximately one hour to complete, though there were no strict time constraints and participants were allowed to take as much time as they wanted on any task. The same tasks were used for all participants.

## 8.2.2 Data Collection

In addition to written observations, video data and system log data were collected during the sessions. We used the video recordings to review participant's answers, in particular for the interview portions to verify our observations. Although not in scope of our study, the videos can also provide valuable implications for design, as they can show where and why participants had problems interacting with the system, we leave this as part of our future work.

For the system logs, we tracked user input events that impact system states such as changes to selections and data filters. We also tracked widget usages, when they were used and their usage duration. The logs are used to reveal if there are any preferences and usage patterns.

## 8.2.3 Discussion

12 participants took part in the study, however one study session was excluded from data analysis. The reason for the elimination was due to insufficient language skills; this participant had severe difficulty understanding the instructions of the tasks, and provided confusing and contradictory statements during the interview portion.

In general, feedback of our visualization was favourable and most tasks were completed reasonably well, in the sense that the conclusions drawn by the participants were derived based on findings from using our system. There are a few exceptions: some participants did not correctly respond to the focus questions that asked them to identify outliers (3/11 and 1/11). This may partly be attributed to initial unfamiliarity with what the visualization is trying to show, as one participant (P5) revealed later that the first few answers were not based on the visualization, but rather on personal opinion about automotive vehicles. The other exception was the third task, which asked participants to identify which of the four manufacturers used in the study had the highest engine complaints. To complete the task, participants had to look at each manufacturer one-by-one, or carry out a series pairwise comparisons to find the maximum. We believe the complexity of having to memorize multiple states likely contributed to the incorrect answers, in total five participants chose the correct manufacturer.

The interpretations of co-occurrence relationships were also mixed. In these tasks, we asked the participants to identify the components that failed when component X failed. We expected the participants to select X and then identify the remaining entities in the visualization. However, we found that three participants had difficulties understanding the co-occurrence concept. We are unsure whether this is due to insufficient explanations at the start of the study, or the fact that the same colouring scheme is used for both occurrence co-occurrence caused the confusions. Somewhat unexpectedly, two participants noted that document widget also shows co-occurrences in textual form, and read the documents directly instead of using the 3D visualization.

Analysis of subjective tasks showed that participants generally had no problems in accomplishing what was asked. For the task regarding trend analysis, most attention was on the heatmap widgets. Five participants explicitly mentioned outlier months in particular vehicle components over the twelve months period that they found to be peculiar. three participants made note of possible seasonal trends, such as winter months usually had higher number of complaints. The remaining three participants did not observe any specific patterns or outliers.

For the comparison task of picking a reliable vehicle, the participants focused on the 3D visualization. Six participants made the choice based on preconceived notions of which components are more vital than others. For example, some chose solely based on which vehicle had a lower rate of engine failures. Four chose based on the sheer number of different components that failed. The remaining lone participant was not able to make a choice but was able to correctly interpret the visualization, mentioning each vehicle's problems and that neither one was desirable. One participant did not directly use the comparison function; rather each vehicle was examined one at a time.

In Figure 8.2, we present a summary of the interaction logs for the task of comparing two different types of vehicles. In this task participants were free to use any widget they want to investigate which of the two vehicles is more reliable. From the figure, we see that participants first remove irrelevant data using the filters, then they either interact with the lens widget or directly with the 3D scene to explore the visualization. The navigation actions were mostly executed in short bursts, followed by an idle period. This behaviour appears to correspond to finding interesting data and then spending time to asses his/her findings. We thought for most participants the lens widget would be used only after the 3D model is moved into a desired orientation, however this is not supported by the logs. The participant strategies seem to group in to three types: use of both the

Figure 8.2: Widget usage visualization for the task of comparing two vehicles.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000022_8de5c54a77e5bf9ece1662e48593dc1e141dd80c0dff856b05b2d752a291ab4e.png)

[Figure Type]: Data Visualization (Gantt-style timeline chart)

This figure is a horizontal bar chart representing temporal sequences of activity or state changes across 11 distinct entities labeled P1 through P11. Each horizontal bar corresponds to one entity (P1–P11), and the segments within each bar are color-coded to indicate different types of events or states occurring over time. The x-axis represents time (implied, though not explicitly labeled with units), and the y-axis lists the entities P1 to P11.

Legend categories (with corresponding colors):
- Time: teal/green
- Hierarchy: orange
- 3D Scene: blue
- Lens: pink
- Selection: lime green

Key observations:
- P3 exhibits the longest duration overall, with a large contiguous teal segment (“Time”) dominating its timeline, followed by orange (“Hierarchy”), blue (“3D Scene”), and small segments of lime green (“Selection”) and white (unlabeled/neutral state).
- P2 and P8 show sparse, intermittent pink (“Lens”) events distributed across their timelines.
- P4 and P5 have prominent orange (“Hierarchy”) segments early in their timelines.
- P6 and P7 contain multiple short pink (“Lens”) and blue (“3D Scene”) segments interspersed with white space.
- P10 and P11 show minimal activity compared to others; P10 has only two orange segments and two pink/blue segments near the end, while P11 begins with teal, then white, then orange, then blue and white segments.
- White spaces between colored segments likely represent periods of no recorded activity or neutral state.
- No numerical values, confidence intervals, or quantitative metrics are provided — the visualization is purely qualitative and comparative in terms of event type and relative timing/duration.

Primary trends:
- Entities vary significantly in total duration and event density.
- “Time” (teal) appears as a dominant continuous block only in P3.
- “Hierarchy” (orange) is frequently present but varies in length and position.
- “3D Scene” (blue) appears intermittently in most entities except P2 and P10.
- “Lens” (pink) is rare and mostly isolated in P2, P6, P7, P8, P9, P10.
- “Selection” (lime green) is very sparse, appearing only in P3, P8, and possibly P1 (faintly).

No mathematical operations, directional flows, or system architecture elements are depicted. This is a comparative timeline visualization used to analyze behavioral or operational patterns across multiple subjects over time.

3D scene and the lens widget for exploration (P3, 6, 8, 9, 10), only the lens widget (P2, 7), and only the 3D scene (P1, 4, 5, 11). Surprisingly, participants did not make use of the document during this task. Further investigation of the role of full-text details can play in decision-making using d-NPR is warranted.

## 8.2.4 Participant Feedback

Participants enjoyed using the 3D visualization along with the lens widget. Several participants made explicit comments with regards to the usage of a familiar form factor through the 3D model. "Nicer to look at a picture than a bunch of numbers." (P1), "everything is in detail, very interactive.[. . . ] The visual, is self-explanatory" (P8), "I can see clearly each part in the car, so I know what to choose" (P6), and "it is relatable, I've been in cars and I've had the opportunity to see some of the components." (P2). Using the lens widget for dynamic focusing of interesting data was voiced by several participants: "kind of cool, being able to dissect with it." (P1) and "You can zoom in to the parts that you cannot really understand, for example the transmission." (P7).

Interaction with the heatmap had the most negative reactions. Four participants thought the heatmap provided too much detail, they argued that an ordinary consumer would not care for trend details, they would only care about the overall verdict of whether a component is reliable or not. In particular, P11 suggested using a pie-chart or a barchart for each component in comparison view rather than using a heatmap. The design implication here may be to provide different levels of granularity that can be dynamically adjusted. The lack of labelling on the heatmap was raised by three others, as it made it more difficult to identify individual months. Also the additional colour encoding that is applied to the border of each cell in comparison mode made it more difficult to distinguish the different severity levels.

Overall, we observed several interaction issues. A few participants tried to use the lens' depth function to access occluded objects, however we noted that there were difficulties making fine adjustments, especially if the objects are close to each other. Problems interacting with the touch surface was a general concern voiced during the study, in particular we observed problems with selection/deselection and manipulation of the filter widgets. The touch issues are exemplified in Figure 8.2, note the time duration spent on the filters, also note the rapid succession of selection actions which may indicate problems with our multitouch heuristics. Despite these problems, participants seem to enjoy using the visualization: "even though there are some interaction problems, it just looks really good " (P10).

During the interview session, we asked the participants what they would do to improve the system, there are four ideas relating to visualizations that emerged from the study sessions:

- Non-consecutive years: Allow non-contiguous selection. For example select the years 2000 and 2002. Several participant also mentioned it would be nice to make yearto-year comparisons for each entity without leveraging the heatmap.
- Semantic zoom for the document widget: Several participant noted that the text on the document widget felt overwhelming, and would be better to present a brief summary before diving into the full text.
- Provide entity summary: The system only shows the name of the entity, there are a few participants that mentioned it would be nice to add a brief description to what the entity is and its function.
- Regional select: Provide a shortcut to select all entities under the lens.

## 8.2.5 Summary

Our study sessions showed that in general people were able to interpret the visualization correctly. However for complicated situations where the analysis require multiple steps, results tend to vary. In cases like this, a different design approach such as supporting history or breadcrumb trails may be useful. In the open-ended tasks, we observed that participants were able to use the visualization and various interaction widgets to help guide their analysis.

The 3D visualization itself was intuitive. There are times where we did not sufficiently explain the interface but participants were able to correctly infer the correct interpretation. For example P1 was able to tell which entities had higher rate of complaints in comparison mode even though we failed to mention the encoding scheme during demo. The semantic relations of occurrence and co-occurrence were harder to understand, which came as a surprise as we did not encounter comprehension issues in our pilot studies, perhaps a more hands-on tutorial would have helped.

Overall, the receptions of using the visualization were positive; other than the comments above, "cool", "relatable", and "that was really neat" were heard through out the study sessions. However, as our study is by large exploratory and qualitative in nature, a more thorough study that involves more complex scenarios and performance metrics may further validate the strength of our visualization approach.

## Chapter 9

## Conclusion and Future Work

Visualization systems help us summarize and explore the ever expanding amount of information we live with today. In this work we address a particular problem domain of trying to make sense of a large quantity of similar text documents. Unlike traditional InfoVis systems that rely on abstract representations, we explore different ways to encode underlying semantics on 3D forms that are familiar to viewers.

In this chapter we summarize our results, the limitations of our application, and discuss avenues for future work.

## 9.1 Contributions

Our main contribution in this work is an integrated approach for performing text analytics for documents that contain both spatial and non-spatial data. We extract physical entities from text documents and encode the abstract semantics onto 3D models that correspond to these entities as stylistic graphical effects, thus reconstructing the subject matter in a way that is familiar to the viewers. We call this approach descriptive non-photorealistic rendering.

Our second contribution is an user evaluation of our approach on a real world dataset of vehicle complaint reports. We gauged how well participants can interpret the 3D visualization and if it can be used to facilitate analytical tasks. Study results were favourable, showing that in general participants can accurately interpret the visualization and use it as a decision making aid.

## 9.2 Limitations

In this thesis, we presented a working prototype showcasing descriptive non-photorealistic rendering techniques. However, there are still some challenges and limitations. The limitations of our prototype fall primarily into two categories: language processing and graphical representation. In this section we will discuss what they are and possible solutions.

From a language perspective, our system of parsing text is quite simplistic as we are only taking into account word frequencies. Casual relations are inferred with cooccurring entities, however a more precise method would use grammatical structures to infer relations. While we have made early attempt at extracting dependency relations, it did not yield fruitful results due to many grammatically incorrect sentences in the document text, however a different text corpus may benefit from this approach. We also only looked at nouns, it may be interesting to look at verbs and adjectives as well.

In terms of graphical representations, occlusion still presents an issue, especially in densely packed areas. These areas make interactions difficult. While the heatmaps provide an easy alternative for entity selection, it does not solve perceptual difficulties in trying to uniquely identify an object in the visualization. Zooming into the scene, or changing the lens' depth only partially solves the problem as both methods require very fine adjustments from the viewer. Alternative selection approaches, such as selecting by strength levels or physical sizes, may help. Alternative graphical techniques such as exploded views would be able to push objects away from each other, avoiding occlusion in the first place but at a possible risk of distorting the overall context.

## 9.3 Future Work

While we have explored different mappings in terms of language and graphics, there is another aspect that we have left unexplored. The social aspect of computing is a prominent topic today and worthwhile for further investigation. How one would go about annotating, sharing and searching for other people's findings are tasks that go beyond individual analysis that can help help the entire community.

As hinted in the limitations section, more robust language processing would be very desirable. In particular, it would be interesting to look at sentiment analysis. The capability to quantify positive or negative connotations would be beneficial in understanding how people perceive certain physical objects.

Figure 9.1: Possible usage for other domains: quality control for musical instruments and building maintenance.

![Image](outputs-with-images/std-pdf--Qwen3.5-9B-UD-Q4_K_XL/Chang2013_artifacts/image_000023_9e7769a7a6902ba50680d80040aaffc30061551c5ed79f76d7d6ec8b4e99d4c7.png)

[Figure Type]: Illustration of two 3D models — a trumpet and the Sydney Opera House — rendered with semi-transparent, color-coded internal structures to highlight specific components.

Detailed explanation:

The image displays two distinct 3D computer-generated models side by side against a white background.

Left model: A trumpet, shown in an isometric view. The body of the instrument is rendered in a uniform beige/tan color. Three vertical cylindrical sections — likely representing valves or valve casings — are highlighted in translucent red, allowing visibility of their internal structure or position within the instrument’s body. These red-highlighted parts appear to be the piston valves, which are critical for changing pitch on the trumpet. The bell, tubing, and other mechanical parts (such as slides and tuning slides) are visible but not color-coded, suggesting they are reference structures.

Right model: A 3D wireframe and surface-rendered model of the Sydney Opera House. The iconic shell-like roof structures are depicted with varying levels of transparency and color coding. Some shells are rendered in solid dark red, others in semi-transparent orange-brown, and some in gray wireframe. This suggests a focus on structural segmentation — possibly highlighting different load-bearing elements, acoustic chambers, or construction phases. The base of the building is shown as a detailed wireframe outline, including podium levels, walkways, and surrounding infrastructure, indicating architectural or engineering analysis rather than purely aesthetic representation.

Technical relevance:

This figure appears to originate from a technical or scientific document focused on structural analysis, acoustic modeling, or digital heritage preservation. The use of selective coloring and transparency implies that the authors are isolating specific subsystems for study — for example, how valve mechanisms affect airflow in the trumpet, or how shell geometry influences sound propagation or structural integrity in the Opera House. The juxtaposition may suggest a thematic link between musical acoustics and architectural acoustics, or simply serve as comparative examples of complex systems analyzed via 3D visualization techniques.

Key takeaways:

- The trumpet model emphasizes valve components (red), suggesting functional or mechanical analysis.
- The Sydney Opera House model uses color-coded shells to differentiate structural or functional zones, implying architectural or acoustic decomposition.
- Both models utilize semi-transparency and selective coloring to reveal internal or hidden features, typical in engineering, physics, or architectural simulation contexts.
- No text, labels, legends, or axes are present; therefore, interpretation relies entirely on visual form and conventional symbolic representation in technical illustration.

[Figure Type]: Illustration of two 3D models — a trumpet and the Sydney Opera House — rendered with semi-transparent, color-coded internal structures to highlight specific components.

Detailed explanation:

The image displays two distinct 3D computer-generated models side by side against a white background.

Left model: A trumpet, shown in an isometric view. The body of the instrument is rendered in a uniform beige/tan color. Three vertical cylindrical sections — likely representing valves or valve casings — are highlighted in translucent red, allowing visibility of their internal structure or position within the instrument’s body. These red-highlighted parts appear to be the piston valves, which are critical for changing pitch on the trumpet. The bell, tubing, and other mechanical parts (such as slides and tuning slides) are visible but not color-coded, suggesting they are reference structures.

Right model: A 3D wireframe and surface-rendered model of the Sydney Opera House. The iconic shell-like roof structures are depicted with varying levels of transparency and color coding. Some shells are rendered in solid dark red, others in semi-transparent orange-brown, and some in gray wireframe. This suggests a focus on structural segmentation — possibly highlighting different load-bearing elements, acoustic chambers, or construction phases. The base of the building is shown as a detailed wireframe outline, including podium levels, walkways, and surrounding infrastructure, indicating architectural or engineering analysis rather than purely aesthetic representation.

Technical relevance:

This figure appears to originate from a technical or scientific document focused on structural analysis, acoustic modeling, or digital heritage preservation. The use of selective coloring and transparency implies that the authors are isolating specific subsystems for study — for example, how valve mechanisms affect airflow in the trumpet, or how shell geometry influences sound propagation or structural integrity in the Opera House. The juxtaposition may suggest a thematic link between musical acoustics and architectural acoustics, or simply serve as comparative examples of complex systems analyzed via 3D visualization techniques.

Key takeaways:

- The trumpet model emphasizes valve components (red), suggesting functional or mechanical analysis.
- The Sydney Opera House model uses color-coded shells to differentiate structural or functional zones, implying architectural or acoustic decomposition.
- Both models utilize semi-transparency and selective coloring to reveal internal or hidden features, typical in engineering, physics, or architectural simulation contexts.
- No text, labels, legends, or axes are present; therefore, interpretation relies entirely on visual form and conventional symbolic representation in technical illustration.

Different graphic techniques such as exploded views, cutaway views, and using textures may be interesting to explore. We also want to examine the application of applying our approach to 2D images of physical objects instead of full 3D scenes.

Ambient settings is another possible area for future work, one can imagine using camera-planning algorithms to conduct a virtual tour of the entities while not receiving input interactions. This tour could be used to raise awareness of particular features and highlight trends. The tour could be interrupted when a person starts interacting with the display.

Lastly, while in this thesis we have primarily looked at the vehicle domain, our visualization approach is generalizable to other problems. Other analytical tasks that relates text to physical productions may benefit from our approach. For example see Figure 9.1, where we show possible extensions to look at quality control reports of a product such as a musical instrument, and building maintenance records.

## Bibliography

- [1] Tagul - gorgeous tag clouds. http://tagul.com/, Oct 2012.
- [2] Kamran Ali, Knut Hartmann, and Thomas Strothotte. Label layout for interactive 3D illustrations. Journal of the Winter School of Computer Graphics, 13(1):1-8, Jan/Feb 2005.
- [3] Jean-Paul Balabanian, Ivan Viola, and Eduard Gr¨oller. Interactive illustrative visualization of hierarchical volume data. In Proc. of Graphics Interface, pages 137-144. Canadian Information Processing Society, 2010.
- [4] L. Bartram and M.C. Stone. Whisper, don't scream: Grids and transparency. IEEE Trans. on Visualization and Computer Graphics, 17(10):1444-1458, Oct 2011.
- [5] Louis Bavoil and Kevin Myers. Order independent transparency with dual depth peeling. Technical report, NVIDIA, 2008.
- [6] Jacques Bertin. Semiology of Graphics: Diagrams, Networks, Maps. University of Wisconsin Press, 1983.
- [7] Enrico Bertini, Maurizio Rigamonti, and Denis Lalanne. Extended Excentric Labeling. Computer Graphics Forum, 28(3):927-934, 2009.
- [8] Eric A. Bier, Maureen C. Stone, Ken Pier, William Buxton, and Tony D. DeRose. Toolglass and Magic Lenses: The see-through interface. In Proc. of SIGGRAPH, Annual Conference Series, pages 73-80. ACM, 1993.
- [9] Richard Boulton. Snowball. http://snowball.tartarus.org, Oct 2012.
- [10] Stefan Bruckner, Veronika ˇSolteszova, Eduard Groller, Jiˇr´ı Hlad˚uvka, Katja Buhler, Jai Y. Yu, and Barry J. Dickson. BrainGazer - Visual queries for neurobiology

research. IEEE Trans. on Visualization and Computer Graphics, 15(6):1497-1504, Nov 2009.

- [11] Stuart K. Card, Jock D. Mackinlay, and Ben Shneiderman, editors. Readings in Information Visualization: Using Vision to Think. Morgan Kaufmann Publishers Inc., San Francisco, CA, USA, 1999.
- [12] M.S.T. Carpendale. Considering visual variables as a basis for information visualisation. Technical Report 2001-693-16, Department of Computer Science, University of Calgary, Calgary, AB, Canada, 2003.
- [13] Johnson Chuang, Daniel Weiskopf, and Torsten M¨ oller. Hue-preserving color blending. IEEE Trans. on Visualization and Computer Graphics, 15(6):1275-1282, 2009.
- [14] Christopher Collins, Sheelagh Carpendale, and Gerald Penn. Docuburst: Visualizing document content using language structure. Computer Graphics Forum (Proc. of the Eurographics/IEEE-VGTC Symp. on Visualization (EuroVis)), 28(3):1039-1046, 2009.
- [15] Bob Coyne and Richard Sproat. Wordseye: An automatic text-to-scene conversion system. In Proc. of SIGGRAPH, Annual Conference Series, pages 487-496, 2001.
- [16] Helmut Doleisch, Martin Gasser, and Helwig Hauser. Interactive feature specification for focus+context visualization of complex simulation data. In Proc. of the Joint Eurographics/IEEE VGTC Symposium on Visualization (EuroVis), 2003.
- [17] Edmunds. New cars, used cars, car reviews and pricing. http://edmunds.com, Oct 2012.
- [18] Jean-Daniel Fekete and Catherine Plaisant. Excentric Labeling: Dynamic neighborhood labeling for data visualization. In Proc. of the SIGCHI Conf. on Human Factors in Computing Systems (CHI), pages 512-519. ACM, 1999.
- [19] M. Fink, J.-H. Haunert, A. Schulz, J. Spoerhase, and A. Wolff. Algorithms for labeling focus regions. IEEE Trans. on Visualization and Computer Graphics, 18(12):2583-2592, Dec 2012.

- [20] Bert Freudenberg, Maic Masuch, and Thomas Strothotte. Real-time halftoning: A primitive for non-photorealistic shading. In Proc. of the 13th Eurographics Workshop on Rendering, pages 227-232. Eurographics Association, 2002.
- [21] R. C. Gonzalez and R. E. Woods. Digital Image Processing. 2002.
- [22] Amy Gooch, Bruce Gooch, Peter Shirley, and Elaine Cohen. A non-photorealistic lighting model for automatic technical illustration. In Proc. of SIGGRAPH, Annual Conference Series, pages 447-452. ACM, 1998.
- [23] Bruce Gooch and Amy Gooch. Non-Photorealistic Rendering. AK Peters Ltd, Natick, USA, Jul 2001.
- [24] Helwig Hauser. Toward new grounds in visualization. ACM SIGGRAPH Computer Graphics, 39:5-8, May 2005.
- [25] Helwig Hauser. Generalizing focus+context visualization. In Georges-Pierre Bonneau, Thomas Ertl, and Gregory Nielson, editors, Scientific Visualization: The Visual Extraction of Knowledge from Data, Mathematics and Visualization, pages 305-327. Springer, 2006.
- [26] Helwig Hauser, Daniel Weiskopf, Kwan-Liu Ma, Jarke J. van Wijk, and Robert Kosara. SciVis, InfoVis-bridging the community divide?! In IEEE Visualization Conf. Compendium, pages 52-55, 2006.
- [27] Pedro Hermosilla and Pere-Pau V´azquez. Single Pass GPU Stylized Edges, pages 47-54. DJ Editores, C.A., 2009.
- [28] Uta Hinrichs and Sheelagh Carpendale. Gestures in the wild: Studying multi-touch gesture sequences on interactive tabletop exhibits. In Proc. of the SIGCHI Conf. on Human Factors in Computing Systems (CHI), pages 3023-3032. ACM, 2011.
- [29] Adam Lake, Carl Marshall, Mark Harris, and Marc Blackstein. Stylized rendering techniques for scalable real-time 3D animation. In Proc. of the 1st Int. Symp. on Non-photorealistic Animation and Rendering (NPAR), pages 13-20. ACM, 2000.
- [30] M. Masuch and T. Strothotte. Visualising ancient architecture using animated line drawings. In Proc. of the IEEE Conf. on Information Visualization, pages 261-266, Jul 1998.

- [31] Houman Meshkin. Sort-independent alpha blending. Perpetual Entertainment, GDC Session, Mar 2007.
- [32] George A. Miller, Christiane Fellbaum, Randee Tengi, Susanne Wolff, Pamela Wakefield, Helen Langone, and Benjamin Haskell. WordNet: A lexical database for the English language, Mar 2007.
- [33] Kevin Myers and Louis Bavoil. Stencil routed A-buffer. In Proc. of ACM SIGGRAPH Sketches, 2007.
- [34] Petra Neumann, Tobias Isenberg, and Sheelagh Carpendale. NPR Lenses: Interactive tools for non-photorealistic line drawings. In Proc. of the Int. Symp. on Smart Graphics, pages 10-22, Berlin, Heidelberg, 2007. Springer-Verlag.
- [35] U.S. Department of Transportation. Safercar - National Highway Traffic Safety Administration. http://www.safercar.gov, Oct 2012.
- [36] Ola ˚Akerberg, Hans Svensson, Bastian Schulz, and Pierre Nugues. CarSim: An automatic 3D text-to-scene conversion system applied to road accident reports. In Proc. of the Conf. of the European Chapter of the Association for Computational Linguistics, pages 191-194, 2003.
- [37] Ramesh Raskar. Hardware support for non-photorealistic rendering. In Proc. of the ACM SIGGRAPH/Eurographics Workshop on Graphics Hardware, pages 41-47, 2001.
- [38] Consumer Reports. Consumer reports online. http://consumerreports.org, Oct 2012.
- [39] Christian Rohrdantz, Daniela Oelke, Milo˘s Krstaji´c, and Fabian Fischer. Real-time visualization of streaming text data: Tasks and challenges. In Proc. of the IEEE Workshop on Interactive Visual Text Analytics for Decision Making, VisWeek, 2011.
- [40] Michael P. Salisbury, Sean E. Anderson, Ronen Barzel, and David H. Salesin. Interactive pen-and-ink illustration. In Proc. of SIGGRAPH, Annual Conference Series, pages 101-108. ACM, 1994.

- [41] Manojit Sarkar and Marc H. Brown. Graphical fisheye views of graphs. In Proc. of the SIGCHI Conf. on Human Factors in Computing Systems (CHI), pages 83-91. ACM, 1992.
- [42] Michael Sedlmair, Kerstin Ruhland, Fabian Hennecke, Andreas Butz, Susan Bioletti, and Carol O'Sullivan. Towards the big picture: Enriching 3D models with information visualisation and vice versa. In Proc. of Smart Graphics, pages 27-39, 2009.
- [43] Dor´ee Duncan Seligmann and Steven Feiner. Automated generation of intent-based 3D illustrations. In Computer Graphics, pages 123-132, New York, NY, USA, 1991. ACM.
- [44] Ben Shneiderman. The eyes have it: A task by data type taxonomy for information visualizations. In Proc. of the IEEE Symp. on Visual Languages, pages 336-343. IEEE Press, 1996.
- [45] Ben Shneiderman. Why not make interfaces better than 3D reality? IEEE Computer Graphics and Applications, 23:12-15, 2003.
- [46] Henry Sonnet, Sheelagh Carpendale, and Thomas Strothotte. Integrating expanding annotations with a 3D explosion probe. In Proc. of the Conf. on Advanced Visual Interfaces, pages 63-70, 2004.
- [47] T. Strothotte, M. Masuch, and T. Isenberg. Visualizing knowledge about virtual reconstructions of ancient architecture. In Proc. of Computer Graphics International, pages 36-43, 1999.
- [48] Christian Tietjen, Tobias Isenberg, and Bernhard Preim. Combining silhouettes, surface, and volume rendering for surgery education and planning. In Proc. of the Eurographics/IEEE-VGTC Symp. on Visualization (EuroVis), pages 303-310, 2005.
- [49] John Viega, Matthew J. Conway, George Williams, and Randy Pausch. 3D Magic Lenses. In Proc. of the ACM Symp. on User Interfaces and Technology (UIST), pages 51-58. ACM, 1996.
- [50] Fernanda B. Vi´egas, Martin Wattenberg, and Jonathan Feinberg. Participatory visualization with Wordle. IEEE Trans. on Visualization and Computer Graphics

(Proc. of the IEEE Conf. on Information Visualization), 15(6):1137-1144, Nov/Dec 2009.

- [51] Ivan Viola, Armin Kanitsar, and Meister Eduard Groller. Importance-driven volume rendering. In Proc. of the IEEE Conf. on Visualization, pages 139-146. IEEE Computer Society, 2004.
- [52] Daniel Vogel and Ravin Balakrishnan. Interactive public ambient displays: Transitioning from implicit to explicit, public to personal, interaction with multiple users. In Proc. of the 17th Annual ACM Sypm. on User Interface Software and Technology (UIST), pages 137-146. ACM, 2004.
- [53] Colin Ware. Information Visualization: Perception for Design. Morgan Kaufmann, 2nd edition, 2004.
- [54] Martin Wattenberg and Fernanda B. Vi´egas. The word tree, an interactive visual concordance. IEEE Trans. on Visualization and Computer Graphics, 14(6):1221-1228, Nov 2008.
- [55] Daniel Wigdor and Dennis Wixon. Brave NUI World: Designing Natural User Interfaces for Touch and Gesture. Morgan Kaufmann, 2011.
- [56] Wesley Willett, Jeffrey Heer, and Maneesh Agrawala. Scented Widgets: Improving navigation cues with embedded visualizations. IEEE Trans. on Visualization and Computer Graphics, 13:1129-1136, 2007.
- [57] Jacob O. Wobbrock, Meredith Ringel Morris, and Andrew D. Wilson. User-defined gestures for surface computing. In Proc. of the SIGCHI Conf. on Human Factors in Computing Systems (CHI), pages 1083-1092. ACM, 2009.
- [58] Jie Xu and Craig S. Kaplan. Calligraphic packing. In Proc. of Graphics Interface (GI), pages 43-50. ACM, 2007.
- [59] Jason C. Yang, Justin Hensley, Holger Gr¨un, and Nicolas Thibieroz. Real-time concurrent linked list construction on the GPU. Computer Graphics Forum, 29(4):1297-1304, 2010.

## Appendix A

## Study Procedure

Research Ethics Board #11-110

The study will consist of objective, subjective and a short interview session. At first we will introduce the study and collect participant demographics, and then we will train participants about the features of the prototype. Participants will be encouraged to go through the warm up tasks to get familiar with the visualization and interactions. Participants will then to go through the objective, subjective rounds. We will videotape the study session to record participant actions for later analysis. Finally we will ask participants several interview questions to solicit their experiences using our prototype. Introduction

- Collect consent forms and distribute gift-cards
- Explain the purpose of the study is to gauge how well the visualization an be interpreted and how it can be used to support decision making tasks
- Explain that the study procedure consists of computer based tasks and a semistructured interview
- Explain the NHTSA dataset
- Remind participants that they are not being judged based on computer skills, and that withdraw does not impact compensation

Demographic Questions

- Do you drive?
- Do you own a vehicle?
- Have you ever looked into automobile safety issues?
- Have you ever purchased a car (for yourself or someone else)?

- Have you ever used touch-screen interface? If so, which ones?
- Do you play 3D video games or otherwise use 3D graphical interfaces regularly?

Demo the system to the participants, prompt participants to ask any questions during the demo.

- Explain the visual encoding and 3D environment
- Explain occurrence and co-occurrence relations
- Demo the filter widgets (time filter and hierarchy filter)
- Demo lens, heatmap and document widgets.
- Explain how comparison mode works

Warm up tasks, these are designed for the participants to become familiar with the visualization and the system interactions.

- Select years 2000 and 2001 on the year slider.
- Select at least two components on the 3D vehicle model.
- Select a vehicle component using the lens' heatmap.
- Use the comparison function to compare two different vehicle manufacturers, then select a vehicle component from the 3D vehicle model.

Objective tasks, these tasks have specific requirements and answers, these tasks are used to gauge the accuracy of participants perception of the 3D visualization.

- Select the component with the highest rate of complaint overall in the year 1999.
- Select the component with the highest rate of complaint in July and August, from 2000 to 2001.
- Which manufacturer has the highest number of engine complaints in 1998, select this manufacturer from the manufacturer drop down
- Tell us, verbally, what other components in the vehicle are associated with complaints about windshield and wheel? Do not change the time or the hierarchy filters.
- Find a complaint that is associated with both engine and wheel components. Read it out when you find it. You can use whatever widgets you want to accomplish this task.

Subjective tasks, these tasks are open-ended. There are used to see if, and how participants use the visualization to solve analytical problems.

- Which manufacturer had the least complaints in January between 1997 and 1998? What are these complaints about?
- Using the lens and the heatmap widgets, observe for any trends, patterns or outliers in the year 1997, tell us about your findings.
- Between 1997 and 2000, which of the following Make would you consider to purchase and why? MRF1:MAKE1 or MRF2:MAKE3? Assume they are similarly priced.

Interview questions, conducted during a semi-structured interview. These questions are designed to solicit subject feedback about the visualization and design improvements.

- Do you find the 3D visualization intuitive and easy to read? Why or why not?
- Do you think the visualization is useful for showing the vital safety issues?
- What do you think of the lens widget? What do you like or not like about it?
- Do you understand the heatmap? Do you find it intuitive and do you believe it is easy to spot trends and outliers?
- Which feature of the application do you most enjoy using? Which features do you find the last useful for looking at reliability issues?
- Did you encounter any issues using any of the widgets?
- Prompt about possible usability issues and improvements.
- Do you have any other suggestions or feedback about the application?

Thank the participant for coming, remind participant of right to withdraw from the study.