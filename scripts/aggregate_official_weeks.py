import csv

from pathlib import Path
from collections import defaultdict

# locate the project folder and data files
# this lets the script find the datasets regardless of where
# the project is opened from

projectFolder = Path(__file__).resolve().parents[1]

inputPath = projectFolder / "data" / "processed" / "state_legislator_weekly.csv"
outputPath = projectFolder / "data" / "processed" / "state_legislator_weekly_clean.csv"


# group records by official and week
# some legislators have multiple associated accounts
# grouping them allows us to combine their weekly activity
# into one record for each legislator

groups = defaultdict(list)

with open(inputPath, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        key = (
            row["official_id"],
            row["year"],
            row["week"]
        )

        groups[key].append(row)


# convert data values into numbers
# csv files are read as strings, so numerical values
# need to be converted before calculations can be performed

def getNumber(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


# calculate weighted average engagement
# records with more posts receive greater weight
# this combines engagement measurements across associated accounts
# while accounting for differences in posting volume

def weightedAverage(rows, column):

    totalWeighted = 0
    totalPosts = 0

    for row in rows:
        posts = getNumber(row["total_posts"])
        metric = getNumber(row[column])

        # skip records with missing values or invalid post counts
        if posts is None or metric is None or posts <= 0:
            continue

        # multiply each engagement average by its post count
        totalWeighted += posts * metric
        totalPosts += posts

    # return empty value if no valid records were available
    if totalPosts == 0:
        return ""

    # divide weighted total by  combined post count
    return round(totalWeighted / totalPosts, 4)


# define columns for cleaned dataset
# fields preserve the leg information
# while adding combined account and engagement measurements

outputColumns = [
    "official_id",
    "name",
    "year",
    "week",
    "party_original",
    "party_group",
    "state",
    "office_name",
    "accounts_combined",
    "total_posts",
    "avg_likes",
    "avg_retweets",
    "avg_replies",
    "avg_quotes"
]

print("Combining official-week records...")


# cleaned output file
# each legislator week combo will now have one record

with open(outputPath, "w", encoding="utf-8", newline="") as output:

    writer = csv.DictWriter(output, fieldnames=outputColumns)
    writer.writeheader()

    for key, rows in groups.items():

        # use the first record for shared legislator information
        first = rows[0]

        #  spelling error in the party data
        # prevents the same political party from appearing
        # under two different spellings

        party = first["party"].strip()

        if party == "Repblican":
            party = "Republican"

        # create consistent two party comparison category
        # smaller parties and independent legislators are grouped
        # separately so the main comparison focuses on democrats
        # and republicans

        if party in ["Democratic", "Republican"]:
            partyGroup = party
        else:
            partyGroup = "Other/third party"

        # combine post counts across associated account records
        # creates one total for each legislator and week

        totalPosts = sum(
            getNumber(row["total_posts"]) or 0
            for row in rows
        )

        # combine the records into one official week observation
        # preserves identifying information and calculates
        # combined engagement measurements for each legislator

        outputRow = {
            "official_id": first["official_id"],
            "name": first["name"],
            "year": first["year"],
            "week": first["week"],
            "party_original": first["party"],
            "party_group": partyGroup,
            "state": first["state"],
            "office_name": first["office_name"],
            "accounts_combined": len(rows),
            "total_posts": int(totalPosts),

            # calculate weighted engagement averages
            # using the combined associated account records

            "avg_likes": weightedAverage(rows, "avg_likes"),
            "avg_retweets": weightedAverage(rows, "avg_retweets"),
            "avg_replies": weightedAverage(rows, "avg_replies"),
            "avg_quotes": weightedAverage(rows, "avg_quotes")
        }

        writer.writerow(outputRow)


# summary of aggregation process
# totals verify how many records were combined
# and where cleaned dataset was saved

print("\nAGGREGATION COMPLETE")
print("Original records:", sum(len(rows) for rows in groups.values()))
print("Unique official-week records:", len(groups))
print("Records combined:", sum(len(rows) for rows in groups.values()) - len(groups))
print("Saved to:", outputPath)