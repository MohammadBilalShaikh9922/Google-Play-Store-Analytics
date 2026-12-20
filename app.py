
# ============================================================
# APPMARKET INTELLIGENCE
# Google Play Store Market & Sentiment Analytics
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import io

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
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 15% 5%, rgba(25, 100, 65, 0.15), transparent 30%),
        #080c0a;
    color: #e9f5ed;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background: #0d1510;
    border-right: 1px solid #203c2b;
}

.hero {
    background: linear-gradient(120deg, #11251a, #0b1510);
    border: 1px solid #28583b;
    border-radius: 20px;
    padding: 35px;
    margin-bottom: 28px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.25);
}

.hero-tag {
    color: #69e998;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-bottom: 12px;
}

.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(35px, 5vw, 58px);
    font-weight: 700;
    color: #f1fff5;
    margin: 0;
}

.hero h1 span {
    color: #55df87;
}

.hero p {
    color: #a8bdae;
    font-size: 16px;
    margin-top: 12px;
    max-width: 750px;
}

.hero-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 22px;
}

.hero-chip {
    border: 1px solid #315c40;
    color: #aeeac1;
    background: rgba(75, 180, 110, 0.08);
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 12px;
}

.metric-card {
    background: linear-gradient(145deg, #14231a, #0d1711);
    border: 1px solid #294d36;
    border-radius: 15px;
    padding: 20px;
    min-height: 120px;
}

.metric-label {
    color: #9eb5a5;
    font-size: 12px;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.metric-value {
    font-family: 'Space Grotesk', sans-serif;
    color: #65e990;
    font-size: 29px;
    font-weight: 700;
    margin-top: 10px;
}

.metric-note {
    color: #809b89;
    font-size: 11px;
    margin-top: 5px;
}

.section-heading {
    color: #e7f8eb;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 22px;
    font-weight: 600;
    margin: 22px 0 12px 0;
}

div[data-testid="stMetric"] {
    background: #122017;
    border: 1px solid #294d36;
    border-radius: 13px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #a8c0ae;
}

div[data-testid="stMetricValue"] {
    color: #65e990;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #0d1711;
    padding: 8px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    color: #a8c0ae;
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
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #286039;
    border-color: #65e990;
    color: white;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# DATA PROCESSING FUNCTIONS
# ============================================================

@st.cache_data(show_spinner=False)
def load_apps(file_bytes):
    df = pd.read_csv(
        io.BytesIO(file_bytes),
        encoding="utf-8",
        on_bad_lines="skip"
    )

    df = df.drop_duplicates()
    df = df.dropna(subset=["App"])

    df["App"] = df["App"].astype(str).str.strip()
    df["Category"] = df["Category"].astype(str).str.strip()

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
        df["Installs"]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("+", "", regex=False),
        errors="coerce"
    )

    df["Price"] = pd.to_numeric(
        df["Price"]
        .astype(str)
        .str.replace("$", "", regex=False),
        errors="coerce"
    )

    df = df.dropna(subset=["Reviews", "Installs", "Price"])

    df = df[
        (df["Reviews"] >= 0)
        & (df["Installs"] >= 0)
        & (df["Price"] >= 0)
    ]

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

    scores = [
        analyzer.polarity_scores(str(text))["compound"]
        for text in review_texts
    ]

    return scores


def classify_sentiment(score):

    if score >= 0.05:
        return "Positive"

    elif score <= -0.05:
        return "Negative"

    return "Neutral"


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


# ============================================================
# HERO HEADER
# ============================================================

st.html("""
<div class="hero">

    <div class="hero-tag">
        ✦ GOOGLE PLAY STORE MARKET INTELLIGENCE
    </div>

    <h1>AppMarket<span>.</span></h1>

    <p>
        Decode the mobile application market. Explore app popularity,
        ratings, pricing and customer sentiment to discover
        meaningful business opportunities.
    </p>

    <div class="hero-meta">
        <span class="hero-chip">✦ Market Analytics</span>
        <span class="hero-chip">◈ Sentiment Intelligence</span>
        <span class="hero-chip">⌁ Data Visualization</span>
        <span class="hero-chip">● Interactive Dashboard</span>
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

    st.divider()

    st.markdown("### ⚙️ Workspace Information")

    st.caption("Analysis Engine")
    st.success("Ready for analysis")

    st.caption("Sentiment Engine")
    st.info("VADER Sentiment Analysis")

    st.caption("Dashboard Version")
    st.write("1.0.0")

    st.divider()

    st.caption(
        "APP MARKET INTELLIGENCE | DATA ANALYTICS PROJECT"
    )


# ============================================================
# EMPTY STATE
# ============================================================

if apps_file is None or reviews_file is None:

    
    st.markdown("""
    <div style="
        text-align: center;
        padding: 55px 25px;
        margin: 25px 0;
        background: linear-gradient(145deg, #0b1710, #101e15);
        border: 1px solid rgba(101, 233, 144, 0.20);
        border-radius: 20px;
    ">
    
        <div style="
            font-size: 55px;
            margin-bottom: 18px;
        ">
            📊
        </div>
    
        <h2 style="
            color: #eaffef;
            font-size: 27px;
            font-weight: 800;
            margin-bottom: 15px;
        ">
            Welcome to AppMarket Intelligence
        </h2>
    
        <p style="
            color: #a9c3af;
            font-size: 15px;
            line-height: 1.8;
            max-width: 650px;
            margin: auto;
        ">
            Upload both Google Play Store CSV datasets from the sidebar
            to activate your analytics workspace and discover meaningful
            market insights.
        </p>
    
        <div style="
            display: inline-block;
            margin-top: 25px;
            padding: 10px 18px;
            border-radius: 30px;
            background: rgba(101, 233, 144, 0.08);
            border: 1px solid rgba(101, 233, 144, 0.20);
            color: #65e990;
            font-size: 12px;
            font-weight: 600;
        ">
            ● WAITING FOR DATASETS
        </div>
    
    </div>
    """, unsafe_allow_html=True)


        <div style="font-size:45px;">📊</div>

        <h2 style="color:#eaffef;">
            Welcome to AppMarket Intelligence
        </h2>

        <p style="color:#a9c3af;">
            Upload both Google Play Store CSV datasets from the sidebar
            to activate the analytics workspace.
        </p>

        <p style="color:#65e990;font-size:13px;">
            Waiting for application and customer review datasets...
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.stop()


# ============================================================
# LOAD DATA
# ============================================================

try:

    with st.spinner("Processing application datasets..."):

        apps = load_apps(apps_file.getvalue())

        reviews = load_reviews(reviews_file.getvalue())

        if apps.empty:
            st.error("No valid application records found.")
            st.stop()

        if reviews.empty:
            st.error("No valid customer reviews found.")
            st.stop()

        reviews["VADER_Score"] = calculate_sentiment(
            tuple(reviews["Translated_Review"].astype(str))
        )

        reviews["Sentiment"] = (
            reviews["VADER_Score"].apply(classify_sentiment)
        )

except Exception as error:

    st.error(f"Unable to process datasets: {error}")
    st.stop()


# ============================================================
# CALCULATE KPIs
# ============================================================

total_apps = len(apps)

total_categories = apps["Category"].nunique()

average_rating = apps["Rating"].mean()

total_installs = apps["Installs"].sum()

total_reviews = len(reviews)

positive_percentage = (
    reviews["Sentiment"].eq("Positive").mean() * 100
)


# ============================================================
# KPI SECTION
# ============================================================

st.markdown('<div class="section-heading">◈ Market Overview</div>',
            unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Total Applications", format_number(total_apps))

with c2:
    st.metric("Market Categories", total_categories)

with c3:
    st.metric(
        "Average Rating",
        f"{average_rating:.2f} / 5" if pd.notna(average_rating) else "N/A"
    )

with c4:
    st.metric("Recorded Installs", format_number(total_installs))


c5, c6, c7 = st.columns(3)

with c5:
    st.metric("Customer Reviews", format_number(total_reviews))

with c6:
    st.metric("Positive Sentiment", f"{positive_percentage:.1f}%")

with c7:
    st.metric("Paid Applications", int((apps["Type"] == "Paid").sum()))


st.divider()


# ============================================================
# PREPARE ANALYTICS
# ============================================================

category_data = (
    apps.groupby("Category")
    .agg(
        App_Count=("App", "count"),
        Average_Rating=("Rating", "mean"),
        Total_Installs=("Installs", "sum"),
        Total_Reviews=("Reviews", "sum")
    )
    .reset_index()
    .sort_values("App_Count", ascending=False)
)

sentiment_counts = (
    reviews["Sentiment"].value_counts()
    .reindex(["Positive", "Neutral", "Negative"], fill_value=0)
    .reset_index()
)

sentiment_counts.columns = ["Sentiment", "Review_Count"]

type_data = apps["Type"].value_counts().reset_index()
type_data.columns = ["Type", "App_Count"]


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
            hole=0.58,
            title="Free vs Paid Applications",
            color_discrete_sequence=["#55df87", "#e7b65b"]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        top_categories = category_data.head(10)

        fig = px.bar(
            top_categories,
            x="App_Count",
            y="Category",
            orientation="h",
            title="Top 10 Categories by App Count",
            color="App_Count",
            color_continuous_scale="Greens"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Market Highlights")

    best_category = category_data.iloc[0]["Category"]

    st.info(
        f"The largest category by application count is **{best_category}**."
    )

    st.caption(
        "Install totals are sums of the dataset's recorded install figures, "
        "not verified unique users."
    )


# ============================================================
# TAB 2 — MARKET ANALYSIS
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

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_tickangle=-45
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.scatter(
            category_data,
            x="App_Count",
            y="Average_Rating",
            size="Total_Installs",
            hover_name="Category",
            title="Category Competition vs Average Rating",
            color="Average_Rating",
            color_continuous_scale="Greens"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Category Performance Table")

    st.dataframe(
        category_data.round(2),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# TAB 3 — RATINGS & PRICING
# ============================================================

with tab3:

    st.markdown("### Application Ratings & Pricing")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            apps.dropna(subset=["Rating"]),
            x="Rating",
            nbins=20,
            title="Application Rating Distribution",
            color_discrete_sequence=["#55df87"]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.box(
            apps,
            x="Type",
            y="Rating",
            color="Type",
            title="Ratings: Free vs Paid Applications",
            color_discrete_sequence=["#55df87", "#e7b65b"]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Paid Application Pricing")

    paid = apps[
        (apps["Type"] == "Paid")
        & (apps["Price"] > 0)
    ]

    if not paid.empty:

        fig = px.histogram(
            paid,
            x="Price",
            nbins=30,
            title="Paid Application Price Distribution",
            color_discrete_sequence=["#65e990"]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Most Expensive Applications")

        st.dataframe(
            paid.sort_values(
                "Price", ascending=False
            )[
                ["App", "Category", "Price", "Rating", "Installs"]
            ].head(15),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No paid applications were found in the uploaded dataset.")


# ============================================================
# TAB 4 — SENTIMENT INTELLIGENCE
# ============================================================

with tab4:

    st.markdown("### Customer Sentiment Analysis")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            sentiment_counts,
            names="Sentiment",
            values="Review_Count",
            hole=0.55,
            title="Customer Sentiment Distribution",
            color="Sentiment",
            color_discrete_map={
                "Positive": "#55df87",
                "Neutral": "#e7b65b",
                "Negative": "#e66c6c"
            }
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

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

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Sentiment Score Distribution")

    fig = px.histogram(
        reviews,
        x="VADER_Score",
        nbins=30,
        title="VADER Compound Sentiment Scores",
        color_discrete_sequence=["#55df87"]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Sample Customer Reviews")

    selected_sentiment = st.selectbox(
        "Filter reviews by sentiment",
        ["All", "Positive", "Neutral", "Negative"]
    )

    if selected_sentiment == "All":
        filtered_reviews = reviews
    else:
        filtered_reviews = reviews[
            reviews["Sentiment"] == selected_sentiment
        ]

    st.dataframe(
        filtered_reviews[
            ["App", "Translated_Review", "VADER_Score", "Sentiment"]
        ].head(100),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Sentiment is estimated using VADER and should not be treated "
        "as verified customer opinion."
    )


# ============================================================
# TAB 5 — BUSINESS INSIGHTS
# ============================================================

with tab5:

    st.markdown("### Business Opportunity Intelligence")

    popular_low_rated = apps[
        (apps["Installs"] >= 100000)
        & (apps["Rating"] < 4.0)
    ].sort_values("Installs", ascending=False)

    strong_apps = apps[
        (apps["Rating"] >= 4.5)
        & (apps["Reviews"] >= 1000)
    ].sort_values("Reviews", ascending=False)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Popular Apps Needing Attention")

        st.caption(
            "Apps with at least 100K recorded installs and ratings below 4."
        )

        st.dataframe(
            popular_low_rated[
                ["App", "Category", "Rating", "Installs"]
            ].head(15),
            use_container_width=True,
            hide_index=True
        )

    with col2:

        st.markdown("#### Strong Customer Performance")

        st.caption(
            "Apps with ratings of at least 4.5 and 1,000 reviews."
        )

        st.dataframe(
            strong_apps[
                ["App", "Category", "Rating", "Reviews"]
            ].head(15),
            use_container_width=True,
            hide_index=True
        )

    st.markdown("### Category Sentiment")

    app_sentiment = (
        reviews.groupby("App")
        .agg(
            Average_Sentiment=("VADER_Score", "mean"),
            Review_Count=("VADER_Score", "count")
        )
        .reset_index()
    )

    app_sentiment = app_sentiment[
        app_sentiment["Review_Count"] >= 10
    ]

    app_sentiment = app_sentiment.merge(
        apps[["App", "Category"]],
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

    fig = px.bar(
        category_sentiment,
        x="Category",
        y="Average_Sentiment",
        title="Average Customer Sentiment by Category",
        color="Average_Sentiment",
        color_continuous_scale="RdYlGn"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis_tickangle=-45
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        category_sentiment.round(3),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# TAB 6 — EXPORT CENTER
# ============================================================

with tab6:

    st.markdown("### Download Analytics Reports")

    app_csv = apps.to_csv(index=False).encode("utf-8")

    reviews_csv = reviews.to_csv(index=False).encode("utf-8")

    category_csv = category_data.to_csv(
        index=False
    ).encode("utf-8")

    sentiment_csv = reviews[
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

    st.markdown("#### Customer Review Dataset")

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

    st.markdown("#### Full Review Dataset")

    st.download_button(
        "⇩ Download Processed Reviews",
        data=reviews_csv,
        file_name="processed_google_play_reviews.csv",
        mime="text/csv",
        use_container_width=True
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.html("""
<div style="
    text-align:center;
    color:#789582;
    padding:15px;
    font-size:12px;
">

    <span style="color:#65e990;font-weight:700;">
        APPMARKET INTELLIGENCE
    </span>

    <br><br>

    Google Play Store Market & Sentiment Analytics

    <br>

    Built with Python, Pandas, Plotly, VADER and Streamlit

    <br><br>

    Educational data analytics project. Findings are based on the
    supplied datasets and are not official Google Play Store statistics.

</div>
""")
