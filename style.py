import streamlit as st

def apply_styles():

    st.markdown("""
    <style>

    /* ================= BACKGROUND ================= */
    .stApp {
        background: linear-gradient(
            rgba(8,8,12,0.85),
            rgba(8,8,12,0.85)
        ),
        url("https://images.unsplash.com/photo-1521791136064-7986c2920216");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    /* ================= GLOBAL TEXT ================= */
    html, body, [class*="css"] {
        font-size: 22px !important;
        color: white !important;
        font-family: "Segoe UI", sans-serif;
    }

    p, li {
        font-size: 26px !important;
        line-height: 1.6;
        color: white !important;
    }

    /* ================= TITLE ================= */
    .main-title {
        text-align: center;
        font-size: 72px;
        font-weight: 900;
        color: white;
        animation: fadeIn 1.2s ease-in-out;
        letter-spacing: 1px;
    }

    .sub-title {
        text-align: center;
        font-size: 32px;
        color: #cfcfcf;
        margin-bottom: 40px;
    }

    /* ================= FADE IN ================= */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(-25px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* ================= CARD DESIGN ================= */
    .card, .section-card {
        background: rgba(255,255,255,0.07);
        backdrop-filter: blur(14px);
        border-radius: 22px;
        padding: 32px;
        margin: 20px 0;
        border: 1px solid rgba(255,255,255,0.12);
        box-shadow: 0px 6px 25px rgba(0,0,0,0.45);

        transition: all 0.3s ease;
        animation: fadeIn 0.8s ease-in-out;
    }

    /* ================= CARD INTERACTION ================= */
    .card:hover, .section-card:hover {
        transform: translateY(-10px) scale(1.03);
        border: 1px solid rgba(0, 200, 255, 0.35);
        box-shadow: 0px 15px 35px rgba(0,0,0,0.55);
    }

    /* ================= HEADINGS ================= */
    h1, h2, h3 {
        font-size: 36px !important;
        color: white !important;
        font-weight: 700;
    }

    /* ================= SIDEBAR (FINAL UPGRADE) ================= */
    section[data-testid="stSidebar"] {
        background: rgba(0,0,0,0.65);
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    /* Sidebar text spacing */
    section[data-testid="stSidebar"] * {
        font-size: 20px !important;
        color: #eaeaea !important;
    }

    /* ================= BUTTONS ================= */
    button {
        border-radius: 10px !important;
        transition: 0.2s ease-in-out !important;
    }

    button:hover {
        transform: scale(1.03);
    }

    </style>
    """, unsafe_allow_html=True)