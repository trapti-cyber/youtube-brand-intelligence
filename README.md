# YouTube Brand Intelligence & Consumer Sentiment Analytics Platform
## Live Demo

**Try the dashboard here:** [YouTube Brand Intelligence Dashboard](https://youtube-brand-intelligence-dkczqy7phz6pnflmohrvdw.streamlit.app/)

**GitHub Repository:** [View Source Code](https://github.com/trapti-cyber/youtube-brand-intelligence)

## Project Overview

The YouTube Brand Intelligence Platform is a data analytics project that analyses YouTube videos and consumer comments to understand brand performance and customer sentiment.

The project compares four sports footwear brands:

- Nike
- Adidas
- Puma
- ASICS

It uses Python, Pandas, sentiment analysis and Streamlit to transform YouTube data into meaningful business insights through an interactive dashboard.

## Key Features

- **Brand Performance Analysis:** Compare video views, likes, comments and engagement rates.
- **Consumer Sentiment Analysis:** Categorise comments into Positive, Neutral and Negative sentiments.
- **Brand Comparison:** Analyse customer sentiment across different brands.
- **Consumer Comment Explorer:** Search comments and filter them by brand and sentiment.
- **Interactive Dashboard:** Explore KPIs, charts and consumer insights through Streamlit.
- **Multilingual Comment Support:** Display saved English translations when available.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| YouTube Data API | Collect YouTube data |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| VADER | Sentiment analysis |
| Scikit-learn | Text feature extraction and machine learning |
| TF-IDF | Text vectorisation |
| Plotly | Interactive visualisations |
| Streamlit | Dashboard development |

## Project Workflow

1. Collect YouTube video and comment data.
2. Clean and preprocess the collected datasets.
3. Perform exploratory data analysis.
4. Calculate engagement metrics.
5. Analyse consumer sentiment.
6. Explore consumer feedback by brand.
7. Present insights through an interactive Streamlit dashboard.

## Dashboard Pages

### 1. Overview
Displays total videos, views, comments and brands analysed.

### 2. Brand Performance
Compares brand-level views, likes, comments and engagement rates.

### 3. Sentiment Analysis
Visualises positive, neutral and negative consumer feedback.

### 4. Consumer Comment Explorer
Allows users to search comments and filter feedback by brand and sentiment.

## Project Structure

```text
YT BRAND PROJECT/
│
├── data/
│   ├── raw/
│   │   ├── videos.csv
│   │   ├── videos_cleaned.csv
│   │   ├── comments.csv
│   │   └── comments_with_sentiment.csv
│   │
│   └── processed/
│       ├── final_sentiment_dataset.csv
│       ├── tfidf_sample.csv
│       └── comments_translated_en.csv
│
├── models/
│
├── week5_day1.py
├── main.py
├── comments.py
├── video_details.py
├── requirements.txt
└── README.md
```

*The structure above describes the intended project organisation. Keep only files and folders that actually exist in your repository.*

## How to Run the Dashboard

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd "YT BRAND PROJECT"
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the dashboard

```bash
python -m streamlit run week5_day1.py
```

## Key Insights

Based on the analysed project dataset:

- Adidas recorded the highest total video views.
- ASICS recorded the highest average views per video.
- Puma recorded the highest average engagement rate.
- Nike recorded the highest positive sentiment percentage among the analysed comments.

These insights reflect the collected sample and should not be treated as representative of all customers.

## Limitations

- The analysis is based on collected YouTube data.
- VADER is primarily designed for English-language social media text.
- Multilingual comments may require translation before sentiment analysis.
- Engagement scores are based on project-defined calculations.
- Results depend on the available data and collection period.

## Future Improvements

- Improve multilingual sentiment analysis.
- Add advanced machine learning models.
- Improve product-topic classification.
- Add date-based dashboard filters.
- Deploy the dashboard online.

## Author

**Trapti Soni**

B.Tech – Mechanical Engineering

Interested in Python, Data Analytics, Artificial Intelligence and Machine Learning.
