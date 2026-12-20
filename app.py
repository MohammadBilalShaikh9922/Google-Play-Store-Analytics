
# ============================================================
# APPMARKET INTELLIGENCE
# Google Play Store Market & Sentiment Analytics
# Version 3.0.0
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit.components.v1 as components
import io
import html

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

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 0%, rgba(35,120,70,.16), transparent 28%),
        radial-gradient(circle at 90% 20%, rgba(20,80,50,.10), transparent 25%),
        #080c0a;
    color: #e9f5ed;
}

.block-container {
    max-width: 1550px;
    padding-top: 1.8rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #0d1510;
    border-right: 1px solid #24442f;
}

.hero {
    background: linear-gradient(120deg,#142b1d,#0b1510);
    border: 1px solid #315d3e;
    border-radius: 22px;
    padding: 34px;
    margin-bottom: 25px;
    box-shadow: 0 12px 45px rgba(0,0,0,.25);
}

.hero-tag {
    color: #65e990;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
}

.hero h1 {
    font-family: 'Space Grotesk',sans-serif;
    font-size: clamp(36px,5vw,58px);
    color: #f1fff5;
    margin: 10px 0;
}

.hero h1 span {
    color: #55df87;
}

.hero p {
    color: #a9c3af;
    max-width: 780px;
    line-height: 1.7;
}

.hero-chip {
    display: inline-block;
    margin: 8px 7px 0 0;
    padding: 7px 13px;
    border-radius: 20px;
    border: 1px solid #315c40;
    color: #b8eac7;
    background: rgba(75,180,110,.08);
    font-size: 12px;
}

.section-heading {
    color: #e7f8eb;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 22px;
    font-weight: 700;
    margin: 22px 0 12px;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg,#14251a,#0d1711);
    border: 1px solid #294d36;
    border-radius: 14px;
    padding: 16px;
}

div[data-testid="stMetricLabel"] {
    color: #a8c0ae;
}

div[data-testid="stMetricValue"] {
    color: #65e990;
    font-family: 'Space Grotesk',sans-serif;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 7px;
    background: #0d1711;
    padding: 8px;
    border-radius: 12px;
    flex-wrap: wrap;
}

.stTabs [data-baseweb="tab"] {
    color: #b3c8b9;
    border-radius: 8px;
}

.stTabs [aria-selected="true"] {
    background: #1b3825;
    color: #71ec98;
}

.stButton button,
.stDownloadButton button {
    background: #1c432a;
    color: #eaffef;
    border: 1px solid #3c8050;
    border-radius: 9px;
    transition: .2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #286039;
    border-color: #65e990;
    color: white;
}

.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #294d36;
    border-radius: 12px;
}

.system-panel {
    background: linear-gradient(145deg,#101e14,#0b130e);
    border: 1px solid rgba(101,233,144,.25);
    border-radius: 18px;
    padding: 22px;
    margin: 20px 0;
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
    color: #65e990;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 700;
}

.system-title {
    color: #eaffef;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 21px;
    font-weight: 700;
    margin-top: 5px;
}

.system-online {
    color: #65e990;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    background: rgba(85,223,135,.09);
    border: 1px solid rgba(85,223,135,.25);
    border-radius: 30px;
    padding: 8px 13px;
}

.system-grid {
    display: grid;
    grid-template-columns: repeat(4,minmax(0,1fr));
    gap: 12px;
}

.system-item {
    background: rgba(255,255,255,.025);
    border: 1px solid rgba(101,233,144,.12);
    border-radius: 12px;
    padding: 16px;
}

.system-label {
    color: #819a88;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
}

.system-value {
    color: #eaffef;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 19px;
    font-weight: 700;
    margin: 9px 0;
}

.system-check {
    color: #65e990;
}

.system-detail {
    color: #8ca695;
    font-size: 10px;
    letter-spacing: .5px;
}

.app-card {
    background: linear-gradient(145deg,#14251a,#0c1510);
    border: 1px solid #294d36;
    border-radius: 14px;
    padding: 17px;
    min-height: 175px;
    margin-bottom: 12px;
    transition: .2s ease;
}

.app-card:hover {
    border-color: #65e990;
    transform: translateY(-2px);
}

.app-card-title {
    color: #eaffef;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 7px;
}

.app-card-category {
    color: #65e990;
    font-size: 10px;
    letter-spacing: 1px;
    font-weight: 700;
}

.app-card-rating {
    color: #e7b65b;
    font-size: 13px;
    margin-top: 12px;
}

.app-card-detail {
    color: #9bb3a2;
    font-size: 12px;
    margin-top: 7px;
}

.insight-card {
    background: linear-gradient(145deg,#14251a,#0d1711);
    border: 1px solid #294d36;
    border-radius: 13px;
    padding: 18px;
    margin-bottom: 12px;
}

.insight-label {
    color: #65e990;
    font-size: 10px;
    letter-spacing: 1.5px;
    font-weight: 700;
}

.insight-value {
    color: #eaffef;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 23px;
    font-weight: 700;
    margin-top: 8px;
}

.insight-description {
    color: #9bb3a2;
    font-size: 12px;
    margin-top: 5px;
}

@media(max-width:800px) {
    .system-grid {
        grid-template-columns: repeat(2,minmax(0,1fr));
    }

    .hero {
        padding: 23px;
    }
}

@media(max-width:480px) {
    .system-grid {
        grid-template-columns: 1fr;
    }
}

hr {
    border-color: #263d2c;
}

h1,h2,h3 {
    font-family: 'Space Grotesk',sans-serif;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def format_number(number):

    if pd.isna(number):
        return "N/A"

    number = float(number)

    if abs(number) >= 1_000_000_000:
        return f"{number / 1_000_000_000:.2f}B"

    if abs(number) >= 1_000_000:
        return f"{number / 1_000_000:.2f}M"

    if abs(number) >= 1_000:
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
        font=dict(
            family="DM Sans",
            color="#c6d9cc"
        ),
        title_font=dict(
            family="Space Grotesk",
            size=18,
            color="#eaffef"
        ),
        height=height,
        margin=dict(l=20,r=20,t=60,b=25),
        hoverlabel=dict(
            bgcolor="#14251a",
            font_color="#eaffef"
        )
    )

    return fig


def render_animated_kpis(items, columns=4):

    cols = st.columns(columns)

    for index, item in enumerate(items):

        with cols[index % columns]:

            label = html.escape(str(item["label"]))
            value = html.escape(str(item["value"]))
            description = html.escape(str(item.get("description", "")))

            st.markdown(
                f"""
                <div class="app-card" style="min-height:105px;">
                    <div class="system-label">{label.upper()}</div>
                    <div class="insight-value">{value}</div>
                    <div class="app-card-detail">{description}</div>
                </div>
                """,
                unsafe_allow_html=True
            )



def render_system_status(data_mode, apps, reviews):
    """Display the current dashboard and dataset processing status."""

    source_name = (
        "DEMO DATASET" if data_mode == "Sample Data"
        else "CUSTOM DATASET"
    )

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
def generate_sample_data():

    app_records = [
        ("Instagram", "SOCIAL", 4.5, 150000000, 5000000000, "Free", 0),
        ("WhatsApp Messenger", "COMMUNICATION", 4.4, 120000000, 5000000000, "Free", 0),
        ("Spotify Music", "MUSIC", 4.3, 30000000, 1000000000, "Free", 0),
        ("Netflix", "ENTERTAINMENT", 4.2, 25000000, 1000000000, "Free", 0),
        ("Google Maps", "TRAVEL", 4.1, 18000000, 5000000000, "Free", 0),
        ("Duolingo", "EDUCATION", 4.7, 15000000, 500000000, "Free", 0),
        ("Canva", "ART_AND_DESIGN", 4.8, 12000000, 500000000, "Free", 0),
        ("Microsoft Word", "PRODUCTIVITY", 4.5, 10000000, 1000000000, "Free", 0),
        ("Amazon Shopping", "SHOPPING", 4.3, 9000000, 500000000, "Free", 0),
        ("Subway Surfers", "GAME", 4.6, 8000000, 1000000000, "Free", 0),
        ("Clash of Clans", "GAME", 4.5, 7000000, 500000000, "Free", 0),
        ("Headspace", "HEALTH_AND_FITNESS", 4.4, 5000000, 100000000, "Free", 0),
        ("Adobe Acrobat Reader", "PRODUCTIVITY", 4.6, 6000000, 500000000, "Free", 0),
        ("Udemy", "EDUCATION", 4.4, 4000000, 100000000, "Free", 0),
        ("Shazam", "MUSIC", 4.8, 3500000, 100000000, "Free", 0),
        ("Todoist", "PRODUCTIVITY", 4.5, 2500000, 50000000, "Free", 0),
        ("Calm", "HEALTH_AND_FITNESS", 4.5, 2000000, 50000000, "Paid", 4.99),
        ("Nova Launcher", "PERSONALIZATION", 4.6, 1500000, 50000000, "Paid", 3.99),
        ("Tasker", "TOOLS", 4.4, 900000, 10000000, "Paid", 3.49),
        ("Poweramp", "MUSIC", 4.5, 800000, 10000000, "Paid", 5.99),
        ("Solid Explorer", "TOOLS", 4.4, 700000, 10000000, "Paid", 2.99),
        ("Pocket Casts", "MUSIC", 4.2, 600000, 10000000, "Paid", 1.99),
        ("Business Calendar", "PRODUCTIVITY", 4.3, 500000, 5000000, "Paid", 4.99),
        ("Photo Editor Pro", "PHOTOGRAPHY", 4.1, 400000, 5000000, "Free", 0)
    ]

    apps = pd.DataFrame(
        app_records,
        columns=[
            "App", "Category", "Rating", "Reviews",
            "Installs", "Type", "Price"
        ]
    )

    apps["Size"] = "Varies"
    apps["Android Ver"] = "5.0 and up"
    apps["Content Rating"] = "Everyone"

    positive_reviews = [
        "Excellent application, very easy to use.",
        "I love this app. It works perfectly.",
        "Amazing experience and useful features.",
        "Very helpful and smooth performance.",
        "Great design and excellent user experience.",
        "Best application I have used so far.",
        "Fast, reliable and easy to understand.",
        "Wonderful app. Highly recommended.",
        "The interface is clean and simple.",
        "Really useful application. Thank you."
    ]

    neutral_reviews = [
        "The application is okay for basic use.",
        "It works fine but could be improved.",
        "Average experience with some useful features.",
        "Not bad, but there is room for improvement.",
        "The app is acceptable for daily use.",
        "Some features are good and some are average."
    ]

    negative_reviews = [
        "The application crashes frequently.",
        "Very slow and difficult to use.",
        "Not satisfied with the latest update.",
        "Too many bugs and annoying advertisements.",
        "The app does not work properly.",
        "Poor performance and disappointing experience."
    ]

    rng = np.random.default_rng(42)

    review_records = []

    for app in apps["App"]:

        for i in range(12):

            sentiment_group = rng.choice(
                ["Positive", "Neutral", "Negative"],
                p=[0.60, 0.23, 0.17]
            )

            if sentiment_group == "Positive":
                review = rng.choice(positive_reviews)

            elif sentiment_group == "Neutral":
                review = rng.choice(neutral_reviews)

            else:
                review = rng.choice(negative_reviews)

            review_records.append({
                "App": app,
                "Translated_Review": review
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

    required = [
        "App", "Category", "Reviews", "Installs", "Price"
    ]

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

    df.loc[
        ~df["Rating"].between(1, 5),
        "Rating"
    ] = np.nan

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

    df = df.dropna(
        subset=["Reviews", "Installs", "Price"]
    )

    df = df[
        (df["Reviews"] >= 0) &
        (df["Installs"] >= 0) &
        (df["Price"] >= 0)
    ].copy()

    if "Type" not in df.columns:
        df["Type"] = np.where(
            df["Price"] > 0, "Paid", "Free"
        )

    df["Type"] = df["Type"].fillna(
        pd.Series(
            np.where(df["Price"] > 0, "Paid", "Free"),
            index=df.index
        )
    )

    df = df.sort_values(
        "Reviews",
        ascending=False
    ).drop_duplicates(
        subset=["App"],
        keep="first"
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

    missing = [
        col for col in required
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            "Reviews dataset is missing columns: " + ", ".join(missing)
        )

    df = df.drop_duplicates()
    df = df.dropna(
        subset=["App", "Translated_Review"]
    )

    df["App"] = df["App"].astype(str).str.strip()

    df["Translated_Review"] = (
        df["Translated_Review"].astype(str).str.strip()
    )

    df = df[
        df["Translated_Review"].str.len() > 0
    ].copy()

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
    <div class="hero-tag">
        ✦ GOOGLE PLAY STORE MARKET INTELLIGENCE
    </div>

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
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## 📱 AppMarket")
    st.caption("INTELLIGENCE WORKSPACE")

    st.divider()

    st.markdown("### 📂 Data Source")

    data_mode = st.radio(
        "Select dataset source",
        ["Sample Data", "Upload Your Own Data"],
        index=0
    )

    apps_file = None
    reviews_file = None

    if data_mode == "Upload Your Own Data":

        st.markdown("#### Upload datasets")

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

        st.caption(
            "Upload both compatible CSV files to activate analytics."
        )

    st.divider()

    st.markdown("### ⚙️ Workspace")

    st.caption("Analysis Engine")
    st.success("Ready for analysis")

    st.caption("Sentiment Engine")
    st.info("VADER NLP")

    st.caption("Dashboard Version")
    st.write("3.0.0")

    st.divider()

    st.caption(
        "APP MARKET INTELLIGENCE | DATA ANALYTICS"
    )


# ============================================================
# LOAD DATA
# ============================================================

if data_mode == "Sample Data":

    with st.spinner("Generating AppMarket demonstration dataset..."):

        apps, reviews = generate_sample_data()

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

            <h2 style="color:#eaffef;">
                Welcome to AppMarket Intelligence
            </h2>

            <p style="
                color:#a9c3af;
                max-width:650px;
                margin:auto;
                line-height:1.8;
            ">
                Upload both Google Play Store CSV datasets using the
                sidebar to activate your interactive analytics workspace.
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

    except Exception as error:

        st.error(f"Unable to process datasets: {error}")
        st.stop()


if apps.empty:
    st.error("No valid application records were found.")
    st.stop()

if reviews.empty:
    st.error("No valid customer reviews were found.")
    st.stop()


# ============================================================
# SENTIMENT PROCESSING
# ============================================================

with st.spinner("Analysing customer sentiment..."):

    reviews = reviews.copy()

    reviews["VADER_Score"] = calculate_sentiment(
        tuple(reviews["Translated_Review"].astype(str))
    )

    reviews["Sentiment"] = (
        reviews["VADER_Score"].apply(classify_sentiment)
    )


# ============================================================
# SYSTEM MONITOR
# ============================================================

render_system_status(
    data_mode,
    apps,
    reviews
)

if data_mode == "Sample Data":

    st.info(
        "DEMO MODE: This workspace uses 24 demonstration applications "
        "and 288 generated sample reviews. Sample reviews are synthetic "
        "and are not real customer feedback."
    )


# ============================================================
# INTERACTIVE FILTERS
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
            0,
            1000,
            10000,
            100000,
            1000000,
            10000000,
            100000000
        ],
        value=0,
        format_func=lambda x: format_number(x)
    )

    if st.button(
        "↺ Reset Filters",
        use_container_width=True
    ):

        st.session_state.clear()
        st.rerun()


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_apps = apps[
    apps["Category"].isin(selected_categories) &
    apps["Type"].astype(str).isin(selected_types) &
    (apps["Installs"] >= install_min)
].copy()

filtered_apps = filtered_apps[
    filtered_apps["Rating"].isna() |
    (filtered_apps["Rating"] >= rating_min)
]

if filtered_apps.empty:

    st.warning(
        "No applications match your selected filters. "
        "Please adjust your filter settings."
    )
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

average_price = (
    filtered_apps.loc[
        filtered_apps["Type"].astype(str).str.lower() == "paid",
        "Price"
    ].mean()
)


# ============================================================
# KPI DASHBOARD
# ============================================================

st.markdown(
    '<div class="section-heading">◈ Market Overview</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Showing {format_number(total_apps)} applications "
    f"across {total_categories} categories based on your active filters."
)

render_animated_kpis(
    [
        {
            "label": "Applications",
            "value": format_number(total_apps),
            "description": "Available applications"
        },
        {
            "label": "Categories",
            "value": format_number(total_categories),
            "description": "Market categories"
        },
        {
            "label": "Average Rating",
            "value": (
                f"{average_rating:.2f}/5"
                if pd.notna(average_rating) else "N/A"
            ),
            "description": "Average application rating"
        },
        {
            "label": "Recorded Installs",
            "value": format_number(total_installs),
            "description": "Combined recorded installs"
        },
        {
            "label": "Customer Reviews",
            "value": format_number(total_review_records),
            "description": "Available review records"
        },
        {
            "label": "Positive Sentiment",
            "value": f"{positive_percentage:.1f}%",
            "description": "Positive review percentage"
        },
        {
            "label": "Paid Applications",
            "value": format_number(paid_count),
            "description": "Paid applications"
        }
    ],
    columns=4
)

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
        Total_Reviews=("Reviews", "sum"),
        Average_Price=("Price", "mean")
    )
    .reset_index()
    .sort_values("App_Count", ascending=False)
)

type_data = (
    filtered_apps["Type"]
    .value_counts()
    .reset_index()
)

type_data.columns = ["Type", "App_Count"]

sentiment_counts = (
    filtered_reviews["Sentiment"]
    .value_counts()
    .reindex(
        ["Positive", "Neutral", "Negative"],
        fill_value=0
    )
    .reset_index()
)

sentiment_counts.columns = [
    "Sentiment",
    "Review_Count"
]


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
            color_discrete_sequence=[
                "#55df87",
                "#e7b65b"
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hovertemplate=(
                "%{label}<br>"
                "Applications: %{value:,}"
                "<extra></extra>"
            )
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with col2:

        top_categories = category_data.head(10)

        fig = px.bar(
            top_categories,
            x="App_Count",
            y="Category",
            orientation="h",
            title="Top 10 Categories by App Count",
            color="App_Count",
            color_continuous_scale="Greens",
            hover_data=[
                "Average_Rating",
                "Total_Installs"
            ]
        )

        fig.update_layout(
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("### Market Highlights")

    if not category_data.empty:

        best_category = category_data.iloc[0]["Category"]

        st.success(
            f"**Largest category:** {best_category} "
            f"with {int(category_data.iloc[0]['App_Count']):,} applications."
        )

    best_rated = filtered_apps.dropna(
        subset=["Rating"]
    ).sort_values(
        "Rating",
        ascending=False
    )

    if not best_rated.empty:

        st.info(
            f"**Highest-rated application:** "
            f"{best_rated.iloc[0]['App']} "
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
        ].sort_values(
            "Installs",
            ascending=False
        ).head(10),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# TAB 2 — MARKET ANALYSIS + APPLICATION EXPLORER
# ============================================================

with tab2:

    st.markdown("### Category Intelligence")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            category_data.sort_values(
                "Total_Installs",
                ascending=False
            ).head(12),
            x="Category",
            y="Total_Installs",
            title="Top Categories by Recorded Installs",
            color="Total_Installs",
            color_continuous_scale="Greens",
            hover_data=[
                "App_Count",
                "Average_Rating"
            ]
        )

        fig.update_layout(
            xaxis_tickangle=-45
        )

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
                na=False,
                regex=False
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
        f"{len(explorer_data):,} matching applications found."
    )

    if explorer_data.empty:

        st.warning("No applications found for this search.")

    else:

        st.markdown("#### Application Cards")

        card_data = explorer_data.head(12)

        for start in range(0, len(card_data), 3):

            row = card_data.iloc[start:start + 3]

            card_columns = st.columns(3)

            for column, (_, app) in zip(card_columns, row.iterrows()):

                with column:

                    app_name = html.escape(str(app["App"]))
                    category = html.escape(str(app["Category"]))
                    rating = (
                        f"{app['Rating']:.1f}/5"
                        if pd.notna(app["Rating"]) else "N/A"
                    )

                    st.markdown(
                        f"""
                        <div class="app-card">
                            <div class="app-card-category">
                                {category}
                            </div>

                            <div class="app-card-title">
                                {app_name}
                            </div>

                            <div class="app-card-rating">
                                ★ {rating}
                            </div>

                            <div class="app-card-detail">
                                Installs: {format_number(app['Installs'])}
                            </div>

                            <div class="app-card-detail">
                                Reviews: {format_number(app['Reviews'])}
                            </div>

                            <div class="app-card-detail">
                                Type: {html.escape(str(app['Type']))}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

        with st.expander("View complete application results"):

            st.dataframe(
                explorer_data[
                    [
                        "App",
                        "Category",
                        "Rating",
                        "Reviews",
                        "Installs",
                        "Type",
                        "Price"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        st.markdown("#### Application Details")

        selected_app = st.selectbox(
            "Select an application",
            explorer_data["App"].tolist(),
            key="application_details_selector"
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

            st.metric(
                "Reviews",
                format_number(app_info["Reviews"])
            )

        with d4:

            st.metric(
                "Price",
                f"${app_info['Price']:.2f}"
            )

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

    with col1:

        rating_data = filtered_apps.dropna(
            subset=["Rating"]
        )

        if not rating_data.empty:

            fig = px.histogram(
                rating_data,
                x="Rating",
                nbins=20,
                title="Distribution of Application Ratings",
                color_discrete_sequence=["#55df87"]
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

    with col2:

        fig = px.box(
            filtered_apps,
            x="Type",
            y="Price",
            color="Type",
            title="Price Distribution by Application Type",
            color_discrete_sequence=[
                "#55df87",
                "#e7b65b"
            ]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("### Rating vs Popularity")

    rating_scatter = filtered_apps.dropna(
        subset=["Rating"]
    )

    if not rating_scatter.empty:

        fig = px.scatter(
            rating_scatter,
            x="Rating",
            y="Installs",
            size="Reviews",
            color="Type",
            hover_name="App",
            title="Application Rating vs Recorded Installs",
            color_discrete_sequence=[
                "#55df87",
                "#e7b65b"
            ]
        )

        fig.update_yaxes(type="log")

        st.plotly_chart(
            style_chart(fig, 450),
            use_container_width=True
        )

    st.markdown("### Pricing Intelligence")

    paid_apps = filtered_apps[
        filtered_apps["Type"].astype(str).str.lower() == "paid"
    ]

    if not paid_apps.empty:

        p1, p2, p3 = st.columns(3)

        with p1:
            st.metric(
                "Paid Applications",
                format_number(len(paid_apps))
            )

        with p2:
            st.metric(
                "Average Paid Price",
                f"${paid_apps['Price'].mean():.2f}"
            )

        with p3:
            st.metric(
                "Highest Price",
                f"${paid_apps['Price'].max():.2f}"
            )

        st.dataframe(
            paid_apps[
                ["App", "Category", "Rating", "Price", "Installs"]
            ].sort_values(
                "Price",
                ascending=False
            ),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No paid applications match the current filters.")


# ============================================================
# TAB 4 — SENTIMENT INTELLIGENCE
# ============================================================

with tab4:

    st.markdown("### Customer Sentiment Intelligence")

    if filtered_reviews.empty:

        st.warning(
            "No customer reviews are available for the selected applications."
        )

    else:

        positive_count = int(
            (filtered_reviews["Sentiment"] == "Positive").sum()
        )

        neutral_count = int(
            (filtered_reviews["Sentiment"] == "Neutral").sum()
        )

        negative_count = int(
            (filtered_reviews["Sentiment"] == "Negative").sum()
        )

        total_sentiment = len(filtered_reviews)

        s1, s2, s3 = st.columns(3)

        with s1:
            st.metric(
                "Positive Reviews",
                format_number(positive_count)
            )

        with s2:
            st.metric(
                "Neutral Reviews",
                format_number(neutral_count)
            )

        with s3:
            st.metric(
                "Negative Reviews",
                format_number(negative_count)
            )

        col1, col2 = st.columns(2)

        with col1:

            fig = px.pie(
                sentiment_counts,
                names="Sentiment",
                values="Review_Count",
                hole=.58,
                title="Customer Sentiment Distribution",
                color="Sentiment",
                color_discrete_map={
                    "Positive": "#55df87",
                    "Neutral": "#e7b65b",
                    "Negative": "#e46b6b"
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
                title="Review Classification",
                color="Sentiment",
                color_discrete_map={
                    "Positive": "#55df87",
                    "Neutral": "#e7b65b",
                    "Negative": "#e46b6b"
                }
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        st.markdown("### Sentiment by Application")

        app_sentiment = (
            filtered_reviews.groupby(
                ["App", "Sentiment"]
            )
            .size()
            .reset_index(name="Review_Count")
        )

        fig = px.bar(
            app_sentiment,
            x="App",
            y="Review_Count",
            color="Sentiment",
            barmode="stack",
            title="Customer Sentiment Across Applications",
            color_discrete_map={
                "Positive": "#55df87",
                "Neutral": "#e7b65b",
                "Negative": "#e46b6b"
            }
        )

        fig.update_layout(
            xaxis_tickangle=-45
        )

        st.plotly_chart(
            style_chart(fig, 450),
            use_container_width=True
        )

        st.markdown("### Review Explorer")

        sentiment_filter = st.selectbox(
            "Filter by sentiment",
            [
                "All",
                "Positive",
                "Neutral",
                "Negative"
            ]
        )

        review_search = st.text_input(
            "Search review text",
            placeholder="Search customer feedback..."
        )

        review_explorer = filtered_reviews.copy()

        if sentiment_filter != "All":

            review_explorer = review_explorer[
                review_explorer["Sentiment"] == sentiment_filter
            ]

        if review_search.strip():

            review_explorer = review_explorer[
                review_explorer["Translated_Review"].str.contains(
                    review_search,
                    case=False,
                    na=False,
                    regex=False
                )
            ]

        st.caption(
            f"{len(review_explorer):,} matching reviews."
        )

        st.dataframe(
            review_explorer[
                [
                    "App",
                    "Translated_Review",
                    "VADER_Score",
                    "Sentiment"
                ]
            ].head(300),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "VADER classifies the text of each review using its compound "
            "sentiment score. Sentiment classification is an automated "
            "estimate and may not capture every context or nuance."
        )


# ============================================================
# TAB 5 — BUSINESS INSIGHTS
# ============================================================

with tab5:

    st.markdown("### Business Intelligence & Market Opportunities")

    top_install_app = filtered_apps.sort_values(
        "Installs",
        ascending=False
    ).iloc[0]

    top_review_app = filtered_apps.sort_values(
        "Reviews",
        ascending=False
    ).iloc[0]

    insight1, insight2, insight3 = st.columns(3)

    with insight1:

        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-label">
                    MOST INSTALLED APPLICATION
                </div>
                <div class="insight-value">
                    {html.escape(str(top_install_app['App']))}
                </div>
                <div class="insight-description">
                    {format_number(top_install_app['Installs'])}
                    recorded installs
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with insight2:

        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-label">
                    MOST REVIEWED APPLICATION
                </div>
                <div class="insight-value">
                    {html.escape(str(top_review_app['App']))}
                </div>
                <div class="insight-description">
                    {format_number(top_review_app['Reviews'])}
                    recorded reviews
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with insight3:

        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-label">
                    MARKET CATEGORIES
                </div>
                <div class="insight-value">
                    {total_categories}
                </div>
                <div class="insight-description">
                    Categories represented in current filters
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### Category Opportunity Analysis")

    opportunity_data = category_data.copy()

    if not opportunity_data.empty:

        opportunity_data["Market_Share_Percent"] = (
            opportunity_data["App_Count"] /
            opportunity_data["App_Count"].sum() * 100
        )

        opportunity_data["Rating_Opportunity"] = (
            opportunity_data["Average_Rating"].fillna(0)
        )

        opportunity_data["Opportunity_Score"] = (
            opportunity_data["Rating_Opportunity"] *
            np.log1p(opportunity_data["Total_Installs"])
        )

        opportunity_data = opportunity_data.sort_values(
            "Opportunity_Score",
            ascending=False
        )

        st.dataframe(
            opportunity_data[
                [
                    "Category",
                    "App_Count",
                    "Average_Rating",
                    "Total_Installs",
                    "Market_Share_Percent",
                    "Opportunity_Score"
                ]
            ].round(2),
            use_container_width=True,
            hide_index=True
        )

        fig = px.scatter(
            opportunity_data,
            x="App_Count",
            y="Total_Installs",
            size="Market_Share_Percent",
            color="Average_Rating",
            hover_name="Category",
            title="Category Market Positioning",
            color_continuous_scale="Greens"
        )

        st.plotly_chart(
            style_chart(fig, 450),
            use_container_width=True
        )

    st.markdown("### Business Observations")

    if not category_data.empty:

        largest = category_data.sort_values(
            "App_Count",
            ascending=False
        ).iloc[0]

        st.info(
            f"**Market concentration:** {largest['Category']} "
            f"has the highest application count in the selected dataset."
        )

    if not rating_data.empty if 'rating_data' in locals() else False:

        pass

    if positive_percentage >= 60:

        st.success(
            "Customer feedback is predominantly positive in the selected reviews."
        )

    elif positive_percentage >= 40:

        st.info(
            "Customer feedback is mixed. Further review-level analysis "
            "may help identify improvement areas."
        )

    else:

        st.warning(
            "Positive feedback is relatively low. Review the negative "
            "feedback to identify possible product issues."
        )

    st.caption(
        "Opportunity scores are exploratory indicators created from "
        "application counts, ratings and recorded installs. They are "
        "not validated commercial forecasts."
    )


# ============================================================
# TAB 6 — EXPORT CENTER
# ============================================================

with tab6:

    st.markdown("### Data Export Center")

    st.write(
        "Download cleaned datasets, customer sentiment reports "
        "and category performance information."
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
    ].to_csv(
        index=False
    ).encode("utf-8")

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
        st.metric(
            "Applications",
            format_number(len(filtered_apps))
        )

    with e2:
        st.metric(
            "Reviews",
            format_number(len(filtered_reviews))
        )

    with e3:
        st.metric(
            "Categories",
            category_data["Category"].nunique()
        )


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
    <span style="
        color:#65e990;
        font-weight:700;
        letter-spacing:2px;
    ">
        APPMARKET INTELLIGENCE
    </span>

    <br>

    Google Play Store Market & Sentiment Analytics

    <br>

    Built with Python, Pandas, Plotly, VADER and Streamlit

    <br>

    Educational data analytics project. Findings depend on the
    uploaded datasets and are not official Google Play Store statistics.
</div>
""")
