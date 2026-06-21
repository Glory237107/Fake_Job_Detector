import requests
import re

# ---------------- ADZUNA API ----------------

APP_ID = "805ed74e"
APP_KEY = "565f0e5a30c5f58358adbda9e48ebf67"
# ---------------- FETCH JOBS FROM ADZUNA ----------------

def fetch_jobs(role, location=""):
    """
    Fetch jobs from the Adzuna API.
    """

    url = "https://api.adzuna.com/v1/api/jobs/us/search/1"

    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "what": role if role else "job",
        "results_per_page": 10
    }

    # Only include location if the user entered one
    if location.strip():
        params["where"] = location

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:
            return response.json().get("results", [])

        return []

    except requests.exceptions.RequestException:
        return []
    # ---------------- NORMALIZE JOB DATA ----------------

def normalize_job(job):
    """
    Converts Adzuna job data into a standard format used throughout the application.
    """

    return {
        "title": job.get("title", "Unknown Job"),
        "company": job.get("company", {}).get("display_name", "Unknown Company"),
        "description": job.get("description", ""),
        "location": job.get("location", {}).get("display_name", "Not Specified"),
        "url": job.get("redirect_url", "#")
    }
# ---------------- TRUST SCORING ENGINE ----------------

def trust_score(job, experience="Any"):
    """
    Computes a trust score (0–100) for a job advertisement.
    """

    title = job["title"].lower()
    company = job["company"].lower()
    description = job["description"].lower()

    score = 50  # Base score

    # ---------------- Trusted Companies ----------------
    trusted_companies = [
        "google",
        "microsoft",
        "amazon",
        "ibm",
        "cisco",
        "oracle",
        "apple",
        "meta",
        "linkedin",
        "intel",
        "deloitte",
        "accenture"
    ]

    if any(company_name in company for company_name in trusted_companies):
        score += 25

    # ---------------- Experience Match ----------------
    if experience == "Internship" and "intern" in title:
        score += 15

    elif experience == "Entry level" and any(word in title for word in ["junior", "entry"]):
        score += 12

    elif experience == "Mid level" and any(word in title for word in ["engineer", "developer", "analyst"]):
        score += 10

    # ---------------- Job Description Quality ----------------
    if len(description) > 400:
        score += 10

    # ---------------- Remote Bonus ----------------
    if "remote" in description or "work from home" in description:
        score += 10

    # ---------------- Scam Penalties ----------------
    scam_keywords = [
        "pay to apply",
        "registration fee",
        "send money",
        "wire transfer",
        "earn $5000",
        "quick money",
        "investment required",
        "crypto investment"
    ]

    if any(keyword in description for keyword in scam_keywords):
        score -= 50

    # ---------------- Clamp Score ----------------
    score = max(0, min(score, 100))

    return score
# ---------------- ROLE EXTRACTION ----------------

def extract_role(text):
    """
    Attempts to identify the job role from the advertisement.
    """

    text = text.lower()

    known_roles = [
        "cybersecurity analyst",
        "security analyst",
        "soc analyst",
        "penetration tester",
        "ethical hacker",
        "software engineer",
        "software developer",
        "python developer",
        "web developer",
        "frontend developer",
        "backend developer",
        "full stack developer",
        "data analyst",
        "data scientist",
        "network engineer",
        "network administrator",
        "system administrator",
        "cloud engineer",
        "devops engineer",
        "business analyst",
        "project manager",
        "graphic designer",
        "ui ux designer",
        "accountant",
        "marketing officer",
        "sales representative",
        "customer support",
        "teacher",
        "nurse"
    ]

    for role in known_roles:
        if role in text:
            return role.title()

    # fallback
    words = text.split()

    for i in range(len(words)-1):
        phrase = words[i] + " " + words[i+1]

        if any(keyword in phrase for keyword in [
            "developer",
            "engineer",
            "analyst",
            "manager",
            "designer",
            "administrator"
        ]):
            return phrase.title()

    return "Job"
# ---------------- EXPERIENCE EXTRACTION ----------------

def extract_experience(text):
    """
    Determines the likely experience level from the advertisement.
    """

    text = text.lower()

    if "intern" in text or "internship" in text:
        return "Internship"

    if any(word in text for word in [
        "entry level",
        "junior",
        "graduate",
        "fresh graduate",
        "no experience"
    ]):
        return "Entry level"

    if any(word in text for word in [
        "mid level",
        "3 years",
        "5 years",
        "experienced"
    ]):
        return "Mid level"

    return "Any"
# ---------------- LOCATION EXTRACTION ----------------

def extract_location(text):
    """
    Attempts to detect the job location.
    """

    text = text.lower()

    locations = [
        "remote",
        "cameroon",
        "yaounde",
        "douala",
        "buea",
        "usa",
        "united states",
        "canada",
        "london",
        "uk",
        "germany",
        "france",
        "nigeria",
        "kenya"
    ]

    for location in locations:
        if location in text:
            return location.title()

    return ""
# ---------------- SEARCH ENGINE ----------------

def search_jobs(role, experience="Any", location=""):
    """
    Fetches, scores and ranks trusted jobs.
    """

    raw_jobs = fetch_jobs(role, location)

    ranked_jobs = []

    for job in raw_jobs:

        job = normalize_job(job)

        job["score"] = trust_score(job, experience)

        ranked_jobs.append(job)

    ranked_jobs.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked_jobs