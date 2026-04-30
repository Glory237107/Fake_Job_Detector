import streamlit as st
import pickle
import re

# ---------------- LOAD MODEL ----------------
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# ---------------- CLEAN TEXT ----------------
def clean_text(text):
    text = str(text)
    text = re.sub(r'<.*?>', '', text)
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# ---------------- EXPLANATION FUNCTION ----------------
def explain_job(text):
    reasons = []
    text_lower = text.lower()

    if any(word in text_lower for word in ["urgent", "immediately", "hurry", "fast"]):
        reasons.append("Urgency/pressure language detected")

    if any(word in text_lower for word in ["pay", "fee", "payment", "deposit", "registration fee"]):
        reasons.append("Requests for payment (strong scam indicator)")

    if "$" in text_lower or "salary" in text_lower:
        reasons.append("Unusual or unrealistic salary references")

    if any(word in text_lower for word in ["no experience", "anyone can apply", "no skills required"]):
        reasons.append("Very low qualification requirements")

    if "work from home" in text_lower:
        reasons.append("Remote job offer (commonly exploited in scams)")

    if len(reasons) == 0:
        return "No strong suspicious indicators detected"

    return " | ".join(reasons)

# ---------------- JOB RECOMMENDATIONS ----------------
def recommend_jobs():
    return [
        "Cybersecurity Analyst - Entry Level",
        "SOC Analyst Internship",
        "GRC Analyst Trainee Program",
        "IT Support Specialist (Junior Role)",
        "Network Security Intern Position"
    ]

# ---------------- UI ----------------
st.set_page_config(page_title="Fake Job Detector", page_icon="", layout="centered")

st.title(" AI Fake Job Detection System")
st.write("Paste a job description below to analyze if it is real or fake")

job_text = st.text_area("Job Description")

# ---------------- PREDICTION ----------------
if st.button("Check Job"):

    if job_text.strip() == "":
        st.warning("Please enter a job description first.")
    else:

        # preprocess
        cleaned = clean_text(job_text)
        vect = vectorizer.transform([cleaned])

        # prediction + probability (confidence)
        prediction = model.predict(vect)[0]

        if hasattr(model, "predict_proba"):
            confidence = model.predict_proba(vect)[0].max() * 100
        else:
            confidence = None

        # explanation
        explanation = explain_job(job_text)

        # ---------------- RESULT ----------------
        st.subheader(" Result")

        if prediction == 1:
            st.error(" This job is LIKELY FAKE")

            st.write(f"Confidence: {confidence:.2f}%") if confidence else None

            st.subheader(" Safe Job Recommendations")
            for job in recommend_jobs():
                st.write("✔", job)

        else:
            st.success(" This job is LIKELY REAL")
            st.write(f"Confidence: {confidence:.2f}%") if confidence else None

        # ---------------- EXPLANATION ----------------
        st.subheader(" Explanation")
        st.write(explanation)