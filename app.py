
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

.metric-card {
    background: linear-gradient(145deg,#14251a,#0d1711);
    border: 1px solid #294d36;
    border-radius: 15px;
    padding: 17px;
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

.stButton button, .stDownloadButton button {
    background: #1c432a;
    color: #eaffef;
    border: 1px solid #3c8050;
    border-radius: 9px;
    transition: .2s ease;
}

.stButton button:hover, .stDownloadButton button:hover {
    background: #286039;
    border-color: #65e990;
    color: white;
}

.stTextInput input, .stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #294d36;
    border-radius: 12px;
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

    df.loc[
        ~df["Rating"].between(1,5),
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

    df = df.dropna(subset=["Reviews", "Installs", "Price"])

    df = df[
        (df["Reviews"] >= 0) &
        (df["Installs"] >= 0) &
        (df["Price"] >= 0)
    ].copy()

    if "Type" not in df.columns:
        df["Type"] = np.where(df["Price"] > 0, "Paid", "Free")

    df["Type"] = df["Type"].fillna(
        pd.Series(
            np.where(
                df["Price"].astype(str).str.contains("0", regex=False),
                "Free",
                "Paid"
            ),
            index=df.index
        )
    )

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

    st.markdown("### ⚙️ Workspace")

    st.caption("Analysis Engine")
    st.success("Ready for analysis")

    st.caption("Sentiment Engine")
    st.info("VADER NLP")

    st.caption("Dashboard Version")
    st.write("2.0.0")

    st.divider()

    st.caption("APP MARKET INTELLIGENCE | DATA ANALYTICS")


# ============================================================
# EMPTY STATE
# ============================================================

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
            to activate your interactive analytics workspace.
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


# ============================================================
# LOAD DATA
# ============================================================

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
        default=categories,
        help="Choose one or more categories."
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

    reset_filters = st.button(
        "↺ Reset Filters",
        use_container_width=True
    )

    if reset_filters:
        st.rerun()


# Apply filters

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

    st.warning("No applications match your selected filters.")

    if st.button("Clear filters and show all applications"):
        st.rerun()

    st.stop()


# Keep only reviews associated with filtered applications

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

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.metric("Total Applications", format_number(total_apps))

with c2:
    st.metric("Market Categories", total_categories)

with c3:
    st.metric(
        "Average Rating",
        f"{average_rating:.2f} / 5"
        if pd.notna(average_rating) else "N/A"
    )

with c4:
    st.metric("Recorded Installs", format_number(total_installs))

c5,c6,c7 = st.columns(3)

with c5:
    st.metric("Customer Reviews", format_number(total_review_records))

with c6:
    st.metric("Positive Sentiment", f"{positive_percentage:.1f}%")

with c7:
    st.metric("Paid Applications", int(paid_count))

st.divider()


# ============================================================
# PREPARE ANALYTICS
# ============================================================

category_data = (
    filtered_apps.groupby("Category")
    .agg(
        App_Count=("App","count"),
        Average_Rating=("Rating","mean"),
        Total_Installs=("Installs","sum"),
        Total_Reviews=("Reviews","sum")
    )
    .reset_index()
    .sort_values("App_Count",ascending=False)
)

type_data = (
    filtered_apps["Type"]
    .value_counts()
    .reset_index()
)

type_data.columns = ["Type","App_Count"]

sentiment_counts = (
    filtered_reviews["Sentiment"]
    .value_counts()
    .reindex(["Positive","Neutral","Negative"],fill_value=0)
    .reset_index()
)

sentiment_counts.columns = ["Sentiment","Review_Count"]


# ============================================================
# DASHBOARD TABS
# ============================================================

tab1,tab2,tab3,tab4,tab5,tab6 = st.tabs([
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

    col1,col2 = st.columns(2)

    with col1:

        fig = px.pie(
            type_data,
            names="Type",
            values="App_Count",
            hole=.58,
            title="Free vs Paid Applications",
            color_discrete_sequence=["#55df87","#e7b65b"]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hovertemplate="%{label}<br>Applications: %{value:,}<extra></extra>"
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
            hover_data=["Average_Rating","Total_Installs"]
        )

        fig.update_layout(
            yaxis={"categoryorder":"total ascending"}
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
    ).sort_values("Rating",ascending=False)

    if not best_rated.empty:

        st.info(
            f"**Highest-rated application in the filtered dataset:** "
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
            ["App","Category","Rating","Installs","Type"]
        ].sort_values("Installs",ascending=False).head(10),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# TAB 2 — MARKET ANALYSIS + APP EXPLORER
# ============================================================

with tab2:

    st.markdown("### Category Intelligence")

    col1,col2 = st.columns(2)

    with col1:

        fig = px.bar(
            category_data.sort_values(
                "Total_Installs",ascending=False
            ).head(12),
            x="Category",
            y="Total_Installs",
            title="Top Categories by Recorded Installs",
            color="Total_Installs",
            color_continuous_scale="Greens",
            hover_data=["App_Count","Average_Rating"]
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
        "Most Installs":("Installs",False),
        "Highest Rating":("Rating",False),
        "Most Reviews":("Reviews",False),
        "Lowest Rating":("Rating",True),
        "Lowest Price":("Price",True),
        "Highest Price":("Price",False)
    }

    sort_col,ascending = sort_columns[sort_option]

    explorer_data = explorer_data.sort_values(
        sort_col,
        ascending=ascending,
        na_position="last"
    )

    st.caption(
        f"{len(explorer_data):,} matching applications found."
    )

    st.dataframe(
        explorer_data[
            ["App","Category","Rating","Reviews","Installs","Type","Price"]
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

        d1,d2,d3,d4 = st.columns(4)

        with d1:
            st.metric(
                "Rating",
                f"{app_info['Rating']:.2f}/5"
                if pd.notna(app_info["Rating"]) else "N/A"
            )

        with d2:
            st.metric("Recorded Installs",format_number(app_info["Installs"]))

        with d3:
            st.metric("Reviews",format_number(app_info["Reviews"]))

        with d4:
            st.metric("Price",f"${app_info['Price']:.2f}")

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

    col1,col2 = st.columns(2)

    with col1:

        rating_data = filtered_apps.dropna(
            subset=["Rating"]
        )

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

        fig = px.box(
            filtered_apps.dropna(subset=["Rating"]),
            x="Type",
            y="Rating",
            color="Type",
            title="Ratings: Free vs Paid",
            color_discrete_sequence=["#55df87","#e7b65b"]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("### Paid Application Pricing")

    paid = filtered_apps[
        (filtered_apps["Type"].astype(str).str.lower() == "paid") &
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
            paid.sort_values("Price",ascending=False)[
                ["App","Category","Price","Rating","Installs"]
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
            Applications=("App","count"),
            Average_Rating=("Rating","mean"),
            Average_Price=("Price","mean")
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

        col1,col2 = st.columns(2)

        with col1:

            fig = px.pie(
                sentiment_counts,
                names="Sentiment",
                values="Review_Count",
                hole=.55,
                title="Customer Sentiment Distribution",
                color="Sentiment",
                color_discrete_map={
                    "Positive":"#55df87",
                    "Neutral":"#e7b65b",
                    "Negative":"#e66c6c"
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
                    "Positive":"#55df87",
                    "Neutral":"#e7b65b",
                    "Negative":"#e66c6c"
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
            ["All","Positive","Neutral","Negative"]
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
                ["App","Translated_Review","VADER_Score","Sentiment"]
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
    ].sort_values("Installs",ascending=False)

    strong_apps = filtered_apps[
        (filtered_apps["Rating"] >= 4.5) &
        (filtered_apps["Reviews"] >= 1000)
    ].sort_values("Reviews",ascending=False)

    col1,col2 = st.columns(2)

    with col1:

        st.markdown("#### ⚠️ Popular Apps Needing Attention")

        st.caption(
            "At least 100K recorded installs and ratings below 4."
        )

        st.dataframe(
            popular_low_rated[
                ["App","Category","Rating","Installs"]
            ].head(15),
            use_container_width=True,
            hide_index=True
        )

    with col2:

        st.markdown("#### ✨ Strong Customer Performance")

        st.caption(
            "Ratings of at least 4.5 and 1,000 or more reviews."
        )

        st.dataframe(
            strong_apps[
                ["App","Category","Rating","Reviews"]
            ].head(15),
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    st.markdown("### Category Sentiment Intelligence")

    app_sentiment = (
        filtered_reviews.groupby("App")
        .agg(
            Average_Sentiment=("VADER_Score","mean"),
            Review_Count=("VADER_Score","count")
        )
        .reset_index()
    )

    app_sentiment = app_sentiment[
        app_sentiment["Review_Count"] >= 10
    ]

    app_sentiment = app_sentiment.merge(
        filtered_apps[["App","Category"]],
        on="App",
        how="inner"
    )

    category_sentiment = (
        app_sentiment.groupby("Category")
        .agg(
            Average_Sentiment=("Average_Sentiment","mean"),
            Apps_Analyzed=("App","nunique")
        )
        .reset_index()
        .sort_values("Average_Sentiment",ascending=False)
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

        st.info(
            "There are not enough reviews per application "
            "to calculate category sentiment."
        )

    st.divider()

    st.markdown("### Automated Business Summary")

    if not category_data.empty:

        leading = category_data.iloc[0]

        st.success(
            f"**Market leader by application count:** {leading['Category']}."
        )

    if not strong_apps.empty:

        st.info(
            f"**Strong performers identified:** "
            f"{len(strong_apps):,} applications meet the selected "
            f"rating and review criteria."
        )

    if not popular_low_rated.empty:

        st.warning(
            f"**Potential improvement opportunities:** "
            f"{len(popular_low_rated):,} popular applications "
            f"have ratings below 4."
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

    e1,e2,e3 = st.columns(3)

    with e1:
        st.metric("Applications",format_number(len(filtered_apps)))

    with e2:
        st.metric("Reviews",format_number(len(filtered_reviews)))

    with e3:
        st.metric("Categories",category_data["Category"].nunique())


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
    uploaded datasets and are not official Google Play Store statistics.
</div>
""")
