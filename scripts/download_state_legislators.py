import csv
import io
import json
import zipfile

from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


# project paths
projectFolder = Path(__file__).resolve().parents[1]

metadataPath = projectFolder / "data" / "raw" / "dapr" / "official_data.tab"
rawFolder = projectFolder / "data" / "raw" / "dapr" / "xdata"
processedFolder = projectFolder / "data" / "processed"

rawFolder.mkdir(parents=True, exist_ok=True)
processedFolder.mkdir(parents=True, exist_ok=True)


# dataverse api settings
baseUrl = "https://dataverse.harvard.edu"
persistentId = "doi:10.7910/DVN/A9EPYJ"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}


# weekly engagement fields
dataColumns = [
    "official_id",
    "calendar_week",
    "total_posts",
    "avg_retweets",
    "avg_likes",
    "avg_replies",
    "avg_quotes"
]

# legislator identification fields
metadataColumns = [
    "official_id",
    "name",
    "party",
    "state",
    "office_name"
]


# filter metadata for state legislators
# excludes federal, local, and non-legislative officials
print("Loading state legislator metadata...")

officials = {}

with open(metadataPath, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file, delimiter="\t")

    for row in reader:
        isState = row["office_level"].strip().lower() == "state"
        isLegislative = row["office_branch"].strip().lower() == "legislative"

        districtType = row["district_type"].strip()

        isLegislator = districtType in [
            "State Legislative (Lower)",
            "State Legislative (Upper)"
        ]

        # retain state house and senate members
        if isState and isLegislative and isLegislator:
            officialId = row["official_id"]
            officials[officialId] = row

print("State legislators:", len(officials))


# save filtered legislator metadata
# account ids connect officials with weekly x activity

metadataOutput = processedFolder / "state_legislators.csv"

with open(metadataOutput, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=metadataColumns)
    writer.writeheader()

    for row in officials.values():
        writer.writerow({
            column: row.get(column, "")
            for column in metadataColumns
        })


# retrieve available weekly x archives
# dataverse api provides file ids and download information
print("\nConnecting to Harvard Dataverse...")

endpoint = baseUrl + "/api/datasets/:persistentId/versions/:latest/files"
url = endpoint + "?" + urlencode({"persistentId": persistentId})

request = Request(url, headers=headers)

with urlopen(request, timeout=60) as response:
    result = json.load(response)

if result.get("status") != "OK":
    raise ValueError("Could not retrieve the Dataverse file list.")


# identify weekly archives from 2020 through 2023
# historical period used for exploratory analysis

availableFiles = []

for item in result.get("data", []):
    fileInfo = item.get("dataFile", {})
    fileName = fileInfo.get("filename", "")

    if not (
        fileName.startswith("X_week_")
        and fileName.endswith(".zip")
    ):
        continue

    parts = fileName.replace(".zip", "").split("_")

    week = int(parts[2])
    year = int(parts[3])

    if 2020 <= year <= 2023:
        availableFiles.append({
            "name": fileName,
            "id": fileInfo.get("id"),
            "year": year,
            "week": week
        })

availableFiles.sort(
    key=lambda item: (item["year"], item["week"])
)

print("Weekly archives found:", len(availableFiles))


# download, filter, and combine weekly records
# retain matching state legislator accounts only

outputPath = processedFolder / "state_legislator_weekly.csv"

totalMatches = 0
failedFiles = []

outputColumns = dataColumns + [
    "year",
    "week",
    "source_file",
    "name",
    "party",
    "state",
    "office_name"
]

with open(outputPath, "w", encoding="utf-8", newline="") as output:
    writer = csv.DictWriter(output, fieldnames=outputColumns)
    writer.writeheader()

    for number, item in enumerate(availableFiles, start=1):

        fileName = item["name"]
        zipPath = rawFolder / fileName

        print(
            "\n[{}/{}] {}".format(
                number,
                len(availableFiles),
                fileName
            )
        )

        try:
            # download archive if not already saved
            if not zipPath.exists():
                downloadUrl = baseUrl + "/api/access/datafile/{}".format(item["id"])
                request = Request(downloadUrl, headers=headers)

                with urlopen(request, timeout=180) as response:
                    with open(zipPath, "wb") as zipFile:
                        while True:
                            chunk = response.read(1024 * 1024)

                            if not chunk:
                                break

                            zipFile.write(chunk)

            # read csv directly from weekly archive
            matchedRows = 0

            with zipfile.ZipFile(zipPath) as archive:

                csvNames = [
                    name for name in archive.namelist()
                    if name.lower().endswith(".csv")
                ]

                if not csvNames:
                    raise ValueError("No CSV found in archive.")

                with archive.open(csvNames[0]) as rawFile:
                    textFile = io.TextIOWrapper(
                        rawFile,
                        encoding="utf-8",
                        newline=""
                    )

                    reader = csv.reader(textFile)
                    header = next(reader)

                    if not all(column in header for column in dataColumns):
                        raise ValueError("Expected columns are missing.")

                    # locate required columns
                    positions = {
                        column: header.index(column)
                        for column in dataColumns
                    }

                    for row in reader:

                        if len(row) <= max(positions.values()):
                            continue

                        # match weekly account ids with legislator metadata
                        officialId = row[positions["official_id"]]

                        if officialId not in officials:
                            continue

                        official = officials[officialId]

                        # preserve engagement and account information
                        outputRow = {
                            column: row[positions[column]]
                            for column in dataColumns
                        }

                        outputRow.update({
                            "year": item["year"],
                            "week": item["week"],
                            "source_file": fileName,
                            "name": official.get("name", ""),
                            "party": official.get("party", ""),
                            "state": official.get("state", ""),
                            "office_name": official.get("office_name", "")
                        })

                        writer.writerow(outputRow)
                        matchedRows += 1

            totalMatches += matchedRows

            print("State legislator records:", matchedRows)

        except Exception as error:
            failedFiles.append(fileName)
            print("ERROR:", error)


# report download and filtering results
# identify failed archives and confirm output locations

print("\n" + "=" * 45)
print("DOWNLOAD COMPLETE")
print("Archives processed:", len(availableFiles) - len(failedFiles))
print("Archives with errors:", len(failedFiles))
print("Total matching records:", totalMatches)
print("Combined dataset:", outputPath)
print("Metadata dataset:", metadataOutput)

if failedFiles:
    print("\nFILES THAT NEED ATTENTION:")
    for fileName in failedFiles:
        print(fileName)