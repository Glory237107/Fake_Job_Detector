import streamlit as st
import pickle
import re
import numpy as np
import requests

from bs4 import BeautifulSoup
from googletrans import Translator

from style import apply_styles

# NEW IMPORTS
from job_engine import (
    extract_role,
    extract_experience,
    extract_location,
    search_jobs
)
from security import verify_integrity

apply_styles()
# ---------------- VERIFY FILE INTEGRITY ----------------
verify_integrity()

# ---------------- LOAD MODEL ----------------
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

translator = Translator()

# ---------------- URL TEXT EXTRACTION ----------------
def extract_text_from_url(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code != 200:
            return ""

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator=" ")
        text = re.sub(r"\s+", " ", text).strip()

        return text

    except:
        return ""


# ---------------- TEXT CLEANING ----------------
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


# ---------------- TRANSLATION ----------------
def translate_to_english(text):
    if not text.strip():
        return "", "empty"

    try:
        detected = translator.detect(text)

        if detected.lang != "en":
            translated = translator.translate(text, dest="en")
            return translated.text, detected.lang

        return text, "en"

    except:
        return text, "unknown"


# ---------------- RULE SCORING ----------------
def scam_score(text):
    keywords = [
        "urgent",
        "hurry",
        "fee",
        "payment",
        "deposit",
        "registration",
        "earn money",
        "easy money",
        "no experience",
        "work from home",
        "quick cash"
    ]

    text = text.lower()

    return sum(1 for keyword in keywords if keyword in text)


# ---------------- EXPLAIN PREDICTION ----------------
def explain_job(text):
    reasons = []

    text = text.lower()

    if any(word in text for word in ["urgent", "hurry"]):
        reasons.append("Urgency pressure detected.")

    if any(word in text for word in ["fee", "payment", "deposit", "registration"]):
        reasons.append("The job requests money or payment.")

    if any(word in text for word in ["earn money", "easy money", "quick cash"]):
        reasons.append("The advertisement promises unrealistic earnings.")

    if "no experience" in text:
        reasons.append("Very low qualification requirements.")

    if "work from home" in text:
        reasons.append("Remote work claim (verify legitimacy).")

    if not reasons:
        reasons.append("No strong suspicious indicators detected.")

    return reasons

# ---------------- RISK MODEL ----------------
def compute_risk(ml_confidence, rule_score):
    risk = (ml_confidence * 0.7) + (rule_score * 8)
    return max(0, min(100, risk))


# ---------------- UI ----------------
st.title("Job Advertisement Analyzer")

st.write("""
Detect fake job advertisements using Machine Learning + NLP + rule-based analysis.
Supports both TEXT and URL input.
""")

job_url = st.text_input("Job Advertisement URL (optional)", key="job_url")
job_text = st.text_area("Paste Job Advertisement", height=250, key="job_text")


# ---------------- ANALYSIS ----------------
if st.button("Analyze Advertisement"):

    content = ""

    if job_text.strip():
        content = job_text

    elif job_url.strip():
        st.info("Extracting content from URL...")
        content = extract_text_from_url(job_url)

        if not content:
            st.error("Failed to extract content from URL. Try pasting text instead.")
            st.stop()

    else:
        st.warning("Please enter a job advertisement or URL.")
        st.stop()

    with st.spinner("Analyzing content..."):

        translated_text, lang = translate_to_english(content)
        cleaned = clean_text(translated_text)

        vector = vectorizer.transform([cleaned])
        prediction = model.predict(vector)[0]

        if hasattr(model, "predict_proba"):
            ml_confidence = float(np.max(model.predict_proba(vector))) * 100
        else:
            ml_confidence = 60

        rule_score = scam_score(translated_text) * 10
        risk = compute_risk(ml_confidence, rule_score)

        if risk >= 70:
            risk_level = "High Risk"
        elif risk >= 40:
            risk_level = "Medium Risk"
        else:
            risk_level = "Low Risk"

        verdict = "FAKE" if prediction == 1 or risk >= 70 else "REAL"

        # ---------------- AUTOMATIC JOB INFORMATION EXTRACTION ----------------
        detected_role = extract_role(translated_text)
        detected_experience = extract_experience(translated_text)
        detected_location = extract_location(translated_text)

    # ---------------- OUTPUT ----------------
    st.subheader("Analysis Result")

    st.progress(int(risk))

    if verdict == "FAKE":
        st.error("Potentially Fraudulent Job Advertisement")
    else:
        st.success("Likely Genuine Job Advertisement")

    st.write(f"**Risk Level:** {risk_level}")
    st.write(f"**Overall Verdict:** {verdict}")
    st.write(f"**ML Confidence:** {ml_confidence:.2f}%")

    st.subheader("Suspicious Indicators")

    indicators = explain_job(translated_text)

    for item in indicators:
        st.write("- " + item)

    # ---------------- JOB RECOMMENDATIONS ----------------
    st.markdown("---")
    st.subheader("Recommended Trusted Jobs")

    with st.spinner("Searching for trusted jobs..."):

        recommended_jobs = search_jobs(
            detected_role,
            detected_experience,
            detected_location
        )

    if recommended_jobs:

        for job in recommended_jobs[:5]:

            status = (
                "🟢 Highly Trusted" if job["score"] >= 80 else
                "🟡 Medium Trust" if job["score"] >= 60 else
                "🔴 Low Trust"
            )

            with st.container(border=True):

                st.markdown(f"### {job['title']}")
                st.write(f"**Company:** {job['company']}")
                st.write(f"**Location:** {job['location']}")
                st.write(f"**Trust Score:** {job['score']}/100")
                st.write(f"**Status:** {status}")

                st.link_button(
                    "Apply Now",
                    job["url"],
                    use_container_width=True
                )

    else:
        st.info("No trusted jobs were found for the detected job role.")