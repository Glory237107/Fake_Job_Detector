import streamlit as st
from style import apply_styles

apply_styles()

# ---------------- HEADER ----------------
st.markdown("""
<div class='main-title'>
About The Project
</div>
""", unsafe_allow_html=True)

# ---------------- PROJECT OVERVIEW ----------------
st.markdown("""
<div class='section-card'>

<h3>Project Overview</h3>

This project was developed to help job seekers identify potentially fraudulent job advertisements before applying.  
The system combines Machine Learning, Natural Language Processing (NLP), and rule-based analysis to evaluate job postings and provide risk assessments.

</div>
""", unsafe_allow_html=True)

# ---------------- PROBLEM ----------------
st.markdown("""
<div class='section-card'>

<h3>Problem Statement</h3>

Online recruitment scams continue to increase across social media platforms and job websites. Many fake advertisements appear legitimate and persuade victims to pay registration fees, provide sensitive information, or participate in fraudulent recruitment processes.

Existing solutions mainly focus on classification accuracy and often fail to explain why a job advertisement is considered suspicious. This reduces user trust and understanding.

</div>
""", unsafe_allow_html=True)

# ---------------- SOLUTION ----------------
st.markdown("""
<div class='section-card'>

<h3>Proposed Solution</h3>

The system analyzes job advertisements using a hybrid detection approach that combines:

<ul>
<li>Machine Learning Classification</li>
<li>Natural Language Processing (NLP)</li>
<li>Suspicious Keyword Detection</li>
<li>Risk Scoring</li>
<li>Explainable AI Results</li>
<li>Trusted Job Recommendations</li>
</ul>

This approach helps users understand both the prediction and the reasoning behind it.

</div>
""", unsafe_allow_html=True)

# ---------------- OBJECTIVES ----------------
st.markdown("""
<div class='section-card'>

<h3>Project Objectives</h3>

<ul>
<li>Detect fake job advertisements</li>
<li>Improve user awareness of online recruitment scams</li>
<li>Provide explainable scam indicators</li>
<li>Recommend trusted employment opportunities</li>
<li>Support safer online job searching</li>
</ul>

</div>
""", unsafe_allow_html=True)

# ---------------- SYSTEM WORKFLOW ----------------
st.markdown("""
<div class='section-card'>

<h3>System Workflow</h3>

<ol>
<li>User submits a job advertisement</li>
<li>Text preprocessing and cleaning</li>
<li>NLP feature extraction</li>
<li>Machine Learning classification</li>
<li>Risk score calculation</li>
<li>Explanation of suspicious indicators</li>
<li>Trusted job recommendation</li>
</ol>

</div>
""", unsafe_allow_html=True)

# ---------------- TECHNOLOGIES ----------------
st.markdown("""
<div class='section-card'>

<h3>Technologies Used</h3>

<ul>
<li>Python</li>
<li>Streamlit</li>
<li>Scikit-learn</li>
<li>Natural Language Processing (NLP)</li>
<li>Machine Learning</li>
<li>Google Translation API</li>
</ul>

</div>
""", unsafe_allow_html=True)

# ---------------- DISCLAIMER ----------------
st.markdown("""
<div class='section-card'>

<h3>Disclaimer</h3>

This system is a decision-support tool and does not guarantee absolute accuracy.  
Users should always verify job opportunities through official company channels before applying.

</div>
""", unsafe_allow_html=True)