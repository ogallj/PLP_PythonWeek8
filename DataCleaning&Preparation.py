# Handle missing values
# Drop rows missing essential information like title or publish date
df_clean = df.dropna(subset=['title', 'publish_time'])

# Convert publish_time to datetime
df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')

# Drop rows where conversion failed (NaT)
df_clean = df_clean.dropna(subset=['publish_time'])

# Extract publication year for analysis
df_clean['year'] = df_clean['publish_time'].dt.year

# Add word count column for abstracts
df_clean['abstract_word_count'] = df_clean['abstract'].fillna("").apply(lambda x: len(x.split()))

print(df_clean.head())
