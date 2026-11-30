import json

from urllib.request import urlopen, Request
from urllib.parse import urlencode


# dapr dataset information
baseUrl = "https://dataverse.harvard.edu"
persistentId = "doi:10.7910/DVN/A9EPYJ"


# dataverse api endpoint
endpoint = baseUrl + "/api/datasets/:persistentId/versions/:latest/files"

params = urlencode({"persistentId": persistentId})
url = endpoint + "?" + params

print("Connecting to Harvard Dataverse...")


try:
    # retrieve available dataset files
    request = Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json"
        }
    )

    with urlopen(request, timeout=60) as response:
        result = json.load(response)

    if result.get("status") != "OK":
        raise ValueError("Dataverse returned an unsuccessful response.")

    files = result.get("data", [])

    print("Total files found:", len(files))
    print("\nRelevant files:\n")


    # identify weekly x archives and metadata files
    # these contain the source data used in the research

    for item in files:
        fileInfo = item.get("dataFile", {})
        fileName = fileInfo.get("filename", "")

        if (
            fileName.lower().startswith("x_week_")
            or "official" in fileName.lower()
            or "metadata" in fileName.lower()
        ):

            # display file location and size
            folder = item.get("directoryLabel", "")
            size = fileInfo.get("filesize", 0)

            print(
                folder,
                fileName,
                "|",
                round(size / 1000000, 2),
                "MB"
            )


# report connection or api errors
except Exception as error:
    print("Something went wrong:", error)