# Simple Data Cleaning Pipeline

A basic python script to clean up messy CSV files. I wrote this because a lot of raw data exports from CRMs are full of duplicates, bad dates, and invalid emails. 
I built this using pure Python (no pandas) so it runs instantly on any machine without needing to install heavy dependencies.

## How to use

I included a script to generate some fake messy data for testing:
```bash
python generate_data.py
```

Then run the cleaner:
```bash
python clean.py --input messy_users.csv --output clean_users.csv
```

It handles:
- Removing exact duplicate rows
- Standardizing name formatting (trimming spaces, proper casing)
- Validating email addresses using regex
- Fixing numeric columns (like age, removing negative numbers or text)
