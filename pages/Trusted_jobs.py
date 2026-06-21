import streamlit as st
from style import apply_styles
from job_engine import search_jobs

apply_styles()

st.set_page_config(
    page_title="Trusted Job Recommendations",
    layout="wide"
)

st.title("🌍 AI Trusted Job Intelligence System")

st.write("""
Search trusted job opportunities from verified online sources.

The system uses an AI trust scoring engine to rank jobs based on:

✅ Company reputation

✅ Experience matching

✅ Job description quality

✅ Scam indicators

✅ Remote work availability
""")

st.divider()

# ---------------- INPUT ----------------

role = st.text_input(
    "Job Role",
    placeholder="e.g. Cybersecurity Analyst"
)

experience = st.selectbox(
    "Experience Level",
    [
        "Any",
        "Internship",
        "Entry level",
        "Mid level"
    ]
)

location = st.text_input(
    "Location",
    placeholder="Remote, USA, London..."
)

st.divider()

# ---------------- SEARCH ----------------

if st.button("Search Jobs", use_container_width=True):

    if role.strip() == "":
        st.warning("Please enter a job role.")
        st.stop()

    with st.spinner("Searching trusted jobs..."):

        jobs = search_jobs(
            role,
            experience,
            location
        )

    if not jobs:

        st.error("No trusted jobs found.")

    else:

        st.success(f"{len(jobs)} jobs found")

        st.divider()

        for job in jobs:

            if job["score"] >= 80:
                colour = "🟢 Highly Trusted"

            elif job["score"] >= 60:
                colour = "🟡 Medium Trust"

            else:
                colour = "🔴 Low Trust"

            with st.container(border=True):

                st.subheader(job["title"])

                st.write(f"**Company:** {job['company']}")

                st.write(f"**Location:** {job['location']}")

                st.progress(job["score"])

                st.write(f"**Trust Score:** {job['score']}/100")

                st.write(f"**Status:** {colour}")

                # Explain score
                st.markdown("#### AI Explanation")

                if job["score"] >= 80:
                    st.success(
                        "This job has strong trust indicators including a reputable employer and a well-described vacancy."
                    )

                elif job["score"] >= 60:
                    st.info(
                        "This job appears legitimate but should still be verified before applying."
                    )

                else:
                    st.warning(
                        "Some trust indicators are weak. Carefully verify the employer before applying."
                    )

                st.link_button(
                    "Apply Now",
                    job["url"],
                    use_container_width=True
                )

                st.write("")