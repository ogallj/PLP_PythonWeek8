# Save this as app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df_clean = pd.read_csv("metadata_clean.csv")  # Save your cleaned CSV

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers dataset")

# Interactive year slider
year_range = st.slider("Select publication year range", int(df_clean['year'].min()), int(df_clean['year'].max()), (2020, 2021))
filtered_df = df_clean[(df_clean['year'] >= year_range[0]) & (df_clean['year'] <= year_range[1])]

# Display number of publications by year
year_counts = filtered_df['year'].value_counts().sort_index()
st.bar_chart(year_counts)

# Show top journals
top_journals = filtered_df['journal'].value_counts().head(10)
st.write("Top 10 Journals")
st.bar_chart(top_journals)

# Display sample data
st.write("Sample of Papers")
st.dataframe(filtered_df[['title','abstract','publish_time','journal']].head(10))
