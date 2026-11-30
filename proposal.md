# Project Proposal: The Attention Economy of X

## Research Question
How are political engagement and hostility-related language associated on X, and how do these patterns differ between Democratic and Republican state legislators?

## Motivation
X (formerly Twitter) has undergone significant changes in its approach to content moderation, free speech, and user engagement. I wanted to investigate how political communication relates to attention on the platform, focusing on whether hostility-related language is associated with higher engagement and whether these patterns differ across political parties.

## Data
My project will use the Digitally Accountable Public Representation (DAPR) database, available through Harvard Dataverse. The database contains weekly social media activity and metadata for U.S. public officials.

I will focus on state legislators, primarily using X data from May through December 2024. Earlier data from 2020–2023 will be collected and used for contexual research and potential findings. 
 variables :
- Legislator names and political affiliation
- Average likes and retweets per post
- Weekly engagement measurements
- TF-IDF vocabulary scores
- Frequency of hostility-related vocabulary

## Methods
I will use Python to organize and analyze the weekly data, matching legislator records with political affiliation through unique account identifiers. I will compare engagement using median weekly average likes and retweets at the legislator level.

To examine political language, I will develop an exploratory dictionary of terms associated with personal attacks, political demonization, and group-based hostility. Using TF-IDF vocabulary features, I will calculate the percentage of observed weeks in which these terms appear for each legislator. I will then compare these patterns across parties and rank individual legislators by frequency.

## Expected Outputs
My project will use visualizations and descriptive stats to explore patterns in political engagement and hostility-related language on X. I will compare engagement across political parties, examine differences in language patterns among individual legislators, and investigate whether these characteristics appear to be associated. I want my final visualizations to help communicate the patterns identified in the data and provide a basis for interpreting the relationship between political communication and attention on the platform.

## Limitations
My project will examine associations rather than establish causation. The hostility measure is based on selected vocabulary rather than a validated toxicity classifier, meaning it cannot account for context or intent. The weekly aggregated data also prevents direct comparisons between the language and engagement of individual posts. DAPR began using sampled X posts in May 2024 rather than collecting a full census, which limits the ability to extrapolate broader themes. The dataset also does not include view counts, so interaction per view rates cannot be calculated.

## Ethics
My project will use publicly available research data from DAPR and focus on public officials' professional communication. I will avoid exposing private information and distinguish between the presence of selected vocabulary and verified toxic communication. Results will be presented with appropriate context and methodological limitations.