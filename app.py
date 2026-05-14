import streamlit as st
from dotenv import load_dotenv
from youtube_scraper import fetch_video_metadata
from groq_analyzer import analyze_with_groq

load_dotenv()

st.set_page_config(
    page_title="YouTube SEO Insight Generator",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 YouTube SEO Insight Generator")
st.caption("Powered by Groq AI (Llama 3) — no YouTube API key needed")

url = st.text_input(
    "Enter YouTube Video URL",
    placeholder="https://www.youtube.com/watch?v=..."
)

if st.button("Analyze with AI", type="primary"):
    if not url.strip():
        st.warning("Please enter a YouTube URL")
    else:
        with st.spinner("Fetching video metadata..."):
            try:
                metadata = fetch_video_metadata(url.strip())
                st.success(f"Found: **{metadata['title']}**")
            except Exception as e:
                st.error(f"Could not fetch video: {e}")
                st.stop()

        with st.spinner("Analyzing SEO with Groq AI..."):
            try:
                result = analyze_with_groq(metadata)
            except Exception as e:
                st.error(f"Groq analysis failed: {e}")
                st.stop()

        # Overall score
        score = result["overall_score"]
        color = "green" if score >= 70 else "orange" if score >= 40 else "red"
        st.markdown(f"## Overall SEO Score: :{color}[{score}/100]")
        st.progress(score / 100)

        # Three score columns
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Title", f"{result['title_score']}/100")
            st.info(result["title_feedback"])
        with col2:
            st.metric("Description", f"{result['description_score']}/100")
            st.info(result["description_feedback"])
        with col3:
            st.metric("Tags", f"{result['tags_score']}/100")
            st.info(result["tags_feedback"])

        # Improvements
        st.subheader("Top 3 Improvements")
        for i, tip in enumerate(result["improvements"], 1):
            st.warning(f"{i}. {tip}")

        # Suggestions
        col4, col5 = st.columns(2)
        with col4:
            st.subheader("Suggested Title")
            st.code(result["suggested_title"], language=None)
        with col5:
            st.subheader("Suggested Tags")
            st.write(", ".join(result["suggested_tags"]))

        with st.expander("Raw video metadata"):
            st.json(metadata)

        with st.expander("Raw Groq response"):
            st.text(result["raw"])