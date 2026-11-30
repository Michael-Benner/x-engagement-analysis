import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

# identify the harvard dataverse database
# the persistent id points to the dapr dataset
# which contains information about public officials
# and their social media accounts

baseUrl = "https://dataverse.harvard.edu"
persistentId = "doi:10.7910/DVN/A9EPYJ"


# create the location where the metadata will be saved
# keeping the original data in a raw folder preserves
# the source files before any cleaning or processing

projectFolder = Path(__file__).resolve().parents[1]
outputFolder = projectFolder / "data" / "raw" / "dapr"
outputFolder.mkdir(parents=True, exist_ok=True)


# build dataverse api request
# api provides a list of files available in the dataset
# this allows the script to locate the metadata automatically

endpoint = baseUrl + "/api/datasets/:persistentId/versions/:latest/files"
params = urlencode({"persistentId": persistentId})
url = endpoint + "?" + params


# identify the request as coming from a standard browser
# and specify that the api should return json data

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}


try:
    request = Request(url, headers=headers)

    # retrieve the available dataset files from dataverse
    # response contains information like filenames
    # and unique file identifiers needed for downloading

    with urlopen(request, timeout=60) as response:
        result = json.load(response)

    # check that dataverse successfully returned the file list

    if result.get("status") != "OK":
        raise ValueError("Could not retrieve the file list.")


    # locate the public officials metadata file
    # file contains information about legislators
    # names, political affiliations, and account ids
    # used it later to connect officials with their weekly x activity

    fileId = None

    for item in result.get("data", []):
        fileInfo = item.get("dataFile", {})

        if fileInfo.get("filename") == "official_data.tab":
            fileId = fileInfo.get("id")
            break

    # stop if the metadata file could not be found
    #  prevents the script from invalid download

    if fileId is None:
        raise ValueError("official_data.tab was not found.")


    # construct download link w file's unique identifier
    # dataverse uses this id to retrieve the correct dataset file

    downloadUrl = baseUrl + "/api/access/datafile/{}".format(fileId)
    request = Request(downloadUrl, headers=headers)

    outputPath = outputFolder / "official_data.tab"

    print("Downloading officials metadata...")


    # download metadata file/ save locally
    # file is read in smaller chunks rather than all at once

    with urlopen(request, timeout=120) as response:
        with open(outputPath, "wb") as output:
            while True:
                chunk = response.read(1024 * 1024)

                if not chunk:
                    break

                output.write(chunk)


    # confirm download completed/ show location

    print("Download complete!")
    print("Saved to:", outputPath)


# catch errors such as connection problems or missing files
# this provides an error message instead of stopping without explanation

except Exception as error:
    print("Something went wrong:", error)