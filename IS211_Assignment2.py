import argparse
import urllib.request
import logging
import datetime
import sys


def downloadData(url):
    """
    Downloads the contents located at the given URL
    and returns it as a string.

    Per assignment instructions:
    - Do NOT catch exceptions here.
    """
    response = urllib.request.urlopen(url)
    data = response.read().decode("utf-8")
    return data


def processData(file_content):
    """
    Processes the CSV data line by line.

    Returns a dictionary in the format:
        { id : (name, birthday_datetime) }

    If a birthday is improperly formatted, log:
        "Error processing line #<linenum> for ID #<id>"
    """
    logger = logging.getLogger("assignment2")
    personData = {}

    lines = file_content.splitlines()

    for line_number, line in enumerate(lines, start=1):

        if not line.strip():
            continue  # skip empty lines

        try:
            name, birthday_str, id_str = line.split(",")

            person_id = int(id_str)

            # Convert birthday string to datetime object
            birthday_dt = datetime.datetime.strptime(birthday_str, "%d/%m/%Y")

            personData[person_id] = (name, birthday_dt)

        except Exception:
            # If birthday format is invalid, log error
            try:
                bad_id = line.split(",")[2]
            except Exception:
                bad_id = "Unknown"

            logger.error(
                f"Error processing line #{line_number} for ID #{bad_id}"
            )

    return personData


def displayPerson(id, personData):
    """
    Displays the person's information based on ID.
    """
    if id not in personData:
        print("No user found with that id")
        return

    name, birthday_dt = personData[id]

    # Format date as YYYY-MM-DD (no time shown)
    formatted_date = birthday_dt.strftime("%Y-%m-%d")

    print(f"Person #{id} is {name} with a birthday of {formatted_date}")


def main(url):
    """
    Main program logic:
    1. Download data from URL
    2. Configure logger
    3. Process CSV data
    4. Ask user for ID lookups until <= 0
    """

    # Step 1: Download data (catch exceptions here)
    try:
        csvData = downloadData(url)
    except Exception as e:
        print("Error downloading data:", e)
        sys.exit(1)

    # Step 2: Configure logger named 'assignment2'
    logging.basicConfig(
        filename="error.log",
        level=logging.ERROR,
        format="%(message)s"
    )

    # Step 3: Process data
    personData = processData(csvData)

    # Step 4: User lookup loop
    while True:
        try:
            user_input = int(input("Enter an ID to lookup (<=0 to exit): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if user_input <= 0:
            print("Exiting program.")
            break

        displayPerson(user_input, personData)


if __name__ == "__main__":
    """
    Program entry point.
    Requires --url argument.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--url",
        help="URL to the datafile",
        type=str,
        required=True
    )

    args = parser.parse_args()

    main(args.url)
