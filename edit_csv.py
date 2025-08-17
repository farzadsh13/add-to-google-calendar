import csv
from datetime import datetime, timedelta
import re

input_file = "1-2-3-7-7.csv"
output_file = "updated_1-2-3-7-7.csv"

# Read original CSV
with open(input_file, "r") as f:
    reader = list(csv.reader(f))
    header = reader[0]
    rows = reader[1:]

# Ask user for first cell inputs
first_code = input("Enter new code pattern for first column (e.g. d 0006-0010): ").strip()
first_date_input = input("Enter new start date (e.g. 8/16/2025): ").strip()

# Set all values in column 1 to the same pattern
for row in rows:
    row[0] = first_code

# Parse the new start date
try:
    base_date = datetime.strptime(first_date_input, "%m/%d/%Y")
except ValueError:
    print("❌ Invalid date format! Use MM/DD/YYYY")
    exit()

# Your fixed custom pattern
date_offsets = [1, 2, 3, 7, 7, 7, 15, 15, 30, 30, 30, 30]

# Generate the full list of dates
dates = [base_date]
for offset in date_offsets:
    dates.append(dates[-1] + timedelta(days=offset))

# Fill the second column with generated dates
for i in range(len(rows)):
    if i < len(dates):
        rows[i][1] = dates[i].strftime("%-m/%-d/%Y")  # Use %#m/%#d/%Y on Windows
    else:
        rows[i][1] = dates[-1].strftime("%-m/%-d/%Y")  # Repeat last if more rows

# Write new file
with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)

print(f"✅ Done! File saved as '{output_file}'")
