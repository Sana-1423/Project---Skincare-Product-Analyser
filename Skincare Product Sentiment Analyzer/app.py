import streamlit as st
import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load your analyzed data (already labeled with sentiments)
df = pd.read_csv("analyzed_skincare_reviews.csv")

# Set Streamlit page config
st.set_page_config(page_title="Skincare Review Sentiment Analyzer", layout="centered")
st.title("💅 Skincare Product Sentiment Analyzer")

# Select product
product_list = df['Product'].unique()
selected_product = st.selectbox("Select a Product", product_list)

# Filter data based on selection
filtered_df = df[df['Product'] == selected_product]

# Sentiment count bar chart
sentiment_counts = filtered_df['Sentiment'].value_counts()
color_map = {'Positive': 'green', 'Negative': 'red', 'Neutral': 'grey'}
colors = [color_map.get(sentiment, 'blue') for sentiment in sentiment_counts.index]

st.subheader("📊 Sentiment Distribution")
fig, ax = plt.subplots()
sentiment_counts.plot(kind='bar', color=colors, ax=ax)
plt.xlabel("Sentiment")
plt.ylabel("Count")
plt.title(f"Sentiment Analysis for {selected_product}")
st.pyplot(fig)

# WordCloud for positive reviews
positive_reviews = " ".join(filtered_df[filtered_df['Sentiment'] == "Positive"]['Original_Review'])
if positive_reviews:
    wordcloud = WordCloud(width=800, height=400, background_color='white', colormap='viridis').generate(positive_reviews)
    st.subheader("☁️ WordCloud - Positive Reviews")
    fig_wc, ax_wc = plt.subplots()
    ax_wc.imshow(wordcloud, interpolation='bilinear')
    ax_wc.axis("off")
    st.pyplot(fig_wc)
else:
    st.info("No positive reviews available for WordCloud.")

# Show sample reviews
display_count = st.slider("How many reviews to show?", min_value=1, max_value=10, value=5)
st.subheader("📝 Sample Reviews")
st.dataframe(filtered_df[['Original_Review', 'Sentiment']].head(display_count))
