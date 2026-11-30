# The Attention Economy of X/Twitter

**Author:** Michael Benner

## Research Summary

My project investigates how political engagement and hostility-related language vary among Democratic and Republican U.S. state legislators on X (formerly Twitter). Using the Digitally Accountable Public Representation (DAPR) database, I examine patterns in likes and retweets, compare engagement across political parties, and explore how frequently individual legislators use vocabulary associated with political hostility. My research aims to better understand how political communication and attention are distributed across legislators and individual accounts on the platform.

## Data

My project uses the Digitally Accountable Public Representation (DAPR) database, available through Harvard Dataverse: https://doi.org/10.7910/DVN/A9EPYJ.

Two components of the database were used:

- **Public Officials Metadata (`official_data.tab`):** Contains public officials' names, political affiliations, states, office information, and account identifiers. This information was used to identify state legislators and match their accounts with weekly activity.
- **Weekly X Archives (`X_week_XX_YYYY.zip`):** Contain weekly aggregated engagement measurements, post identifiers, and TF-IDF vocabulary data associated with public officials.

The project focused on U.S. state legislators. Weekly archives from 2020–2023 were downloaded for exploratory analysis and data preparation. The primary visualizations use weekly X data from May through December 2024.

## Methods

Python was used to retrieve, organize, clean, and analyze the DAPR data. The project used the Harvard Dataverse API to programmatically identify and download source files. Legislator metadata was matched with weekly X records using unique official identifiers.

The following scripts were developed for data acquisition and preparation:

- **`list_dapr_files.py`:** Queried the Harvard Dataverse API to list available dataset files, identify weekly X archives, and inspect file sizes.
- **`download_official_data.py`:** Retrieved the original `official_data.tab` metadata file, providing the legislator information needed for account identification and party comparisons.
- **`download_state_legislators.py`:** Filtered the public officials metadata to identify state legislators, downloaded weekly X archives from 2020–2023, and combined matching records into a single dataset.
- **`aggregate_official_weeks.py`:** Grouped historical records by official and week, combined associated account records, and calculated weighted engagement averages to create a cleaned weekly dataset.
- **`validate_cleaned_dataset.py`:** Checked the cleaned dataset for duplicate records, missing engagement measurements, yearly coverage, and political party representation.

The final analysis was conducted in `analysis.ipynb`.

Engagement was examined using average likes and retweets per post. Weekly measurements were summarized at the individual legislator level using medians, allowing comparisons between Democratic and Republican accounts while reducing the influence of unusually high-engagement observations.

To examine political language, I developed an exploratory dictionary of terms associated with personal attacks, political demonization, and group-based hostility. These terms were matched against weekly TF-IDF vocabulary features. For each legislator, I calculated the percentage of observed weeks in which selected hostility-related vocabulary appeared.

Descriptive statistics and Matplotlib visualizations were used to compare engagement and language patterns across political parties and individual legislators.
### AI-Assisted Hostility Analysis

ChatGTP AI was used as a collaborative research and programming tool during the development of the hostility-related language analysis. I worked with ChatGPT to develop an exploratory vocabulary dictionary, organize terms into three categories, and write and refine Python code for extracting and analyzing the corresponding TF-IDF features in the DAPR dataset.

The vocabulary was organized into personal attacks, political demonization, and group-based hostility. Examples included terms such as "idiot," "liar," and "coward"; "traitor," "fascist," and "dictator"; and "racist," "bigot," and "hateful." These categories and candidate terms were developed with AI assistance to establish a consistent framework for examining hostility-related language.

I used Python to identify these terms within the weekly TF-IDF data and combine their scores into an exploratory weekly language measure for each legislator. A week was considered to contain a hostility-related language signal when at least one selected term had a positive TF-IDF score. I then calculated the percentage of observed weeks containing such signals for each legislator and compared these frequencies with median engagement measurements.

AI assistance also contributed to debugging the data-processing code, refining the calculations, and developing visualizations used to interpret the results. However, AI was not used to classify individual posts as toxic or to generate the underlying engagement measurements. The analysis was conducted using the vocabulary features provided by DAPR and the Python code developed for the project.

My approach was a human-directed, AI-assisted analysis. The vocabulary selection and resulting measurements remain exploratory and may not accurately capture context, intent, sarcasm, or the broader meaning of political statements. The resulting scores should therefore be interpreted as indicators of selected hostility-related vocabulary rather than definitive measurements of toxicity.

## Primary Findings

The final analysis produced two primary visualizations:

**1. Political Engagement per Legislator on X**

A comparison of median engagement distributions among Democratic and Republican state legislators. The visualization illustrates substantial variation in engagement across individual accounts, including highly engaged outliers from both political parties.

**2. Politicians with the Most Frequent Hostility-Related Language**

A ranked comparison of the 25 legislators from each political party with the highest frequency of selected hostility-related vocabulary. This visualization identifies individual politicians whose weekly vocabulary patterns contain these terms most frequently and allows comparisons between party affiliations.

The results show considerable variation among individual legislators in both engagement and hostility-related vocabulary. Both political parties have highly engaged accounts and individuals with frequent hostility-related language. The analysis does not establish that hostility causes increased engagement or that one party consistently receives more attention. Instead, it provides a descriptive examination of how political communication and attention are distributed across the available sample.

## How to Reproduce

The project was developed using Python and Jupyter Notebook in Visual Studio Code.

Required libraries:

- Matplotlib
- Requests
- Jupyter Notebook

Install the required packages:

```bash
pip install matplotlib requests jupyter
```

### 1. Retrieve the source data

Obtain the DAPR database through Harvard Dataverse.

Run the scripts in the following order:

1. `python3 scripts/list_dapr_files.py` — inspect available source files.
2. `python3 scripts/download_official_data.py` — download public officials metadata.
3. `python3 scripts/download_state_legislators.py` — filter state legislators and retrieve historical weekly X archives from 2020–2023.
4. `python3 scripts/aggregate_official_weeks.py` — combine historical official-week records and create the cleaned dataset.
5. `python3 scripts/validate_cleaned_dataset.py` — check dataset structure, duplicates, and missing values.

### 2. Run the analysis

Open `analysis.ipynb` in Visual Studio Code or Jupyter Notebook.

The notebook contains the analysis used to retrieve and process the relevant 2024 weekly archives, match legislators with their metadata, calculate engagement measurements, examine hostility-related vocabulary, and generate the final visualizations.

### 3. Project outputs

Processed datasets and visualizations are stored in `data/processed/`.

The two primary visualization files are:

- `graphs/party_engagement_comparison_2024.png`
- `graphs/named_hostility_rankings_2024.png`

Raw ZIP archives and processed datasets are excluded from GitHub through `.gitignore`. They must be retrieved or regenerated from the DAPR database to reproduce the project.

## Limitations

My project examines patterns and associations rather than causal relationships. The hostility measure is based on selected vocabulary and TF-IDF scores rather than a validated toxicity classifier. It cannot reliably determine the context, intent, or meaning behind individual terms.

The weekly aggregated data does not provide complete individual-post histories, limiting the ability to connect specific language directly to engagement on individual posts. View and impression counts are also unavailable, preventing interaction-per-view calculations.

During data validation, inconsistencies were identified between reported post counts and listed post identifiers in portions of the historical 2020–2023 archives. Historical weighted engagement calculations should therefore be interpreted cautiously and were not used as the basis for the final 2024 visualizations.

Additionally, DAPR changed its X data collection methodology in May 2024, moving to sampled posts rather than a full census. The 2024 results should therefore be interpreted as patterns within the available sample rather than a complete representation of all political activity on X.