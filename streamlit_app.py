import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import os

# Ensure visuals folder exists
os.makedirs('visuals', exist_ok=True)

# Load cleaned data
df = pd.read_csv('data/metadata.csv')

# Title and description
st.title("CORD-19 Data Explorer")
st.write("Explore trends in COVID-19 research papers using the CORD-19 metadata.")

# Year range slider
min_year = int(df['year'].min())
max_year = int(df['year'].max())
year_range = st.slider("Select publication year range", min_year, max_year, (2020, 2021))

# Filter by year
filtered_df = df[df['year'].between(year_range[0], year_range[1])]

# Dropdown for journal
journal_options = ['All'] + sorted(df['journal'].dropna().unique().tolist())
selected_journal = st.selectbox("Filter by Journal", journal_options)
if selected_journal != 'All':
    filtered_df = filtered_df[filtered_df['journal'] == selected_journal]

# Show sample data
st.subheader("Sample Data")
st.dataframe(filtered_df[['title', 'journal', 'year', 'abstract_word_count']].head(10))

# Publications by year
st.subheader("Publications Over Time")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color='skyblue')
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
ax.set_title("COVID-19 Publications by Year")
fig.savefig('visuals/publications_by_year.png')  # Save chart
st.pyplot(fig)

# Top journals
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
ax2.barh(top_journals.index[::-1], top_journals.values[::-1], color='salmon')
ax2.set_xlabel("Number of Papers")
ax2.set_title("Top Publishing Journals")
fig2.savefig('visuals/top_journals.png')  # Save chart
st.pyplot(fig2)

# Word cloud of titles
st.subheader("Word Cloud of Paper Titles")
title_text = " ".join(filtered_df['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(title_text)
fig_wc, ax_wc = plt.subplots(figsize=(10, 5))
ax_wc.imshow(wordcloud, interpolation='bilinear')
ax_wc.axis('off')
fig_wc.savefig('visuals/wordcloud_titles.png')  # Save chart
st.pyplot(fig_wc)
