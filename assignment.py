import json
from math import ceil

def parse_line(line):
    parts = line.replace("\n", "").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    honey = parts[0].strip().lower()
    jars_text = parts[1].strip()

    if not jars_text.isdigit():
        raise ValueError("jars must be a whole number")

    jars = int(jars_text)
    if jars < 1 or jars > 60:
        raise ValueError("jars must be from 1 to 60")

    row_entry = (honey, jars)
    return row_entry


def boxes_needed(jars):
    return ceil(jars / 6)

def load_totals(filename):
    try:
        with open(filename) as file:
            totals_map = json.load(file)
        return totals_map
    except FileNotFoundError:
        return {}

totals = load_totals("totals.json")

lines = []
found = True
try:
    with open("today.csv") as file:
        file.readline() 
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_jars = 0
    errors = []

    for number, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue
        try:
            honey, jars = parse_line(line)
        except ValueError as error:
            rejected += 1
            errors.append(f"line {number}: {error}")
        else:
            totals[honey] = totals.get(honey, 0) + jars
            today_jars += jars
            accepted += 1

    with open("errors.txt", "w") as file:
        for message in errors:
            file.write(message + "\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_jars} jars\n")

    print(f"Accepted sales: {accepted}")
    print(f"Rejected sales: {rejected}")
    print(f"Jars today: {today_jars}")
    print(f"Boxes needed: {boxes_needed(today_jars)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for honey, jars in totals.items():
            print(f"  {honey}: {jars}")

        top_honey = None
        top_jars = -1
        for honey, jars in totals.items():
            if jars > top_jars:
                top_honey = honey
                top_jars = jars
        print(f"Top honey: {top_honey} ({top_jars} jars)")