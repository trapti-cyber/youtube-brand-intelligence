
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Brand Intelligence",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# FILE PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

VIDEO_FILE = BASE_DIR / "data" / "raw" / "videos_cleaned.csv"
COMMENT_FILE = BASE_DIR / "data" / "raw" / "comments_with_sentiment.csv"

PROCESSED_DIR = BASE_DIR / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

TRANSLATED_FILE = PROCESSED_DIR / "comments_translated_en.csv"

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>
    .stApp {
        background-color: #10111B;
        color: #F5F5F7;
    }

    section[data-testid="stSidebar"] {
        background-color: #171827;
    }

    h1, h2, h3 {
        color: #F5F5F7;
    }

    .main-title {
        font-size: 34px;
        font-weight: 700;
        color: #F5F5F7;
        margin-bottom: 5px;
    }

    .subtitle {
        color: #A1A1B5;
        font-size: 15px;
        margin-bottom: 25px;
    }

    div[data-testid="stMetric"] {
        background: #1C1D2B;
        border: 1px solid #303147;
        padding: 14px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        color: #A1A1B5;
    }

    div[data-testid="stMetricValue"] {
        color: #FFFFFF;
    }

    .stButton > button {
        background-color: #8B7CF6;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 9px 18px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #7665E8;
        color: white;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #303147;
        border-radius: 10px;
    }

    hr {
        border-color: #303147;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #1C1D2B;
        border-color: #303147;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_video_data():

    if not VIDEO_FILE.exists():
        return pd.DataFrame()

    df = pd.read_csv(VIDEO_FILE)

    if "brand" in df.columns:
        df["brand"] = (
            df["brand"].astype("string")
            .str.strip().str.lower()
        )

    for col in ["views", "likes", "comments_count"]:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            ).fillna(0)

    return df.reset_index(drop=True)


@st.cache_data
def load_comment_data():

    if not COMMENT_FILE.exists():
        return pd.DataFrame()

    df = pd.read_csv(COMMENT_FILE)

    if "brand" in df.columns:
        df["brand"] = (
            df["brand"].astype("string")
            .str.strip().str.lower()
        )

    if "sentiment" in df.columns:
        df["sentiment"] = (
            df["sentiment"].astype("string")
            .str.strip().str.capitalize()
        )

    if "comment_text" in df.columns:
        df["comment_text"] = (
            df["comment_text"].fillna("").astype(str)
        )

    return df.reset_index(drop=True)


try:
    videos = load_video_data()
    comments = load_comment_data()

except Exception as error:
    st.error(f"Unable to load datasets: {error}")
    st.stop()


if videos.empty:
    st.error("Video dataset is missing or empty.")
    st.stop()

if comments.empty:
    st.error("Comment dataset is missing or empty.")
    st.stop()


required_video_columns = [
    "brand", "views", "likes", "comments_count"
]

required_comment_columns = [
    "brand", "comment_text"
]

missing_video = [
    col for col in required_video_columns
    if col not in videos.columns
]

missing_comments = [
    col for col in required_comment_columns
    if col not in comments.columns
]

if missing_video:
    st.error(f"Missing video columns: {missing_video}")
    st.stop()

if missing_comments:
    st.error(f"Missing comment columns: {missing_comments}")
    st.stop()

# =====================================================
# LOAD EXISTING TRANSLATIONS
# =====================================================

def load_translated_comments():

    if not TRANSLATED_FILE.exists():
        return None

    try:
        saved = pd.read_csv(TRANSLATED_FILE)

        if len(saved) != len(comments):
            return None

        if "comment_text_original" not in saved.columns:
            return None

        if "translated_comment" not in saved.columns:
            return None

        current_text = (
            comments["comment_text"]
            .fillna("").astype(str).tolist()
        )

        saved_text = (
            saved["comment_text_original"]
            .fillna("").astype(str).tolist()
        )

        if current_text != saved_text:
            return None

        return saved.reset_index(drop=True)

    except Exception:
        return None


translated_data = load_translated_comments()

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def prepare_date_trend(data, date_column, value_column):

    if date_column not in data.columns:
        return None

    temp = data.copy()

    temp["_date"] = pd.to_datetime(
        temp[date_column],
        errors="coerce"
    )

    temp = temp.dropna(subset=["_date"])

    if temp.empty:
        return None

    temp["_date"] = temp["_date"].dt.date

    trend = (
        temp.groupby("_date")[value_column]
        .sum()
        .sort_index()
    )

    if len(trend) < 2:
        return None

    return trend


def show_kpi(title, value, trend=None, fallback=None):

    with st.container(border=True):

        st.metric(title, value)

        if trend is not None and len(trend) >= 2:

            st.line_chart(
                trend,
                height=65,
                use_container_width=True
            )

        elif fallback is not None and not fallback.empty:

            st.bar_chart(
                fallback,
                height=65,
                use_container_width=True
            )

        else:
            st.caption("Not enough historical data for a trend.")


def get_brand_distribution(data, value_column=None):

    if data.empty or "brand" not in data.columns:
        return pd.Series(dtype="float64")

    if value_column and value_column in data.columns:
        return data.groupby("brand")[value_column].sum()

    return data.groupby("brand").size()

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("Brand Intelligence")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Brand Performance",
        "Sentiment Analysis",
        "Consumer Comment Explorer"
    ]
)

st.sidebar.markdown("---")

all_brands = sorted(
    set(videos["brand"].dropna().unique()) |
    set(comments["brand"].dropna().unique())
)

selected_brands = st.sidebar.multiselect(
    "Select Brands",
    options=all_brands,
    default=all_brands,
    format_func=lambda x: x.upper()
)

st.sidebar.markdown("---")
st.sidebar.caption("YouTube Brand Intelligence Platform")

# Apply global brand filters

filtered_videos = videos[
    videos["brand"].isin(selected_brands)
].copy()

filtered_comments = comments[
    comments["brand"].isin(selected_brands)
].copy()

# =====================================================
# HEADER
# =====================================================

st.markdown(
    '<div class="main-title">YouTube Brand Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Consumer insights and brand performance analytics'
    '</div>',
    unsafe_allow_html=True
)

# =====================================================
# OVERVIEW PAGE
# =====================================================

if page == "Overview":

    st.subheader("Platform Overview")

    total_videos = len(filtered_videos)
    total_views = int(filtered_videos["views"].sum())
    total_comments = len(filtered_comments)
    total_brands = filtered_videos["brand"].nunique()

    views_trend = prepare_date_trend(
        filtered_videos,
        "published_at",
        "views"
    )

    videos_trend = None

    if "published_at" in filtered_videos.columns:

        temp = filtered_videos.copy()

        temp["_date"] = pd.to_datetime(
            temp["published_at"], errors="coerce"
        )

        temp = temp.dropna(subset=["_date"])

        if not temp.empty:

            temp["_date"] = temp["_date"].dt.date

            videos_trend = (
                temp.groupby("_date").size().sort_index()
            )

            if len(videos_trend) < 2:
                videos_trend = None

    # Count comments by date rather than summing comment likes
    comments_trend = None

    if "published_at" in filtered_comments.columns:

        temp = filtered_comments.copy()

        temp["_date"] = pd.to_datetime(
            temp["published_at"], errors="coerce"
        )

        temp = temp.dropna(subset=["_date"])

        if not temp.empty:

            temp["_date"] = temp["_date"].dt.date

            comments_trend = temp.groupby("_date").size().sort_index()

            if len(comments_trend) < 2:
                comments_trend = None

    brand_video_distribution = get_brand_distribution(
        filtered_videos
    )

    brand_comment_distribution = get_brand_distribution(
        filtered_comments
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        show_kpi(
            "Total Videos",
            f"{total_videos:,}",
            videos_trend,
            brand_video_distribution
        )

    with c2:
        show_kpi(
            "Total Views",
            f"{total_views:,}",
            views_trend,
            get_brand_distribution(filtered_videos, "views")
        )

    with c3:
        show_kpi(
            "Total Comments",
            f"{total_comments:,}",
            comments_trend,
            brand_comment_distribution
        )

    with c4:
        show_kpi(
            "Brands Analysed",
            f"{total_brands:,}",
            fallback=brand_video_distribution
        )

    st.markdown("---")

    left, right = st.columns(2)

    with left:

        st.subheader("Views by Brand")

        brand_views = (
            filtered_videos.groupby("brand", as_index=False)["views"]
            .sum()
        )

        if not brand_views.empty:

            fig = px.bar(
                brand_views,
                x="brand",
                y="views",
                color="brand",
                template="plotly_dark",
                title="Total Views"
            )

            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("No video data for selected brands.")

    with right:

        st.subheader("Comments by Brand")

        brand_comments = (
            filtered_comments.groupby("brand")
            .size()
            .reset_index(name="total_comments")
        )

        if not brand_comments.empty:

            fig = px.bar(
                brand_comments,
                x="brand",
                y="total_comments",
                color="brand",
                template="plotly_dark",
                title="Total Comments"
            )

            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("No comment data for selected brands.")

# =====================================================
# BRAND PERFORMANCE PAGE
# =====================================================

elif page == "Brand Performance":

    st.subheader("Brand Performance Analysis")

    if filtered_videos.empty:

        st.warning("Select at least one brand from the sidebar.")

    else:

        count_column = (
            "video_id" if "video_id" in filtered_videos.columns
            else "brand"
        )

        brand_summary = (
            filtered_videos.groupby("brand", as_index=False)
            .agg(
                total_videos=(count_column, "count"),
                total_views=("views", "sum"),
                total_likes=("likes", "sum"),
                total_comments=("comments_count", "sum")
            )
        )

        st.dataframe(
            brand_summary,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        left, right = st.columns(2)

        with left:

            fig = px.bar(
                brand_summary,
                x="brand",
                y="total_views",
                color="brand",
                title="Total Views by Brand",
                template="plotly_dark"
            )

            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        with right:

            fig = px.bar(
                brand_summary,
                x="brand",
                y="total_likes",
                color="brand",
                title="Total Likes by Brand",
                template="plotly_dark"
            )

            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        st.subheader("Engagement Rate")

        engagement = filtered_videos.copy()

        engagement["engagement_rate"] = (
            (
                engagement["likes"] +
                engagement["comments_count"]
            ) / engagement["views"].replace(0, pd.NA)
        ) * 100

        engagement_summary = (
            engagement.groupby("brand", as_index=False)
            ["engagement_rate"].mean()
        )

        fig = px.bar(
            engagement_summary,
            x="brand",
            y="engagement_rate",
            color="brand",
            title="Average Engagement Rate",
            template="plotly_dark"
        )

        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

# =====================================================
# SENTIMENT ANALYSIS PAGE
# =====================================================

elif page == "Sentiment Analysis":

    st.subheader("Consumer Sentiment Analysis")

    if filtered_comments.empty:

        st.warning("Select at least one brand from the sidebar.")

    elif "sentiment" not in filtered_comments.columns:

        st.warning("Sentiment column is missing.")

    else:

        sentiment_counts = (
            filtered_comments["sentiment"]
            .value_counts()
            .reset_index()
        )

        sentiment_counts.columns = ["sentiment", "count"]

        positive = int(
            sentiment_counts.loc[
                sentiment_counts["sentiment"] == "Positive", "count"
            ].sum()
        )

        neutral = int(
            sentiment_counts.loc[
                sentiment_counts["sentiment"] == "Neutral", "count"
            ].sum()
        )

        negative = int(
            sentiment_counts.loc[
                sentiment_counts["sentiment"] == "Negative", "count"
            ].sum()
        )

        c1, c2, c3 = st.columns(3)

        c1.metric("Positive Comments", f"{positive:,}")
        c2.metric("Neutral Comments", f"{neutral:,}")
        c3.metric("Negative Comments", f"{negative:,}")

        st.markdown("---")

        left, right = st.columns(2)

        with left:

            st.subheader("Overall Sentiment")

            fig = px.pie(
                sentiment_counts,
                names="sentiment",
                values="count",
                hole=0.55,
                template="plotly_dark"
            )

            st.plotly_chart(fig, use_container_width=True)

        with right:

            st.subheader("Sentiment by Brand")

            sentiment_brand = (
                filtered_comments.groupby(["brand", "sentiment"])
                .size()
                .reset_index(name="count")
            )

            fig = px.bar(
                sentiment_brand,
                x="brand",
                y="count",
                color="sentiment",
                barmode="group",
                template="plotly_dark"
            )

            st.plotly_chart(fig, use_container_width=True)

# =====================================================
# CONSUMER COMMENT EXPLORER
# =====================================================

elif page == "Consumer Comment Explorer":

    st.subheader("Consumer Comment Explorer")

    st.caption(
        "Search and analyse consumer feedback across brands."
    )

    if filtered_comments.empty:

        st.warning("Select at least one brand from the sidebar.")

    else:

        display_comments = filtered_comments.copy()

        # Attach saved translations using original row positions
        if translated_data is not None:

            display_comments["translated_comment"] = (
                translated_data.loc[
                    display_comments.index,
                    "translated_comment"
                ].fillna("").values
            )

        else:

            display_comments["translated_comment"] = ""

        # Search
        search_text = st.text_input(
            "Search comments",
            placeholder="Search for comfort, durability, price..."
        )

        # Filters
        f1, f2 = st.columns(2)

        with f1:

            available_brands = sorted(
                display_comments["brand"]
                .dropna().unique().tolist()
            )

            comment_brand = st.selectbox(
                "Filter by brand",
                ["All Brands"] + available_brands
            )

        with f2:

            if "sentiment" in display_comments.columns:

                available_sentiments = sorted(
                    display_comments["sentiment"]
                    .dropna().unique().tolist()
                )

            else:
                available_sentiments = []

            comment_sentiment = st.selectbox(
                "Filter by sentiment",
                ["All Sentiments"] + available_sentiments
            )

        # Apply brand filter
        if comment_brand != "All Brands":

            display_comments = display_comments[
                display_comments["brand"] == comment_brand
            ]

        # Apply sentiment filter
        if comment_sentiment != "All Sentiments":

            display_comments = display_comments[
                display_comments["sentiment"] == comment_sentiment
            ]

        # Search original and translated text
        if search_text.strip():

            search_value = search_text.strip().lower()

            original_match = (
                display_comments["comment_text"]
                .str.lower().str.contains(
                    search_value, na=False, regex=False
                )
            )

            translated_match = (
                display_comments["translated_comment"]
                .str.lower().str.contains(
                    search_value, na=False, regex=False
                )
            )

            display_comments = display_comments[
                original_match | translated_match
            ]

        # Display language
        show_english = st.checkbox(
            "Display English translations when available",
            value=False,
            disabled=translated_data is None
        )

        display_comments["display_comment"] = (
            display_comments["comment_text"]
        )

        if show_english:

            translated_available = (
                display_comments["translated_comment"]
                .str.strip().ne("")
            )

            display_comments.loc[
                translated_available, "display_comment"
            ] = display_comments.loc[
                translated_available, "translated_comment"
            ]

        # Summary
        st.markdown("---")

        total_filtered = len(display_comments)

        positive_count = 0
        negative_count = 0
        neutral_count = 0

        if "sentiment" in display_comments.columns:

            positive_count = int(
                (display_comments["sentiment"] == "Positive").sum()
            )

            negative_count = int(
                (display_comments["sentiment"] == "Negative").sum()
            )

            neutral_count = int(
                (display_comments["sentiment"] == "Neutral").sum()
            )

        a, b, c, d = st.columns(4)

        a.metric("Matching Comments", f"{total_filtered:,}")
        b.metric("Positive", f"{positive_count:,}")
        c.metric("Neutral", f"{neutral_count:,}")
        d.metric("Negative", f"{negative_count:,}")

        st.markdown("---")

        # Display comments table
        columns_to_show = [
            col for col in [
                "brand",
                "display_comment",
                "sentiment",
                "sentiment_score"
            ]
            if col in display_comments.columns
        ]

        st.dataframe(
            display_comments[columns_to_show].head(200),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Showing up to 200 of {total_filtered:,} matching comments."
        )

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "YouTube Brand Intelligence & Consumer Sentiment Analytics Platform"
)
