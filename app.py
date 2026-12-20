
# ============================================================
# APPMARKET INTELLIGENCE
# Google Play Store Market & Sentiment Analytics
# Version 3.0.0
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import io
import html
import streamlit.components.v1 as components
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AppMarket Intelligence",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# THEME
# ============================================================


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #060B08;
    --panel: rgba(14, 28, 19, .82);
    --panel2: #101F15;
    --green: #55DF87;
    --green2: #9BFFB7;
    --muted: #91AB99;
    --border: rgba(85, 223, 135, .20);
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: var(--bg);
    background-image:
        radial-gradient(ellipse at 10% 0%, rgba(40, 180, 90, .15), transparent 35%),
        radial-gradient(ellipse at 90% 15%, rgba(0, 190, 120, .10), transparent 30%),
        linear-gradient(rgba(85,223,135,.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(85,223,135,.025) 1px, transparent 1px);
    background-size: auto, auto, 38px 38px, 38px 38px;
    color: #E8F7EC;
}

.block-container {
    max-width: 1550px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0C1710, #08100B);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] > div:first-child {
    background: transparent;
}

.hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 85% 20%, rgba(85,223,135,.13), transparent 32%),
        linear-gradient(125deg, #12281A, #08120C 75%);
    border: 1px solid rgba(85,223,135,.35);
    border-radius: 24px;
    padding: 42px;
    margin-bottom: 28px;
    box-shadow:
        0 0 35px rgba(35, 180, 90, .08),
        inset 0 0 35px rgba(85,223,135,.025);
}

.hero::after {
    content: "";
    position: absolute;
    width: 250px;
    height: 250px;
    right: -100px;
    bottom: -150px;
    border: 1px solid rgba(85,223,135,.25);
    border-radius: 50%;
    box-shadow:
        0 0 0 25px rgba(85,223,135,.025),
        0 0 0 55px rgba(85,223,135,.02);
    pointer-events: none;
}

.hero-tag {
    color: var(--green);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
}

.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(40px, 6vw, 68px);
    color: #F1FFF5;
    margin: 13px 0;
    letter-spacing: -2px;
    text-shadow: 0 0 30px rgba(85,223,135,.12);
}

.hero h1 span {
    color: var(--green);
    text-shadow: 0 0 25px rgba(85,223,135,.45);
}

.hero p {
    color: #A9C5B1;
    max-width: 780px;
    line-height: 1.8;
    font-size: 15px;
}

.hero-chip {
    display: inline-block;
    margin: 9px 7px 0 0;
    padding: 8px 14px;
    border-radius: 30px;
    border: 1px solid rgba(85,223,135,.25);
    color: #BDF5CC;
    background: rgba(85,223,135,.07);
    font-size: 12px;
    backdrop-filter: blur(10px);
}

.section-heading {
    color: #E7F8EB;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 23px;
    font-weight: 700;
    margin: 26px 0 14px;
    letter-spacing: -.5px;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(20,42,28,.95), rgba(9,20,13,.95));
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 19px;
    box-shadow: 0 8px 25px rgba(0,0,0,.15);
    transition: all .25s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: rgba(85,223,135,.65);
    box-shadow: 0 0 22px rgba(85,223,135,.10);
    transform: translateY(-3px);
}

div[data-testid="stMetricLabel"] {
    color: #A8C0AE;
}

div[data-testid="stMetricValue"] {
    color: var(--green);
    font-family: 'Space Grotesk', sans-serif;
    text-shadow: 0 0 15px rgba(85,223,135,.15);
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(11, 24, 15, .9);
    padding: 9px;
    border: 1px solid var(--border);
    border-radius: 14px;
    flex-wrap: wrap;
}

.stTabs [data-baseweb="tab"] {
    color: #A8C0AE;
    border-radius: 9px;
    padding: 10px 15px;
    transition: .2s ease;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #1A4228, #153321);
    color: #83F5A5;
    box-shadow: inset 0 0 0 1px rgba(85,223,135,.2);
}

.stButton button, .stDownloadButton button {
    background: linear-gradient(135deg, #17472A, #10331D);
    color: #E8FFEE;
    border: 1px solid #397D4C;
    border-radius: 10px;
    font-weight: 600;
    transition: all .25s ease;
}

.stButton button:hover, .stDownloadButton button:hover {
    background: linear-gradient(135deg, #24683B, #174B2B);
    border-color: var(--green);
    color: white;
    box-shadow: 0 0 18px rgba(85,223,135,.18);
    transform: translateY(-2px);
}

.stTextInput input,
.stSelectbox div[data-baseweb="select"],
.stMultiSelect div[data-baseweb="select"] {
    background-color: #101E15;
    border-color: #294C34;
    border-radius: 10px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 13px;
    overflow: hidden;
}

[data-testid="stAlert"] {
    border-radius: 12px;
    border: 1px solid var(--border);
}

hr {
    border-color: rgba(85,223,135,.15);
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif;
}

[data-testid="stCaptionContainer"] {
    color: var(--muted);
}


/* FUTURISTIC SYSTEM STATUS PANEL */

.system-panel {
    position: relative;
    overflow: hidden;
    padding: 23px;
    margin: 20px 0 28px;
    border: 1px solid rgba(85,223,135,.25);
    border-radius: 18px;
    background:
        radial-gradient(circle at 90% 0%,
        rgba(85,223,135,.10), transparent 35%),
        linear-gradient(135deg,#102219,#09140d);
    box-shadow: 0 12px 35px rgba(0,0,0,.18);
}

.system-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
    flex-wrap: wrap;
    margin-bottom: 22px;
}

.system-eyebrow {
    color: #55DF87;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
}

.system-title {
    color: #E8F7EC;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 20px;
    font-weight: 700;
    margin-top: 5px;
}

.system-online {
    padding: 8px 13px;
    border: 1px solid rgba(85,223,135,.35);
    border-radius: 30px;
    background: rgba(85,223,135,.08);
    color: #7CF5A0;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
}

.system-online span {
    display: inline-block;
    width: 7px;
    height: 7px;
    margin-right: 6px;
    border-radius: 50%;
    background: #55DF87;
    box-shadow: 0 0 10px #55DF87;
    animation: systemPulse 1.5s infinite;
}

.system-grid {
    display: grid;
    grid-template-columns: repeat(4,minmax(0,1fr));
    gap: 12px;
}

.system-item {
    padding: 15px;
    background: rgba(0,0,0,.18);
    border: 1px solid rgba(85,223,135,.13);
    border-radius: 12px;
}

.system-label {
    color: #91AB99;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 10px;
}

.system-value {
    color: #E8F7EC;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 17px;
    font-weight: 700;
    overflow-wrap: anywhere;
}

.system-check {
    color: #55DF87;
    font-size: 12px;
}

.system-detail {
    color: #789582;
    font-size: 9px;
    letter-spacing: .7px;
    margin-top: 7px;
}

@keyframes systemPulse {
    50% { opacity: .35; }
}

@media(max-width: 768px) {
    .system-grid {
        grid-template-columns: repeat(2,minmax(0,1fr));
    }

    .system-panel {
        padding: 17px;
    }
}


@media (max-width: 768px) {
    .hero {
        padding: 25px 20px;
        border-radius: 18px;
    }

    .hero h1 {
        letter-spacing: -1px;
    }

    .hero-chip {
        margin: 5px 3px;
    }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: .01ms !important;
        transition-duration: .01ms !important;
    }
}


/* ADVANCED APPLICATION EXPLORER */

.app-explorer-card {
    min-height: 220px;
    padding: 19px;
    margin: 5px 0 14px;
    border: 1px solid rgba(85,223,135,.22);
    border-radius: 16px;
    background:
        radial-gradient(circle at 100% 0%,
        rgba(85,223,135,.10), transparent 42%),
        linear-gradient(145deg,#13271a,#0a150e);
    transition: all .25s ease;
    box-shadow: 0 8px 22px rgba(0,0,0,.15);
}

.app-explorer-card:hover {
    transform: translateY(-4px);
    border-color: #55DF87;
    box-shadow: 0 0 22px rgba(85,223,135,.13);
}

.app-card-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 18px;
}

.app-icon {
    width: 38px;
    height: 38px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 11px;
    color: #082010;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: .5px;
    background: linear-gradient(135deg,#9BFFB7,#35C96A);
    box-shadow: 0 0 15px rgba(85,223,135,.2);
}

.app-type {
    color: #75E99A;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1px;
    padding: 6px 9px;
    border: 1px solid rgba(85,223,135,.2);
    border-radius: 20px;
    background: rgba(85,223,135,.06);
}

.app-card-name {
    color: #F0FFF3;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 17px;
    font-weight: 700;
    overflow-wrap: anywhere;
}

.app-card-category {
    color: #91AB99;
    font-size: 10px;
    margin-top: 5px;
    min-height: 16px;
}

.app-card-rating {
    color: #9BFFB7;
    font-size: 13px;
    font-weight: 700;
    margin-top: 15px;
}

.app-card-divider {
    height: 1px;
    margin: 15px 0;
    background: rgba(85,223,135,.13);
}

.app-card-stats {
    display: grid;
    grid-template-columns: repeat(3,minmax(0,1fr));
    gap: 7px;
}

.app-stat-label {
    color: #789582;
    font-size: 8px;
    font-weight: 700;
    letter-spacing: .7px;
}

.app-stat-value {
    color: #DDF9E4;
    font-size: 12px;
    font-weight: 700;
    margin-top: 5px;
    overflow-wrap: anywhere;
}


</style>
""", unsafe_allow_html=True)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def format_number(number):
    if pd.isna(number):
        return "N/A"

    if number >= 1_000_000_000:
        return f"{number / 1_000_000_000:.2f}B"

    if number >= 1_000_000:
        return f"{number / 1_000_000:.2f}M"

    if number >= 1_000:
        return f"{number / 1_000:.1f}K"

    return f"{number:,.0f}"


def classify_sentiment(score):
    if score >= 0.05:
        return "Positive"
    if score <= -0.05:
        return "Negative"
    return "Neutral"


def style_chart(fig, height=400):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#c6d9cc"),
        title_font=dict(
            family="Space Grotesk",
            size=18,
            color="#eaffef"
        ),
        height=height,
        margin=dict(l=20, r=20, t=60, b=25),
        hoverlabel=dict(
            bgcolor="#14251a",
            font_color="#eaffef"
        )
    )
    return fig


# ============================================================
# FUTURISTIC DASHBOARD COMPONENTS
# ============================================================

def render_animated_kpis(items, columns=4):
    """
    Render animated KPI cards.
    Each item: label, value, decimals, suffix.
    """

    cards_html = ""

    for item in items:
        label = html.escape(str(item["label"]))
        value = float(item["value"])
        decimals = int(item.get("decimals", 0))
        suffix = html.escape(str(item.get("suffix", "")))

        cards_html += f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value"
                 data-target="{value}"
                 data-decimals="{decimals}"
                 data-suffix="{suffix}">
                0
            </div>
            <div class="kpi-indicator">
                <span class="kpi-dot"></span>
                LIVE ANALYTICS
            </div>
        </div>
        """

    component_html = f"""
    <html>
    <head>
    <style>
        * {{ box-sizing: border-box; }}

        body {{
            margin: 0;
            background: transparent;
            font-family: Arial, sans-serif;
            color: #E8F7EC;
        }}

        .kpi-grid {{
            display: grid;
            grid-template-columns: repeat({columns}, minmax(0, 1fr));
            gap: 12px;
            padding: 4px 2px 12px;
        }}

        .kpi-card {{
            min-width: 0;
            padding: 19px 16px;
            border-radius: 15px;
            border: 1px solid rgba(85,223,135,.25);
            background:
                radial-gradient(circle at 90% 0%,
                rgba(85,223,135,.12), transparent 55%),
                linear-gradient(145deg,#14291b,#09140d);
            box-shadow: 0 8px 22px rgba(0,0,0,.18);
            transition: .25s ease;
            animation: cardIn .65s ease both;
        }}

        .kpi-card:hover {{
            border-color: #55DF87;
            transform: translateY(-3px);
            box-shadow: 0 0 20px rgba(85,223,135,.13);
        }}

        .kpi-label {{
            color: #A8C0AE;
            font-size: 12px;
            font-weight: 600;
            min-height: 30px;
            line-height: 1.5;
        }}

        .kpi-value {{
            color: #72F29A;
            font-size: clamp(20px, 2.5vw, 30px);
            font-weight: 700;
            margin: 8px 0;
            letter-spacing: -.8px;
            overflow-wrap: anywhere;
            text-shadow: 0 0 14px rgba(85,223,135,.2);
        }}

        .kpi-indicator {{
            color: #789582;
            font-size: 9px;
            letter-spacing: 1.4px;
            font-weight: 700;
        }}

        .kpi-dot {{
            display: inline-block;
            width: 6px;
            height: 6px;
            border-radius: 50%;
            background: #55DF87;
            margin-right: 5px;
            box-shadow: 0 0 8px #55DF87;
            animation: pulse 1.5s infinite;
        }}

        @keyframes pulse {{
            0%,100% {{ opacity: 1; }}
            50% {{ opacity: .35; }}
        }}

        @keyframes cardIn {{
            from {{ opacity: 0; transform: translateY(12px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        @media(max-width: 650px) {{
            .kpi-grid {{
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }}
        }}

        @media(prefers-reduced-motion: reduce) {{
            *, *::before, *::after {{
                animation: none !important;
                transition: none !important;
            }}
        }}
    </style>
    </head>

    <body>
        <div class="kpi-grid">
            {cards_html}
        </div>

        <script>
            document.querySelectorAll(".kpi-value").forEach((element) => {{
                const target = Number(element.dataset.target);
                const decimals = Number(element.dataset.decimals);
                const suffix = element.dataset.suffix || "";
                const duration = 1300;
                const start = performance.now();

                function animate(now) {{
                    const progress = Math.min((now - start) / duration, 1);
                    const eased = 1 - Math.pow(1 - progress, 3);
                    const current = target * eased;

                    element.textContent =
                        current.toLocaleString("en-US", {{
                            maximumFractionDigits: decimals,
                            minimumFractionDigits: decimals
                        }}) + suffix;

                    if (progress < 1) {{
                        requestAnimationFrame(animate);
                    }}
                }}

                requestAnimationFrame(animate);
            }});
        </script>
    </body>
    </html>
    """

    components.html(
        component_html,
        height=145 if columns <= 4 else 270,
        scrolling=False
    )


def render_system_status(data_mode, apps, reviews):
    """Display the current dashboard and dataset processing status."""

    source_name = (
        "DEMO DATASET" if data_mode == "Sample Data"
        else "CUSTOM DATASET"
    )

    source_color = "#55DF87"
    app_count = len(apps)
    review_count = len(reviews)

    st.markdown(
        f"""
        <div class="system-panel">
            <div class="system-header">
                <div>
                    <div class="system-eyebrow">
                        SYSTEM MONITOR / APPMARKET CORE
                    </div>
                    <div class="system-title">
                        Intelligence System Status
                    </div>
                </div>
                <div class="system-online">
                    <span></span> OPERATIONAL
                </div>
            </div>

            <div class="system-grid">

                <div class="system-item">
                    <div class="system-label">DATA CONNECTION</div>
                    <div class="system-value">
                        <span class="system-check">●</span> CONNECTED
                    </div>
                    <div class="system-detail">{source_name}</div>
                </div>

                <div class="system-item">
                    <div class="system-label">SENTIMENT ENGINE</div>
                    <div class="system-value">
                        <span class="system-check">●</span> ACTIVE
                    </div>
                    <div class="system-detail">VADER NLP PROCESSOR</div>
                </div>

                <div class="system-item">
                    <div class="system-label">APPLICATION RECORDS</div>
                    <div class="system-value">{app_count:,}</div>
                    <div class="system-detail">RECORDS AVAILABLE</div>
                </div>

                <div class="system-item">
                    <div class="system-label">REVIEW RECORDS</div>
                    <div class="system-value">{review_count:,}</div>
                    <div class="system-detail">RECORDS AVAILABLE</div>
                </div>

            </div>
        </div>
        """,
        unsafe_allow_html=True
    )



# ============================================================
# SAMPLE DATA GENERATOR
# ============================================================

@st.cache_data(show_spinner=False)
def create_sample_data():

    sample_apps = [
        ("FitTrack Pro", "HEALTH_AND_FITNESS", 4.7, 125000, 5000000, 0, "Free"),
        ("Money Manager", "FINANCE", 4.5, 98000, 2000000, 2.99, "Paid"),
        ("Photo Studio", "PHOTOGRAPHY", 4.2, 210000, 10000000, 0, "Free"),
        ("LearnHub", "EDUCATION", 4.6, 175000, 5000000, 0, "Free"),
        ("TravelMate", "TRAVEL_AND_LOCAL", 3.9, 45000, 1000000, 1.99, "Paid"),
        ("Food Express", "FOOD_AND_DRINK", 4.1, 85000, 5000000, 0, "Free"),
        ("Puzzle World", "GAME", 4.4, 350000, 50000000, 0, "Free"),
        ("Secure Vault", "TOOLS", 4.8, 75000, 1000000, 3.99, "Paid"),
        ("Daily News", "NEWS_AND_MAGAZINES", 3.8, 62000, 2000000, 0, "Free"),
        ("Music Flow", "MUSIC_AND_AUDIO", 4.3, 190000, 10000000, 0, "Free"),
        ("Home Design 3D", "HOUSE_AND_HOME", 4.2, 48000, 1000000, 2.49, "Paid"),
        ("Quick Notes", "PRODUCTIVITY", 4.6, 145000, 5000000, 0, "Free"),
        ("Kids Learning", "FAMILY", 4.5, 92000, 2000000, 0, "Free"),
        ("Weather Now", "WEATHER", 4.0, 67000, 1000000, 0, "Free"),
        ("Business Planner", "BUSINESS", 4.1, 32000, 500000, 4.99, "Paid"),
        ("Social Connect", "SOCIAL", 3.7, 280000, 10000000, 0, "Free"),
        ("Language Master", "EDUCATION", 4.7, 115000, 5000000, 1.99, "Paid"),
        ("Fitness Coach", "HEALTH_AND_FITNESS", 4.4, 88000, 2000000, 0, "Free"),
        ("Shopping Central", "SHOPPING", 4.0, 155000, 5000000, 0, "Free"),
        ("Smart Scanner", "TOOLS", 4.3, 72000, 1000000, 0, "Free"),
        ("Movie Finder", "ENTERTAINMENT", 4.2, 53000, 1000000, 0, "Free"),
        ("Task Master", "PRODUCTIVITY", 4.5, 112000, 2000000, 0, "Free"),
        ("Photo Editor Plus", "PHOTOGRAPHY", 4.1, 230000, 10000000, 1.99, "Paid"),
        ("City Navigator", "MAPS_AND_NAVIGATION", 3.9, 41000, 1000000, 0, "Free"),
    ]

    apps = pd.DataFrame(
        sample_apps,
        columns=[
            "App", "Category", "Rating", "Reviews",
            "Installs", "Price", "Type"
        ]
    )

    positive_reviews = [
        "Excellent application, very useful and easy to use!",
        "I love this app. Great features and smooth performance.",
        "Amazing experience. Highly recommended!",
        "Very helpful application. Works perfectly.",
        "Fantastic app with a clean and simple interface.",
        "Great experience and excellent customer support.",
        "Really useful features. I am very satisfied.",
        "Wonderful application. It saves me a lot of time.",
        "Brilliant design and very easy to navigate.",
        "This app works great. I would definitely recommend it.",
        "Very good quality and impressive performance.",
        "I am happy with this application. Great work!"
    ]

    negative_reviews = [
        "Very disappointing. The application crashes frequently.",
        "Too many problems and bugs. Needs improvement.",
        "Not working properly after the latest update.",
        "Poor experience. The app is slow and frustrating.",
        "I am unhappy with the performance.",
        "The application keeps freezing. Very annoying.",
        "Not worth the price. Expected much better.",
        "Difficult to use and full of unnecessary problems.",
        "The latest version is terrible.",
        "Very slow loading. Please fix these issues.",
        "Bad experience. I cannot recommend this app.",
        "Features are broken and customer support is poor."
    ]

    neutral_reviews = [
        "The application is okay but could be better.",
        "Average experience. Some features work well.",
        "It does the basic job. Nothing special.",
        "The app is usable but needs more features.",
        "Not bad, but there is room for improvement.",
        "Performance is acceptable for everyday use.",
        "Some features are useful while others need work.",
        "It is a decent application overall.",
        "The interface is simple and functionality is average.",
        "Works as expected, although improvements are needed.",
        "An ordinary app with standard features.",
        "The experience is neither great nor terrible."
    ]

    review_records = []

    for app_index, app_name in enumerate(apps["App"]):

        for review_index in range(12):

            group = (app_index + review_index) % 3

            if group == 0:
                text = positive_reviews[
                    (app_index + review_index) % len(positive_reviews)
                ]
            elif group == 1:
                text = negative_reviews[
                    (app_index + review_index) % len(negative_reviews)
                ]
            else:
                text = neutral_reviews[
                    (app_index + review_index) % len(neutral_reviews)
                ]

            review_records.append({
                "App": app_name,
                "Translated_Review": text
            })

    reviews = pd.DataFrame(review_records)

    return apps, reviews


# ============================================================
# DATA PROCESSING
# ============================================================

@st.cache_data(show_spinner=False)
def load_apps(file_bytes):

    df = pd.read_csv(
        io.BytesIO(file_bytes),
        encoding="utf-8",
        on_bad_lines="skip"
    )

    required = ["App", "Category", "Reviews", "Installs", "Price"]
    missing = [col for col in required if col not in df.columns]

    if missing:
        raise ValueError(
            "Apps dataset is missing columns: " + ", ".join(missing)
        )

    df = df.drop_duplicates()
    df = df.dropna(subset=["App", "Category"])

    df["App"] = df["App"].astype(str).str.strip()
    df["Category"] = df["Category"].astype(str).str.strip()

    if "Rating" not in df.columns:
        df["Rating"] = np.nan

    df["Rating"] = pd.to_numeric(
        df["Rating"], errors="coerce"
    )

    df.loc[~df["Rating"].between(1, 5), "Rating"] = np.nan

    df["Reviews"] = pd.to_numeric(
        df["Reviews"].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

    df["Installs"] = pd.to_numeric(
        df["Installs"].astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("+", "", regex=False),
        errors="coerce"
    )

    df["Price"] = pd.to_numeric(
        df["Price"].astype(str)
        .str.replace("$", "", regex=False),
        errors="coerce"
    )

    df = df.dropna(subset=["Reviews", "Installs", "Price"])

    df = df[
        (df["Reviews"] >= 0) &
        (df["Installs"] >= 0) &
        (df["Price"] >= 0)
    ].copy()

    # Correct Type handling: no ndarray passed to fillna.
    if "Type" not in df.columns:
        df["Type"] = np.where(df["Price"] > 0, "Paid", "Free")
    else:
        df["Type"] = df["Type"].fillna("").astype(str).str.strip()
        invalid_type = ~df["Type"].str.lower().isin(["free", "paid"])
        df.loc[invalid_type, "Type"] = np.where(
            df.loc[invalid_type, "Price"] > 0,
            "Paid",
            "Free"
        )

    df["Type"] = df["Type"].str.title()

    df = df.sort_values(
        "Reviews", ascending=False
    ).drop_duplicates(
        subset=["App"], keep="first"
    )

    return df.reset_index(drop=True)


@st.cache_data(show_spinner=False)
def load_reviews(file_bytes):

    df = pd.read_csv(
        io.BytesIO(file_bytes),
        encoding="utf-8",
        on_bad_lines="skip"
    )

    required = ["App", "Translated_Review"]
    missing = [col for col in required if col not in df.columns]

    if missing:
        raise ValueError(
            "Reviews dataset is missing columns: " + ", ".join(missing)
        )

    df = df.drop_duplicates()
    df = df.dropna(subset=["App", "Translated_Review"])

    df["App"] = df["App"].astype(str).str.strip()
    df["Translated_Review"] = (
        df["Translated_Review"].astype(str).str.strip()
    )

    df = df[df["Translated_Review"].str.len() > 0].copy()

    return df.reset_index(drop=True)


@st.cache_data(show_spinner=False)
def calculate_sentiment(review_texts):

    analyzer = SentimentIntensityAnalyzer()

    return [
        analyzer.polarity_scores(str(text))["compound"]
        for text in review_texts
    ]


# ============================================================
# HEADER
# ============================================================

st.html("""
<div class="hero">
    <div class="hero-tag">✦ GOOGLE PLAY STORE MARKET INTELLIGENCE</div>
    <h1>AppMarket<span>.</span></h1>
    <p>
        Decode the mobile application market. Explore application
        popularity, ratings, pricing and customer sentiment.
        Turn raw data into meaningful business intelligence.
    </p>
    <div>
        <span class="hero-chip">✦ Market Analytics</span>
        <span class="hero-chip">◈ Sentiment Intelligence</span>
        <span class="hero-chip">⌁ Interactive Visualization</span>
        <span class="hero-chip">● Business Insights</span>
    </div>
</div>
""")


# ============================================================
# SIDEBAR — DATA SOURCE
# ============================================================

with st.sidebar:

    st.markdown("## 📱 AppMarket")
    st.caption("INTELLIGENCE WORKSPACE")
    st.divider()

    st.markdown("### 🗂️ Data Source")

    data_mode = st.radio(
        "Choose how to explore the dashboard",
        ["Sample Data", "Upload Your Own Data"],
        index=0,
        help="Sample Data opens a demonstration dashboard without uploading files."
    )

    apps_file = None
    reviews_file = None

    if data_mode == "Upload Your Own Data":

        st.markdown("### 📂 Dataset Upload")

        apps_file = st.file_uploader(
            "Google Play Store Apps CSV",
            type=["csv"],
            key="apps_upload"
        )

        reviews_file = st.file_uploader(
            "Google Play Store Reviews CSV",
            type=["csv"],
            key="reviews_upload"
        )

    else:
        st.success("Sample dataset selected")
        st.caption("24 demonstration applications and 288 sample reviews.")

    st.divider()

    st.markdown("### ⚙️ Workspace")
    st.caption("Analysis Engine")
    st.success("Ready for analysis")
    st.caption("Sentiment Engine")
    st.info("VADER NLP")
    st.caption("Dashboard Version")
    st.write("3.0.0")

    st.divider()
    st.caption("APPMARKET INTELLIGENCE | DATA ANALYTICS")


# ============================================================
# LOAD SELECTED DATA
# ============================================================

if data_mode == "Sample Data":

    with st.spinner("Loading AppMarket demonstration data..."):
        apps, reviews = create_sample_data()

    demo_mode = True

else:

    if apps_file is None or reviews_file is None:

        st.html("""
        <div style="
            text-align:center;
            padding:55px 25px;
            margin:25px 0;
            background:linear-gradient(145deg,#0b1710,#101e15);
            border:1px solid rgba(101,233,144,.2);
            border-radius:20px;
        ">
            <div style="font-size:55px;margin-bottom:18px;">📊</div>
            <h2 style="color:#eaffef;">Welcome to AppMarket Intelligence</h2>
            <p style="
                color:#a9c3af;
                max-width:650px;
                margin:auto;
                line-height:1.8;
            ">
                Upload both Google Play Store CSV datasets using the sidebar
                to activate your analytics workspace.
            </p>
            <div style="
                display:inline-block;
                margin-top:25px;
                padding:10px 18px;
                border-radius:30px;
                background:rgba(101,233,144,.08);
                border:1px solid rgba(101,233,144,.2);
                color:#65e990;
            ">
                ● WAITING FOR DATASETS
            </div>
        </div>
        """)

        st.stop()

    try:

        with st.spinner("Preparing your analytics workspace..."):
            apps = load_apps(apps_file.getvalue())
            reviews = load_reviews(reviews_file.getvalue())

        if apps.empty:
            st.error("No valid application records were found.")
            st.stop()

        if reviews.empty:
            st.error("No valid customer reviews were found.")
            st.stop()

    except Exception as error:
        st.error(f"Unable to process datasets: {error}")
        st.stop()

    demo_mode = False


# ============================================================
# SENTIMENT PROCESSING
# ============================================================

reviews["VADER_Score"] = calculate_sentiment(
    tuple(reviews["Translated_Review"].astype(str))
)

reviews["Sentiment"] = reviews["VADER_Score"].apply(
    classify_sentiment
)


# ============================================================
# DEMO DATA NOTICE
# ============================================================

if demo_mode:
    st.info(
        "🎓 **DEMO DATA MODE:** You are exploring illustrative sample "
        "applications and generated sample reviews. These are not official "
        "Google Play Store records or real customer opinions."
    )


# ============================================================
# SYSTEM STATUS MONITOR
# ============================================================

render_system_status(data_mode, apps, reviews)

# ============================================================
# SMART FILTERS
# ============================================================

with st.sidebar:

    st.divider()
    st.markdown("### 🎛️ Smart Filters")

    categories = sorted(
        apps["Category"].dropna().unique().tolist()
    )

    selected_categories = st.multiselect(
        "Application Categories",
        categories,
        default=categories
    )

    app_types = sorted(
        apps["Type"].dropna().astype(str).unique().tolist()
    )

    selected_types = st.multiselect(
        "Application Type",
        app_types,
        default=app_types
    )

    rating_min = st.slider(
        "Minimum Rating",
        min_value=0.0,
        max_value=5.0,
        value=0.0,
        step=0.5
    )

    install_min = st.select_slider(
        "Minimum Recorded Installs",
        options=[
            0, 1000, 10000, 100000,
            1000000, 10000000, 100000000
        ],
        value=0,
        format_func=lambda x: format_number(x)
    )

    if st.button("↺ Reset Filters", use_container_width=True):
        for key in [
            "Application Categories",
            "Application Type",
            "Minimum Rating",
            "Minimum Recorded Installs"
        ]:
            st.session_state.pop(key, None)
        st.rerun()


filtered_apps = apps[
    apps["Category"].isin(selected_categories) &
    apps["Type"].astype(str).isin(selected_types) &
    (apps["Installs"] >= install_min) &
    (apps["Rating"].fillna(0) >= rating_min)
].copy()

if filtered_apps.empty:
    st.warning("No applications match your selected filters.")
    st.stop()


filtered_reviews = reviews[
    reviews["App"].isin(filtered_apps["App"])
].copy()


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_apps = len(filtered_apps)
total_categories = filtered_apps["Category"].nunique()
average_rating = filtered_apps["Rating"].mean()
total_installs = filtered_apps["Installs"].sum()
total_review_records = len(filtered_reviews)

positive_percentage = (
    filtered_reviews["Sentiment"].eq("Positive").mean() * 100
    if not filtered_reviews.empty else 0
)

paid_count = (
    filtered_apps["Type"].astype(str).str.lower() == "paid"
).sum()



# ============================================================
# KPI DASHBOARD — ANIMATED
# ============================================================

st.markdown(
    '<div class="section-heading">◈ Market Overview</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Showing {format_number(total_apps)} applications across "
    f"{total_categories} categories based on your active filters."
)

render_animated_kpis([
    {
        "label": "Total Applications",
        "value": total_apps
    },
    {
        "label": "Market Categories",
        "value": total_categories
    },
    {
        "label": "Average Rating",
        "value": average_rating if pd.notna(average_rating) else 0,
        "decimals": 2,
        "suffix": " / 5"
    },
    {
        "label": "Recorded Installs",
        "value": total_installs
    }
], columns=4)

render_animated_kpis([
    {
        "label": "Customer Reviews",
        "value": total_review_records
    },
    {
        "label": "Positive Sentiment",
        "value": positive_percentage,
        "decimals": 1,
        "suffix": "%"
    },
    {
        "label": "Paid Applications",
        "value": paid_count
    }
], columns=3)

st.divider()

# ============================================================
# PREPARE ANALYTICS
# ============================================================

category_data = (
    filtered_apps.groupby("Category")
    .agg(
        App_Count=("App", "count"),
        Average_Rating=("Rating", "mean"),
        Total_Installs=("Installs", "sum"),
        Total_Reviews=("Reviews", "sum")
    )
    .reset_index()
    .sort_values("App_Count", ascending=False)
)

type_data = (
    filtered_apps["Type"]
    .value_counts()
    .rename_axis("Type")
    .reset_index(name="App_Count")
)

sentiment_counts = (
    filtered_reviews["Sentiment"]
    .value_counts()
    .reindex(["Positive", "Neutral", "Negative"], fill_value=0)
    .rename_axis("Sentiment")
    .reset_index(name="Review_Count")
)


# ============================================================
# DASHBOARD TABS
# ============================================================

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "◈ Overview",
    "▦ Market Analysis",
    "★ Ratings & Pricing",
    "♥ Sentiment Intelligence",
    "⌁ Business Insights",
    "⇩ Export Center"
])


# ============================================================
# TAB 1 — OVERVIEW
# ============================================================

with tab1:

    st.markdown("### Market Performance Overview")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            type_data,
            names="Type",
            values="App_Count",
            hole=.58,
            title="Free vs Paid Applications",
            color_discrete_sequence=["#55df87", "#e7b65b"]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with col2:

        fig = px.bar(
            category_data.head(10),
            x="App_Count",
            y="Category",
            orientation="h",
            title="Top Categories by App Count",
            color="App_Count",
            color_continuous_scale="Greens",
            hover_data=["Average_Rating", "Total_Installs"]
        )

        fig.update_layout(yaxis={"categoryorder": "total ascending"})

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("### Market Highlights")

    if not category_data.empty:
        best_category = category_data.iloc[0]["Category"]
        st.success(
            f"**Largest category:** {best_category} with "
            f"{int(category_data.iloc[0]['App_Count']):,} applications."
        )

    best_rated = filtered_apps.dropna(
        subset=["Rating"]
    ).sort_values("Rating", ascending=False)

    if not best_rated.empty:
        st.info(
            f"**Highest-rated application:** {best_rated.iloc[0]['App']} "
            f"({best_rated.iloc[0]['Rating']:.1f}/5)."
        )

    st.caption(
        "Install totals are sums of recorded dataset figures, "
        "not verified unique users."
    )

    st.markdown("### Quick Application Preview")

    st.dataframe(
        filtered_apps[
            ["App", "Category", "Rating", "Installs", "Type"]
        ].sort_values("Installs", ascending=False).head(10),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# TAB 2 — MARKET ANALYSIS + APP EXPLORER
# ============================================================

with tab2:

    st.markdown("### Category Intelligence")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            category_data.sort_values(
                "Total_Installs", ascending=False
            ).head(12),
            x="Category",
            y="Total_Installs",
            title="Top Categories by Recorded Installs",
            color="Total_Installs",
            color_continuous_scale="Greens"
        )

        fig.update_layout(xaxis_tickangle=-45)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with col2:

        scatter_data = category_data.dropna(
            subset=["Average_Rating"]
        )

        if not scatter_data.empty:

            fig = px.scatter(
                scatter_data,
                x="App_Count",
                y="Average_Rating",
                size="Total_Installs",
                hover_name="Category",
                title="Competition vs Average Rating",
                color="Average_Rating",
                color_continuous_scale="Greens"
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

    st.markdown("### Category Performance Table")

    st.dataframe(
        category_data.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.divider()
    st.markdown("### 🔎 Application Explorer")

    search_query = st.text_input(
        "Search for an application",
        placeholder="Enter an app name..."
    )

    explorer_data = filtered_apps.copy()

    if search_query.strip():
        explorer_data = explorer_data[
            explorer_data["App"].str.contains(
                search_query,
                case=False,
                na=False
            )
        ]

    sort_option = st.selectbox(
        "Sort applications by",
        [
            "Most Installs",
            "Highest Rating",
            "Most Reviews",
            "Lowest Rating",
            "Lowest Price",
            "Highest Price"
        ]
    )

    sort_columns = {
        "Most Installs": ("Installs", False),
        "Highest Rating": ("Rating", False),
        "Most Reviews": ("Reviews", False),
        "Lowest Rating": ("Rating", True),
        "Lowest Price": ("Price", True),
        "Highest Price": ("Price", False)
    }

    sort_col, ascending = sort_columns[sort_option]

    explorer_data = explorer_data.sort_values(
        sort_col,
        ascending=ascending,
        na_position="last"
    )

    
    st.caption(
        f"◈ {len(explorer_data):,} matching applications found."
    )
    
    # Premium application cards
    st.markdown("#### Application Market Cards")
    
    if explorer_data.empty:
    
        st.info("No applications match your search.")
    
    else:
    
        display_data = explorer_data.head(12).reset_index(drop=True)
    
        for start in range(0, len(display_data), 3):
    
            card_columns = st.columns(3)
    
            for offset, column in enumerate(card_columns):
    
                index = start + offset
    
                if index >= len(display_data):
                    continue
    
                app = display_data.iloc[index]
    
                app_name = html.escape(str(app["App"]))
                category = html.escape(str(app["Category"]))
                app_type = html.escape(str(app["Type"]))
    
                rating = (
                    f"{app['Rating']:.1f} / 5"
                    if pd.notna(app["Rating"]) else "Not rated"
                )
    
                price = (
                    "FREE"
                    if app["Price"] == 0
                    else f"${app['Price']:.2f}"
                )
    
                installs = format_number(app["Installs"])
                review_count = format_number(app["Reviews"])
    
                with column:
    
                    st.markdown(
                        f"""
                        <div class="app-explorer-card">
    
                            <div class="app-card-top">
                                <div class="app-icon">APP</div>
                                <div class="app-type">{app_type.upper()}</div>
                            </div>
    
                            <div class="app-card-name">{app_name}</div>
    
                            <div class="app-card-category">{category}</div>
    
                            <div class="app-card-rating">
                                ★ {rating}
                            </div>
    
                            <div class="app-card-divider"></div>
    
                            <div class="app-card-stats">
    
                                <div>
                                    <div class="app-stat-label">INSTALLS</div>
                                    <div class="app-stat-value">{installs}</div>
                                </div>
    
                                <div>
                                    <div class="app-stat-label">REVIEWS</div>
                                    <div class="app-stat-value">{review_count}</div>
                                </div>
    
                                <div>
                                    <div class="app-stat-label">PRICE</div>
                                    <div class="app-stat-value">{price}</div>
                                </div>
    
                            </div>
    
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
    
        if len(explorer_data) > 12:
            st.caption(
                "Showing the first 12 application cards. "
                "Use the selector below to inspect any matching application."
            )
    
        with st.expander("View complete application results table"):
            st.dataframe(
                explorer_data[
                    ["App", "Category", "Rating", "Reviews",
                     "Installs", "Type", "Price"]
                ],
                use_container_width=True,
                hide_index=True
            )
    
        st.divider()
        st.markdown("#### Application Details")
    
        selected_app = st.selectbox(
            "Select an application to inspect",
            explorer_data["App"].tolist()
        )
    
        app_info = explorer_data[
            explorer_data["App"] == selected_app
        ].iloc[0]
    
        d1, d2, d3, d4 = st.columns(4)
    
        with d1:
            st.metric(
                "Rating",
                f"{app_info['Rating']:.2f}/5"
                if pd.notna(app_info["Rating"]) else "N/A"
            )
    
        with d2:
            st.metric(
                "Recorded Installs",
                format_number(app_info["Installs"])
            )
    
        with d3:
            st.metric("Reviews", format_number(app_info["Reviews"]))
    
        with d4:
            st.metric("Price", f"${app_info['Price']:.2f}")
    
        st.info(
            f"**{selected_app}** belongs to the "
            f"**{app_info['Category']}** category and is listed as "
            f"**{app_info['Type']}**."
        )


    st.dataframe(
        explorer_data[
            ["App", "Category", "Rating", "Reviews",
             "Installs", "Type", "Price"]
        ].head(100),
        use_container_width=True,
        hide_index=True
    )

    if not explorer_data.empty:

        st.markdown("#### Application Details")

        selected_app = st.selectbox(
            "Select an application",
            explorer_data["App"].tolist()
        )

        app_info = explorer_data[
            explorer_data["App"] == selected_app
        ].iloc[0]

        d1, d2, d3, d4 = st.columns(4)

        with d1:
            st.metric(
                "Rating",
                f"{app_info['Rating']:.2f}/5"
                if pd.notna(app_info["Rating"]) else "N/A"
            )

        with d2:
            st.metric(
                "Recorded Installs",
                format_number(app_info["Installs"])
            )

        with d3:
            st.metric("Reviews", format_number(app_info["Reviews"]))

        with d4:
            st.metric("Price", f"${app_info['Price']:.2f}")

        st.info(
            f"**{selected_app}** belongs to the "
            f"**{app_info['Category']}** category and is listed as "
            f"**{app_info['Type']}**."
        )


# ============================================================
# TAB 3 — RATINGS & PRICING
# ============================================================

with tab3:

    st.markdown("### Application Ratings & Pricing")

    col1, col2 = st.columns(2)

    rating_data = filtered_apps.dropna(subset=["Rating"])

    with col1:

        fig = px.histogram(
            rating_data,
            x="Rating",
            nbins=20,
            title="Application Rating Distribution",
            color_discrete_sequence=["#55df87"]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with col2:

        if not rating_data.empty:

            fig = px.box(
                rating_data,
                x="Type",
                y="Rating",
                color="Type",
                title="Ratings: Free vs Paid",
                color_discrete_sequence=["#55df87", "#e7b65b"]
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

    st.markdown("### Paid Application Pricing")

    paid = filtered_apps[
        (filtered_apps["Type"].str.lower() == "paid") &
        (filtered_apps["Price"] > 0)
    ]

    if not paid.empty:

        fig = px.histogram(
            paid,
            x="Price",
            nbins=30,
            title="Paid Application Price Distribution",
            color_discrete_sequence=["#65e990"]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        st.markdown("### Most Expensive Applications")

        st.dataframe(
            paid.sort_values("Price", ascending=False)[
                ["App", "Category", "Price", "Rating", "Installs"]
            ].head(15),
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Average Paid App Price",
            f"${paid['Price'].mean():.2f}"
        )

    else:
        st.info("No paid applications match the current filters.")

    st.markdown("### Rating Summary")

    st.dataframe(
        filtered_apps.groupby("Type")
        .agg(
            Applications=("App", "count"),
            Average_Rating=("Rating", "mean"),
            Average_Price=("Price", "mean")
        )
        .round(2)
        .reset_index(),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# TAB 4 — SENTIMENT INTELLIGENCE
# ============================================================

with tab4:

    st.markdown("### Customer Sentiment Analysis")

    if filtered_reviews.empty:

        st.warning("No reviews are available for the selected applications.")

    else:

        col1, col2 = st.columns(2)

        with col1:

            fig = px.pie(
                sentiment_counts,
                names="Sentiment",
                values="Review_Count",
                hole=.55,
                title="Customer Sentiment Distribution",
                color="Sentiment",
                color_discrete_map={
                    "Positive": "#55df87",
                    "Neutral": "#e7b65b",
                    "Negative": "#e66c6c"
                }
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        with col2:

            fig = px.bar(
                sentiment_counts,
                x="Sentiment",
                y="Review_Count",
                title="Review Sentiment Count",
                color="Sentiment",
                color_discrete_map={
                    "Positive": "#55df87",
                    "Neutral": "#e7b65b",
                    "Negative": "#e66c6c"
                }
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        st.markdown("### Sentiment Score Distribution")

        fig = px.histogram(
            filtered_reviews,
            x="VADER_Score",
            nbins=35,
            title="VADER Compound Sentiment Scores",
            color_discrete_sequence=["#55df87"]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        st.markdown("### Review Explorer")

        selected_sentiment = st.selectbox(
            "Filter reviews by sentiment",
            ["All", "Positive", "Neutral", "Negative"]
        )

        review_search = st.text_input(
            "Search review text",
            placeholder="Search for a keyword in reviews..."
        )

        review_data = filtered_reviews.copy()

        if selected_sentiment != "All":
            review_data = review_data[
                review_data["Sentiment"] == selected_sentiment
            ]

        if review_search.strip():
            review_data = review_data[
                review_data["Translated_Review"].str.contains(
                    review_search,
                    case=False,
                    na=False
                )
            ]

        st.caption(f"{len(review_data):,} matching reviews")

        st.dataframe(
            review_data[
                ["App", "Translated_Review", "VADER_Score", "Sentiment"]
            ].head(150),
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        "Sentiment is estimated using VADER and is not a verified "
        "measurement of customer opinion."
    )


# ============================================================
# TAB 5 — BUSINESS INSIGHTS
# ============================================================

with tab5:

    st.markdown("### Business Opportunity Intelligence")

    popular_low_rated = filtered_apps[
        (filtered_apps["Installs"] >= 100000) &
        (filtered_apps["Rating"] < 4.0)
    ].sort_values("Installs", ascending=False)

    strong_apps = filtered_apps[
        (filtered_apps["Rating"] >= 4.5) &
        (filtered_apps["Reviews"] >= 1000)
    ].sort_values("Reviews", ascending=False)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### ⚠️ Popular Apps Needing Attention")
        st.caption("At least 100K recorded installs and ratings below 4.")

        st.dataframe(
            popular_low_rated[
                ["App", "Category", "Rating", "Installs"]
            ].head(15),
            use_container_width=True,
            hide_index=True
        )

    with col2:

        st.markdown("#### ✨ Strong Customer Performance")
        st.caption("Ratings of at least 4.5 and 1,000 or more reviews.")

        st.dataframe(
            strong_apps[
                ["App", "Category", "Rating", "Reviews"]
            ].head(15),
            use_container_width=True,
            hide_index=True
        )

    st.divider()
    st.markdown("### Category Sentiment Intelligence")

    app_sentiment = (
        filtered_reviews.groupby("App")
        .agg(
            Average_Sentiment=("VADER_Score", "mean"),
            Review_Count=("VADER_Score", "count")
        )
        .reset_index()
    )

    app_sentiment = app_sentiment[
        app_sentiment["Review_Count"] >= 5
    ]

    app_sentiment = app_sentiment.merge(
        filtered_apps[["App", "Category"]],
        on="App",
        how="inner"
    )

    category_sentiment = (
        app_sentiment.groupby("Category")
        .agg(
            Average_Sentiment=("Average_Sentiment", "mean"),
            Apps_Analyzed=("App", "nunique")
        )
        .reset_index()
        .sort_values("Average_Sentiment", ascending=False)
    )

    if not category_sentiment.empty:

        fig = px.bar(
            category_sentiment,
            x="Category",
            y="Average_Sentiment",
            title="Average Customer Sentiment by Category",
            color="Average_Sentiment",
            color_continuous_scale="RdYlGn"
        )

        fig.update_layout(xaxis_tickangle=-45)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        st.dataframe(
            category_sentiment.round(3),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Not enough reviews to calculate category sentiment.")

    st.divider()
    st.markdown("### Automated Business Summary")

    if not category_data.empty:
        leading = category_data.iloc[0]
        st.success(
            f"**Market leader by application count:** {leading['Category']}."
        )

    if not strong_apps.empty:
        st.info(
            f"**Strong performers identified:** {len(strong_apps):,} "
            "applications meet the selected criteria."
        )

    if not popular_low_rated.empty:
        st.warning(
            f"**Potential improvement opportunities:** "
            f"{len(popular_low_rated):,} popular applications "
            "have ratings below 4."
        )


# ============================================================
# TAB 6 — EXPORT CENTER
# ============================================================

with tab6:

    st.markdown("### 📥 Download Analytics Reports")

    st.caption(
        "Exports below reflect the currently selected application filters."
    )

    app_csv = filtered_apps.to_csv(
        index=False
    ).encode("utf-8")

    review_csv = filtered_reviews.to_csv(
        index=False
    ).encode("utf-8")

    category_csv = category_data.to_csv(
        index=False
    ).encode("utf-8")

    sentiment_csv = filtered_reviews[
        [
            "App",
            "Translated_Review",
            "VADER_Score",
            "Sentiment"
        ]
    ].to_csv(index=False).encode("utf-8")

    st.markdown("#### Application Dataset")

    st.download_button(
        "⇩ Download Cleaned App Dataset",
        data=app_csv,
        file_name="cleaned_google_play_apps.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.markdown("#### Customer Sentiment Report")

    st.download_button(
        "⇩ Download Sentiment Analysis Report",
        data=sentiment_csv,
        file_name="google_play_sentiment_analysis.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.markdown("#### Category Intelligence")

    st.download_button(
        "⇩ Download Category Performance Report",
        data=category_csv,
        file_name="google_play_category_insights.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.markdown("#### Processed Customer Reviews")

    st.download_button(
        "⇩ Download Processed Reviews",
        data=review_csv,
        file_name="processed_google_play_reviews.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.divider()
    st.markdown("### Export Summary")

    e1, e2, e3 = st.columns(3)

    with e1:
        st.metric("Applications", format_number(len(filtered_apps)))

    with e2:
        st.metric("Reviews", format_number(len(filtered_reviews)))

    with e3:
        st.metric("Categories", category_data["Category"].nunique())


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.html("""
<div style="
    text-align:center;
    color:#789582;
    padding:20px;
    font-size:12px;
    line-height:2;
">
    <span style="color:#65e990;font-weight:700;letter-spacing:2px;">
        APPMARKET INTELLIGENCE
    </span>
    <br>
    Google Play Store Market & Sentiment Analytics
    <br>
    Built with Python, Pandas, Plotly, VADER and Streamlit
    <br>
    Educational data analytics project. Findings depend on the
    selected dataset and are not official Google Play Store statistics.
</div>
""")
