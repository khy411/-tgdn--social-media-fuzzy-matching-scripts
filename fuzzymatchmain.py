import pandas as pd
from rapidfuzz import process

# Facebook Fuzzy Matching Script
database = pd.read_excel("database.xlsx")
database.columns = database.columns.str.strip()  
""" working = pd.read_excel("fb_working_sheet.xlsx")

database_unique = database.drop_duplicates(subset=['Blurb (FB)'])

def find_best_match(title, choices, threshold=80):
    match = process.extractOne(title, choices)
    if match and match[1] >= threshold:
        return match[0]
    return None

working['Matched Blurb'] = working['Title'].apply(
    lambda x: find_best_match(x, database_unique['Blurb (FB)'].tolist())
)

working = working.merge(
    database_unique[['Blurb (FB)', 'Section', 'Press?']],
    left_on='Matched Blurb',
    right_on='Blurb (FB)',
    how='left'
)

# Clean up
working = working.drop(columns=['Matched Blurb', 'Blurb (FB)'])

# Save results
working.to_excel("facebook_new.xlsx", index=False)

print("Fuzzy matching complete. Check 'facebook_new.xlsx'.") """

# X Fuzzy Matching Script
working = pd.read_excel("x_working_sheet.xlsx")

database_unique = database.drop_duplicates(subset=['Blurb (X)'])

def find_best_match(text, choices, threshold=80):
    match = process.extractOne(text, choices)
    if match and match[1] >= threshold:  
        return match[0]
    return None

working['Matched Blurb'] = working['Post text'].apply(
    lambda x: find_best_match(x, database_unique['Blurb (X)'].tolist())
)

working = working.merge(
    database_unique[['Blurb (X)', 'Section', 'Press?']],
    left_on='Matched Blurb',
    right_on='Blurb (X)',
    how='left'
)

working = working.drop(columns=['Matched Blurb', 'Blurb (X)'])

working.to_excel("x_new.xlsx", index=False)

print("Fuzzy matching complete. Check 'x_new.xlsx'.")

""" # IG Fuzzy Matching Script
working = pd.read_excel("ig_working_sheet.xlsx")

database_unique = database.drop_duplicates(subset=['Blurb (IG)'])

def find_best_match(title, choices, threshold=80):
    match = process.extractOne(title, choices)
    if match and match[1] >= threshold:
        return match[0]
    return None

working['Matched Blurb'] = working['Description'].apply(
    lambda x: find_best_match(x, database_unique['Blurb (IG)'].tolist())
)

working = working.merge(
    database_unique[['Blurb (IG)', 'Section', 'Press?']],
    left_on='Matched Blurb',
    right_on='Blurb (IG)',
    how='left'
)

working = working.drop(columns=['Matched Blurb', 'Blurb (IG)'])

working.to_excel("ig_new.xlsx", index=False)

print("Fuzzy matching complete. Check 'ig_new.xlsx'.") """
