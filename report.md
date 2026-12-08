# The Attention Economy of X
**Author:** Michael Benner

## Abstract

This project examines the relationship between political engagement and hostility-related language among Democratic and Republican state legislators on X (formerly Twitter). Using the Digitally Accountable Public Representation (DAPR) database from Harvard Dataverse, I analyzed weekly social media activity, engagement measurements, and TF-IDF vocabulary features associated with public officials. Python was used to collect, clean, organize, and analyze the data. Engagement was measured through average likes and retweets, while hostility-related language was examined using an exploratory dictionary of selected terms organized into three categories: personal attacks, political demonization, and group-based hostility. The results reveal substantial variation among individual legislators in both engagement and hostility-related vocabulary. Rather than establishing a causal relationship, this project provides a descriptive examination of political communication and attention on X.

## 1. Introduction

Social media has become an important platform for political communication, allowing elected officials to communicate directly with constituents, respond to political developments, and participate in public debate. X is particularly relevant because its engagement-driven environment makes interactions such as likes and retweets highly visible.

This project investigates how political engagement and hostility-related language are distributed among Democratic and Republican state legislators on X. Specifically, I examine whether legislators with more frequent hostility-related vocabulary also demonstrate different engagement patterns and whether these characteristics vary across political parties.

**Research Question:** How are political engagement and hostility-related language associated on X, and how do these patterns differ between Democratic and Republican state legislators?

## 2. Data Sources

The primary data source was the Digitally Accountable Public Representation (DAPR) database, available through Harvard Dataverse.

Two components of the database were used:

- **Public Officials Metadata (`official_data.tab`):** Provided legislators' names, political affiliations, states, office information, and unique official identifiers.
- **Weekly X Archives (`X_week_XX_YYYY.zip`):** Provided weekly aggregated social media activity, including post counts, average likes, average retweets, replies, quotes, and TF-IDF vocabulary features.

The analysis focused on U.S. state legislators. Historical archives from 2020–2023 were collected for exploratory analysis and data preparation. The primary visualizations use weekly X data from May through December 2024.

## 3. Data Collection and Preparation

Python was used to retrieve and organize the DAPR database through the Harvard Dataverse API. The API allowed me to identify available weekly archives and download the corresponding files programmatically.

Public official metadata was filtered to identify state legislators serving in upper and lower legislative chambers. Unique official identifiers were then used to match legislators with their corresponding weekly X activity.

Several scripts were developed to automate data collection and preparation:

- `list_dapr_files.py` identified available files and archive information through the Dataverse API.
- `download_official_data.py` retrieved the public officials metadata.
- `download_state_legislators.py` filtered state legislators and collected matching weekly X records.
- `aggregate_official_weeks.py` combined associated account records into individual legislator-week observations.
- `validate_cleaned_dataset.py` checked for duplicate records, missing engagement measurements, and differences in yearly and political party representation.

Some legislators had multiple associated accounts. These records were combined into a single legislator-week observation. Engagement measurements were calculated using weighted averages based on the number of posts associated with each account.

Political affiliations were standardized to support comparisons between Democratic and Republican legislators. Other political affiliations were retained in a separate category.

## 4. Methodology

### Engagement Analysis

Political engagement was examined using average likes and retweets per post. Weekly engagement measurements were summarized at the individual legislator level using median values.

Medians were used to reduce the influence of unusually high-engagement observations and provide a more representative comparison between individual accounts.

The analysis compared engagement distributions across Democratic and Republican legislators and examined differences among individual politicians.

### Hostility-Related Language Analysis

To investigate political language, I developed an exploratory dictionary of vocabulary associated with hostility. The terms were organized into three categories:

1. **Personal Attacks:** Language involving direct insults or attacks against individuals.
2. **Political Demonization:** Language portraying political opponents as dangerous, illegitimate, or threatening.
3. **Group-Based Hostility:** Language associated with prejudice, discrimination, or hostility toward particular groups.

Examples of selected terms included "idiot," "liar," and "coward"; "traitor," "fascist," and "dictator"; and "racist," "bigot," and "hateful."

The selected terms were matched against the TF-IDF vocabulary features provided by DAPR. Their scores were combined to identify weekly hostility-related vocabulary signals.

A week was classified as containing a hostility-related language signal when at least one selected term had a positive TF-IDF score. For each legislator, I calculated the percentage of observed weeks containing at least one of these signals.

This measure was then compared with legislators' median engagement measurements to explore potential associations between language and engagement.

### AI-Assisted Analysis

ChatGPT was used as a collaborative research and programming tool to help develop the exploratory vocabulary dictionary, organize terms into categories, refine Python code, troubleshoot data processing, and develop visualizations.

The analysis remained human-directed. AI was not used to classify individual posts as toxic or generate the underlying engagement measurements. The resulting language measure should be interpreted as the frequency of selected hostility-related vocabulary, not as a definitive toxicity score.

## 5. Results and Visualizations

The final analysis produced visualizations examining engagement and hostility-related language at both the political party and individual legislator levels.

### Political Engagement per Legislator

The party engagement comparison examines median likes and retweets among Democratic and Republican legislators.

The results demonstrate substantial variation in engagement across individual accounts. Both parties include legislators with relatively high engagement, suggesting that political attention is not distributed uniformly within either group.

### Legislators with the Most Frequent Hostility-Related Language

The hostility rankings identify the 25 Democratic and 25 Republican legislators with the highest frequency of selected hostility-related vocabulary.

This comparison highlights differences among individual politicians and demonstrates that both political parties contain legislators whose weekly vocabulary patterns frequently include the selected terms.

### Engagement and Hostility

Additional exploratory visualizations examine engagement across hostility-related language measurements and categories.

These comparisons provide a way to investigate whether legislators with more frequent hostility-related vocabulary also demonstrate different engagement patterns. However, the aggregated nature of the data prevents establishing whether specific language directly generates engagement.

## 6. Discussion

The results suggest that political engagement and hostility-related vocabulary vary considerably among individual state legislators. Neither political party can be characterized by a uniform level of engagement or hostility-related language.

One important observation is the distinction between political affiliation and individual communication patterns. Although party comparisons provide useful context, substantial differences remain between individual legislators within each party.

The project also demonstrates the value of examining political communication through aggregated social media data. Rather than focusing exclusively on individual viral posts, weekly observations allow broader comparisons of account activity and vocabulary patterns.

However, the findings should be interpreted as exploratory. The presence of hostility-related vocabulary does not necessarily indicate that a politician intended to attack another individual or group. Likewise, the analysis does not establish that hostility produces greater engagement.

## 7. Limitations

Several limitations affect the interpretation of these results.

First, the hostility-related measure relies on a manually developed dictionary rather than a validated toxicity classification model. Individual terms can have different meanings depending on context, sarcasm, quotation, and political discussion. Consequently, the measure cannot reliably distinguish hostile statements from neutral or contextual uses of the same vocabulary.

Second, the DAPR data is aggregated weekly rather than organized as a complete collection of individual posts. This limits the ability to establish direct relationships between specific language and engagement on individual posts.

Third, view and impression counts were unavailable. As a result, engagement could only be examined through available interaction measurements rather than engagement rates relative to total exposure.

Historical data validation also identified inconsistencies between reported post counts and listed post identifiers in portions of the 2020–2023 archives. These inconsistencies made historical weighted engagement calculations less reliable, so the final visualizations relied on the available 2024 data.

Finally, DAPR changed its X collection methodology in May 2024, moving from a full census to sampled posts. Therefore, the 2024 results represent patterns within the available sample rather than a complete representation of all political activity on X.

## 8. Conclusion

This project examined the relationship between political engagement and hostility-related language among Democratic and Republican state legislators on X. Using the DAPR database, Python data-processing scripts, and exploratory TF-IDF vocabulary analysis, I developed a method for comparing weekly engagement and hostility-related language patterns across political parties and individual politicians.

The results demonstrate that both engagement and hostility-related vocabulary vary considerably among individual legislators. Neither party represents a uniform pattern of political communication, and the available evidence does not establish that hostility causes increased engagement.

An important takeaway from this research is that large-scale social media analysis can provide useful insight into political communication, but the measurements used to interpret that communication require careful consideration. The presence of selected vocabulary is not equivalent to verified toxicity, and aggregated engagement measurements cannot explain the context or intent of individual posts.

Ultimately, this project provides an exploratory framework for examining how political attention and hostility-related language appear across public officials' social media activity. Further research using individual post-level data, contextual language analysis, and validated toxicity measures could provide a more complete understanding of how political communication influences engagement on X.

## References

Digitally Accountable Public Representation (DAPR). Harvard Dataverse. https://doi.org/10.7910/DVN/A9EPYJ

Matplotlib Development Team. Matplotlib: Visualization with Python. https://matplotlib.org/

Python Software Foundation. Python Documentation. https://docs.python.org/3/

Harvard Dataverse. Dataverse API Documentation. https://guides.dataverse.org/en/latest/api/
