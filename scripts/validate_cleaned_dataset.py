import csv

from pathlib import Path
from collections import Counter


# locate cleaned dataset
projectFolder = Path(__file__).resolve().parents[1]

filePath = (
    projectFolder
    / "data"
    / "processed"
    / "state_legislator_weekly_clean.csv"
)


# initialize validation counters
# track record distribution, duplicates, and missing values

yearCounts = Counter()
partyCounts = Counter()
missingValues = Counter()
recordKeys = set()

duplicates = 0
totalRecords = 0

# engagement fields checked for missing values
engagementColumns = [
    "total_posts",
    "avg_likes",
    "avg_retweets",
    "avg_replies",
    "avg_quotes"
]


# inspect cleaned weekly records

with open(filePath, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        totalRecords += 1

        officialId = row["official_id"]
        year = row["year"]
        week = row["week"]

        # summarize records by year and political party
        yearCounts[year] += 1
        partyCounts[row["party_group"]] += 1

        # identify duplicate legislator-week records
        recordKey = (officialId, year, week)

        if recordKey in recordKeys:
            duplicates += 1

        recordKeys.add(recordKey)

        # count missing engagement measurements
        for column in engagementColumns:
            if row[column].strip() == "":
                missingValues[column] += 1


# print validation results
print("CLEANED DATASET VALIDATION")
print("=" * 40)

print("Total records:", totalRecords)
print("Unique official-week records:", len(recordKeys))
print("Remaining duplicates:", duplicates)

# check yearly data coverage
print("\nRECORDS BY YEAR")

for year in sorted(yearCounts):
    print("{}: {}".format(year, yearCounts[year]))

# check party representation
print("\nRECORDS BY PARTY")

for party, count in partyCounts.items():
    print("{}: {}".format(party, count))

# check missing engagement data
print("\nMISSING ENGAGEMENT VALUES")

for column in engagementColumns:
    print("{}: {}".format(column, missingValues[column]))

print("\nVALIDATION COMPLETE")