import csv
import re
from datetime import datetime
import argparse

def clean_data(input_file, output_file):
    print(f"reading {input_file}...")
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
    except FileNotFoundError:
        print("file not found.")
        return

    initial_count = len(rows)
    
    # 1. drop exact duplicates
    seen = set()
    unique_rows = []
    for row in rows:
        # hashable representation of a row
        row_tuple = tuple(row.items())
        if row_tuple not in seen:
            seen.add(row_tuple)
            unique_rows.append(row)
            
    # 2. clean data row by row
    cleaned_rows = []
    for row in unique_rows:
        # clean name
        if 'name' in row:
            row['name'] = row['name'].strip().title()
            
        # validate email
        if 'email' in row:
            email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
            if not re.match(email_pattern, str(row['email'])):
                row['email'] = ""
                
        # clean age
        if 'age' in row:
            try:
                age = int(row['age'])
                if age < 0:
                    row['age'] = ""
                else:
                    row['age'] = str(age)
            except ValueError:
                row['age'] = ""

        cleaned_rows.append(row)

    final_count = len(cleaned_rows)
    print(f"dropped {initial_count - final_count} duplicate rows.")

    if cleaned_rows:
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=cleaned_rows[0].keys())
            writer.writeheader()
            writer.writerows(cleaned_rows)
        print(f"saved clean data to {output_file}")
    else:
        print("no data left after cleaning.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="messy_users.csv")
    parser.add_argument("--output", default="clean_users.csv")
    args = parser.parse_args()
    
    clean_data(args.input, args.output)
