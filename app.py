import streamlit as st
from style import apply_styles

apply_styles()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Fake Job Detection System",
    layout="wide"
)

# ---------------- HERO SECTION ----------------
st.markdown("""
<div class='main-title'>
AI Fake Job Detection System
</div>

<div class='sub-title'>
Detect Fake Jobs • Protect Job Seekers • Recommend Trusted Opportunities
</div>
""", unsafe_allow_html=True)

# ---------------- INTRO CARD ----------------
st.markdown("""
<div class='card'>

<h2>Welcome</h2>

This web application uses Machine Learning and Natural Language Processing
to identify potentially fraudulent job advertisements.

The system helps users:

<ul>
<li>Analyze suspicious job advertisements</li>
<li>Identify scam indicators</li>
<li>Understand why a job may be fake</li>
<li>Access trusted job opportunities</li>
<li>Improve awareness of recruitment scams</li>
</ul>

</div>
""", unsafe_allow_html=True)

# ---------------- FEATURES ----------------
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class='card'>
    <h3>Job Analysis</h3>
    Paste a job advertisement and receive AI-based scam detection results.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card'>
    <h3>Trusted Jobs</h3>
    View recommended and filtered job opportunities from verified sources.
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

st.info("Use the sidebar menu to navigate through the system.")