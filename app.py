import streamlit as st
import pandas as pd
import pickle

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Music Recommendation System",
    page_icon="🎵",
    layout="centered"
)

st.title("🎵 Music Recommendation System")
st.write("Get song recommendations based on similarity.")

# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv("cleaned_data.csv")

with open("similarity.pkl", "rb") as file:
    similarity = pickle.load(file)

# -------------------------------
# Recommendation Function
# -------------------------------
def recommend(song):

    match = df[df['name'].str.lower().str.strip() == song.lower().strip()]

    if match.empty:
        return []

    index = match.index[0]

    distances = list(enumerate(similarity[index]))

    songs = sorted(
        distances,
        key=lambda x: x[1],
        reverse=True
    )

    recommended_songs = []

    for i in songs[1:6]:

        recommended_songs.append({
            "Song": df.iloc[i[0]]["name"],
            "Similarity": round(i[1] * 100, 2)
        })

    return recommended_songs

# -------------------------------
# Song Selection
# -------------------------------
selected_song = st.selectbox(
    "🎼 Select a Song",
    sorted(df["name"].unique())
)

# -------------------------------
# Recommendation Button
# -------------------------------
if st.button("🎧 Recommend Songs"):

    recommendations = recommend(selected_song)

    if recommendations:

        st.subheader("🎶 Recommended Songs")

        for song in recommendations:

            st.markdown(
                f"""
                <div style="
                background:linear-gradient(135deg,#667eea,#764ba2);
                padding:18px;
                border-radius:15px;
                margin-bottom:15px;
                box-shadow:0px 5px 14px
                rgba(0,0,0,0.35);
                color:white;
                ">
                <h3 style="margin-bottom:8px;">
                🎵 {song['Song']}
                </h3>

                <p style="font-size:18px;">
                ⭐ Similarity Score :
                <b>{song['Similarity']}%</b>
                </p>

                </div>
                """,
                                unsafe_allow_html=True
                            )

    else:
        st.error("❌ Song Not Found!")