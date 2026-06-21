import streamlit as st
from style import apply_styles
apply_styles()

st.title("Scam Awareness Guide")

st.write("""
This guide helps you identify common warning signs of fake job advertisements and online recruitment scams.  
Understanding these patterns can help you avoid fraud and protect your personal information.
""")

st.divider()

# ---------------- SECTION 1 ----------------
st.subheader("Common Warning Signs of Job Scams")

st.markdown("""
Job scams often follow recognizable patterns. Watch out for the following red flags:
""")

st.markdown("""
- Requests for upfront payment before hiring or training  
- Unrealistically high salaries for simple tasks  
- Missing or unclear company information  
- Pressure to act immediately without proper evaluation  
- Poor grammar, spelling errors, or suspicious links  
""")

st.divider()

# ---------------- SECTION 2 ----------------
st.subheader("Why These Scams Work")

st.write("""
Scammers often use emotional manipulation such as urgency, excitement, or fear of missing out.  
They target job seekers who are desperate or less experienced, making fake offers appear legitimate.
""")

st.divider()

# ---------------- SECTION 3 ----------------
st.subheader("How to Protect Yourself")

st.markdown("""
- Always verify the company name on official websites  
- Never pay money to get a job  
- Cross-check job postings on trusted platforms  
- Avoid clicking unknown or shortened links  
- Report suspicious job offers when possible  
""")

st.divider()

# ---------------- SECTION 4 ----------------
st.subheader("Golden Rule")

st.info("""
If a job offer sounds too good to be true, it usually is. Always verify before you trust.
""")