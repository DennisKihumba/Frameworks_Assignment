import pandas as pd

# Load the dataset
df = pd.read_csv('data/metadata.csv', low_memory=False)

# Preview structure
print("Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

# Check column names
print("\nColumns in dataset:")
print(df.columns.tolist())

# Data types and missing values
print("\nInfo:")
print(df.info())
print("\nMissing values:")
print(df.isnull().sum().sort_values(ascending=False))

# Drop rows missing key fields
df_clean = df.dropna(subset=['publish_time', 'title', 'abstract'])

# Fill missing journal names
df_clean['journal'] = df_clean['journal'].fillna('Unknown')

# Convert publish_time to datetime
df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')

# Extract year safely
if 'publish_time' in df_clean.columns and df_clean['publish_time'].notnull().any():
    df_clean['year'] = df_clean['publish_time'].dt.year
else:
    print("Warning: 'publish_time' column missing or empty.")

# Abstract word count
df_clean['abstract_word_count'] = df_clean['abstract'].apply(lambda x: len(str(x).split()))

# Save cleaned data
df_clean.to_csv('data/metadata_clean.csv', index=False)

# Summary
print("\nCleaned shape:", df_clean.shape)
print("Top journals:")
print(df_clean['journal'].value_counts().head())
if 'year' in df_clean.columns:
    print("Years:")
    print(df_clean['year'].value_counts().sort_index())
