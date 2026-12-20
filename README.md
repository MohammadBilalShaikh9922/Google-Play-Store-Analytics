# 📱 AppMarket Intelligence
### Google Play Store Market & Sentiment Analytics Platform

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Sentiment%20Analysis-8A2BE2?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge" />
</p>

<p align="center">
  <b>Turn app-store data into market intelligence.</b><br/>
  Explore application performance, discover market trends, and understand user opinions through interactive analytics and NLP-powered sentiment analysis.
</p>

---

## 🌐 Project Overview

**AppMarket Intelligence** is an interactive data analytics and business intelligence platform built to analyze the Google Play Store ecosystem.

It combines application metadata, user reviews, exploratory data analysis, and Natural Language Processing to uncover meaningful insights about app popularity, ratings, pricing strategies, category competition, and customer sentiment.

The platform transforms raw Google Play Store datasets into an intuitive analytical workspace with interactive visualizations, business insights, and downloadable reports.

## ✨ Core Capabilities

| Module | Description |
|---|---|
| 📊 Market Overview | Explore application distribution, categories, ratings, and installs. |
| 📈 Market Analysis | Discover category trends and application popularity. |
| ⭐ Ratings Intelligence | Analyze ratings, reviews, and application performance. |
| 💰 Pricing Analytics | Compare free and paid applications and pricing patterns. |
| 🧠 Sentiment Intelligence | Understand positive, neutral, and negative user feedback. |
| 💡 Business Insights | Identify potential market gaps and business opportunities. |
| 📥 Export Center | Download analytical reports and processed datasets. |

## 🧠 Intelligence Features

### 01 — Market Intelligence
- Total application and category analysis.
- Category-wise application distribution.
- Install and review performance.
- Most popular and most reviewed applications.
- Market-level performance comparisons.

### 02 — Ratings & Pricing Intelligence
- Application rating distribution.
- Free vs. paid application comparison.
- Price distribution analysis.
- Reviews vs. installs relationship.
- Identification of highly rated applications.

### 03 — NLP Sentiment Intelligence
- Automated user-review sentiment scoring using VADER.
- Positive, neutral, and negative sentiment classification.
- Application-level sentiment summaries.
- Category-level sentiment analysis.
- Positive and negative review word clouds.

### 04 — Business Opportunity Discovery
- Identification of popular applications with comparatively lower ratings.
- Discovery of strong-performing applications.
- Category competition analysis.
- Exploratory business opportunity classification.

### 05 — Interactive Reporting
- Dynamic Plotly visualizations.
- Downloadable CSV reports.
- Processed sentiment datasets.
- Analytical outputs for further investigation.

## 🖥️ Dashboard Preview

The dashboard provides an interactive workspace with dedicated analytical sections.

| Dashboard Section | Focus |
|---|---|
| Overview | Key performance indicators and market summary |
| Market Analysis | Categories, installs, and popularity |
| Ratings & Pricing | Rating behaviour and pricing patterns |
| Sentiment Intelligence | User feedback and sentiment distribution |
| Business Insights | Market opportunities and performance |
| Export Center | Downloadable reports |

## 🛠️ Technology Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,pandas,sklearn,matplotlib,jupyter" />
</p>

| Technology | Application |
|---|---|
| Python | Core development |
| Pandas | Data processing and cleaning |
| NumPy | Numerical analysis |
| Matplotlib | Statistical visualization |
| Seaborn | Exploratory data visualization |
| Plotly | Interactive charts |
| Scikit-learn | Supporting analytical workflows |
| VADER Sentiment | Natural Language Processing |
| WordCloud | Text visualization |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Exploratory data analysis |

## 📂 Dataset

**Source:** [Google Play Store Apps — Kaggle](https://www.kaggle.com/datasets/lava18/google-play-store-apps)

The project uses two datasets:

**1. Google Play Store Apps**
- Application name
- Category
- Rating
- Reviews
- Installs
- Price
- Content rating
- Other application attributes

**2. Google Play Store User Reviews**
- Application name
- User review text
- Translated review
- Sentiment classification fields
- Sentiment polarity and subjectivity

The original CSV files are not included in the repository. Download them from Kaggle and upload them through the dashboard.

## ⚙️ Installation & Execution

### Step 1 — Clone Repository

```bash
git clone https://github.com/MohammadBilalShaikh9922/Google-Play-Store-Analytics.git
```

### Step 2 — Enter Project Directory

```bash
cd Google-Play-Store-Analytics
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Launch Dashboard

```bash
streamlit run app.py
```

### Step 5 — Upload Dataset

Upload the following files through the dashboard sidebar:

- `googleplaystore.csv`
- `googleplaystore_user_reviews.csv`

The dashboard will process the uploaded datasets and generate the analytical views.

## 🔬 Data Analytics Workflow

```text
Google Play Store Datasets
          │
          ▼
    Data Inspection
          │
          ▼
  Data Cleaning & Processing
          │
          ▼
 Exploratory Data Analysis
          │
          ├───────────────┐
          ▼               ▼
 Market Analytics   Sentiment Analysis
          │               │
          └───────┬───────┘
                  ▼
          Business Insights
                  │
                  ▼
        Interactive Dashboard
                  │
                  ▼
          Exportable Reports
```

## 📁 Repository Structure

```text
Google-Play-Store-Analytics/
│
├── data/
│
├── notebooks/
│   └── google_play_store_analysis.ipynb
│
├── outputs/
│
├── assets/
│
├── app.py
├── analysis.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 📌 Key Analytical Outcomes

The platform is designed to help answer questions such as:

- Which app categories have the highest application concentration?
- Which applications attract the most installations?
- Do paid applications demonstrate different rating patterns?
- How does review volume relate to application popularity?
- Which categories receive more positive or negative feedback?
- Where might new applications find opportunities in the market?

## ⚠️ Limitations & Considerations

- The dataset is historical and does not represent live Google Play Store information.
- VADER provides automated sentiment estimates and may not capture sarcasm or contextual meaning.
- Install counts are dataset-provided estimates.
- Install count multiplied by app price is a theoretical revenue proxy, not actual business revenue.
- Identified business opportunities are exploratory insights rather than guaranteed outcomes.

## 🚀 Future Enhancements

- Live Google Play Store data integration.
- Advanced NLP models for contextual sentiment classification.
- Application success prediction.
- Competitor benchmarking.
- More advanced category-level market forecasting.
- Automated analytical report generation.

## 👨‍💻 Developed By

**Mohammad Bilal Shaikh**

B.E. Computer Engineering | Aspiring Data Analyst | AI/ML Developer

<p>
  <a href="https://github.com/MohammadBilalShaikh9922">GitHub</a> •
  <a href="https://www.linkedin.com/in/mohammad-bilal-shaikh-2a73b3327/">LinkedIn</a> •
  <a href="https://mohammad-bilal-portfolio.onrender.com">Portfolio</a>
</p>

---

<p align="center">
  <b>APP MARKET INTELLIGENCE</b><br/>
  <i>Analyze the market. Understand the users. Discover the opportunities.</i>
</p>

<p align="center">
  ⭐ If you find this project useful, consider starring the repository!
</p>
