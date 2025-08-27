import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(page_title="Personalized Recommendation System", layout="wide")
st.title("🎯 Personalized Recommendation System")

# =========================
# LOAD DATA
# =========================
@st.cache_data
def load_data():
    # Change this path to your CSV location
    df = pd.read_csv(r"C:\Users\Purvitha S\OneDrive\Desktop - Copy\Desktop\Project 2\amazon.csv")

    # Clean and convert ratings to numeric
    df['rating'] = (
        df['rating']
        .astype(str)
        .str.extract(r'(\d+(\.\d+)?)')[0]  # Extract numeric part
    )
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

    # Drop rows where rating is NaN
    df = df.dropna(subset=['rating'])

    return df

df = load_data()

# =========================
# USER INPUT
# =========================
st.sidebar.header("🔍 Search & Filters")
user_name = st.sidebar.text_input("Enter your name")
min_rating = st.sidebar.slider("Minimum Rating", 1, 5, 3)

# =========================
# SHOW RECOMMENDATIONS
# =========================
if user_name:
    st.subheader(f"📌 Recommendations for **{user_name}**")
    recommendations = df[df['rating'] >= min_rating].head(10)  # Example filtering
    st.table(recommendations[['product_name', 'rating']])
else:
    st.info("Please enter your name in the sidebar to see recommendations.")

# =========================
# VISUALIZATIONS
# =========================
st.subheader("📊 Ratings Distribution")
ratings_dist = df['rating'].value_counts().sort_index()
st.bar_chart(ratings_dist)

st.subheader("🏆 Top Rated Products")
top_products = (
    df.groupby("product_name")['rating']
      .mean()
      .sort_values(ascending=False)
      .head(10)
)
st.bar_chart(top_products)
