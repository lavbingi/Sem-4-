import pandas as pd

# Read the TSV file (tab separated)
df = pd.read_csv('chipotle.tsv', sep='\t')

# Save as CSV (comma separated)
df.to_csv('chipotle.csv', index=False)
