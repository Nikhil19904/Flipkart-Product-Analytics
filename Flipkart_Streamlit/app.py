import streamlit as st
import pandas as pd
import plotly.express as px
from utils.db_connection import get_connection

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Flipkart Analytics | Insights Studio",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# DESIGN SYSTEM
# =========================================================

BG = "#0A0F1E"
PANEL = "#111B30"
PANEL_2 = "#17243D"
BORDER = "rgba(148, 163, 184, 0.14)"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
BLUE = "#38BDF8"
PURPLE = "#A78BFA"
ORANGE = "#FB923C"
GREEN = "#34D399"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {{
        color-scheme: dark;
        --bg: #0A0F1E;
        --panel: #111B30;
        --border: rgba(148,163,184,.14);
        --text: #F1F5F9;
        --muted: #94A3B8;
        --blue: #38BDF8;
        --purple: #A78BFA;
    }}

    html, body, [class*="css"] {{
        font-family: 'DM Sans', sans-serif;
    }}

    .stApp {{
        background:
            radial-gradient(ellipse at 5% 0%, rgba(56,189,248,.13), transparent 32%),
            radial-gradient(ellipse at 95% 8%, rgba(139,92,246,.13), transparent 30%),
            linear-gradient(145deg,#080D19 0%,#0D1729 50%,#0A1020 100%);
        color: var(--text);
    }}

    [data-testid="stHeader"] {{
        background: rgba(8,15,29,.65);
        backdrop-filter: blur(18px);
    }}

    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg,#101B30 0%,#0A1425 100%);
        border-right: 1px solid var(--border);
    }}

    [data-testid="stSidebar"] > div:first-child {{
        padding-top: 1.2rem;
    }}

    .block-container {{
        max-width: 1540px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }}

    h1,h2,h3,h4 {{
        color: #F8FAFC !important;
        font-family: 'Manrope',sans-serif;
        letter-spacing: -.035em;
    }}

    p,label,.stCaption {{
        color: #A6B4C8;
    }}

    /* METRIC CARDS */

    [data-testid="stMetric"] {{
        background: linear-gradient(145deg,rgba(25,42,68,.96),rgba(15,27,46,.96));
        border: 1px solid rgba(125,211,252,.16);
        border-radius: 20px;
        padding: 21px;
        box-shadow: 0 12px 35px rgba(0,0,0,.20);
        min-height: 120px;
        transition: all .25s ease;
    }}

    [data-testid="stMetric"]:hover {{
        transform: translateY(-4px);
        border-color: rgba(56,189,248,.55);
        box-shadow: 0 15px 38px rgba(14,165,233,.12);
    }}

    [data-testid="stMetricLabel"] {{
        color: #A6B4C8 !important;
        font-size: .83rem;
        font-weight: 700;
    }}

    [data-testid="stMetricValue"] {{
        color: #F8FAFC !important;
        font-size: 1.9rem;
        font-weight: 800;
        font-family: 'Manrope',sans-serif;
    }}

    [data-testid="stMetricDelta"] {{
        font-size: .78rem;
    }}

    /* TABS */

    div[data-testid="stTabs"] {{
        background: rgba(17,27,48,.75);
        border: 1px solid var(--border);
        border-radius: 17px;
        padding: 8px 10px 0;
    }}

    div[data-testid="stTabs"] button {{
        color: #9AAAC0;
        font-weight: 700;
        border-radius: 11px 11px 0 0;
        padding: .8rem 1rem;
        transition: all .2s ease;
    }}

    div[data-testid="stTabs"] button[aria-selected="true"] {{
        color: #67D5FF;
        border-bottom-color: #38BDF8;
    }}

    /* BUTTONS */

    div[data-testid="stButton"] > button,
    div[data-testid="stDownloadButton"] > button {{
        border-radius: 12px;
        border: 1px solid rgba(56,189,248,.32);
        background: linear-gradient(115deg,#0284C7,#4F46E5);
        color: white;
        font-weight: 800;
        min-height: 2.8rem;
        box-shadow: 0 8px 22px rgba(2,132,199,.17);
        transition: all .22s ease;
    }}

    div[data-testid="stButton"] > button:hover,
    div[data-testid="stDownloadButton"] > button:hover {{
        border-color: #7DD3FC;
        filter: brightness(1.15);
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(56,189,248,.2);
    }}

    /* INPUTS */

    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input {{
        background: #0C172A;
        color: #F8FAFC;
        border: 1px solid rgba(148,163,184,.2);
        border-radius: 12px;
        min-height: 2.8rem;
    }}

    div[data-baseweb="select"] > div {{
        background: #0C172A;
        border-color: rgba(148,163,184,.2);
        border-radius: 12px;
    }}

    /* DATA TABLES */

    [data-testid="stDataFrame"] {{
        border: 1px solid var(--border);
        border-radius: 16px;
        overflow: hidden;
    }}

    [data-testid="stAlert"] {{
        border-radius: 14px;
    }}

    /* CHARTS */

    [data-testid="stPlotlyChart"] {{
        background: linear-gradient(145deg,rgba(20,34,55,.78),rgba(13,24,41,.72));
        border: 1px solid rgba(148,163,184,.14);
        border-radius: 19px;
        padding: 9px;
        margin: 7px 0 18px;
        box-shadow: 0 10px 30px rgba(0,0,0,.12);
    }}

    /* TOP HEADER */

    .app-topbar {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 14px;
        padding: 12px 3px 20px;
        margin-bottom: 10px;
        border-bottom: 1px solid var(--border);
    }}

    .brand-lockup {{
        display: flex;
        align-items: center;
        gap: 12px;
        color: #F8FAFC;
        font-weight: 800;
        letter-spacing: -.025em;
    }}

    .brand-mark {{
        display: grid;
        place-items: center;
        width: 42px;
        height: 42px;
        border-radius: 14px;
        background: linear-gradient(135deg,#0EA5E9,#6366F1);
        box-shadow: 0 7px 24px rgba(14,165,233,.3);
        font-size: 20px;
    }}

    .top-meta {{
        color: #91A3BB;
        font-size: .75rem;
        letter-spacing: .12em;
        margin-top: 3px;
    }}

    .live-pill {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 8px 13px;
        border: 1px solid rgba(52,211,153,.25);
        background: rgba(16,185,129,.09);
        color: #6EE7B7;
        border-radius: 999px;
        font-size: .72rem;
        font-weight: 800;
        letter-spacing: .06em;
    }}

    .live-dot {{
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #34D399;
        box-shadow: 0 0 12px #34D399;
    }}

    /* HERO SECTION */

    .hero {{
        position: relative;
        overflow: hidden;
        background: linear-gradient(112deg,
            rgba(10,74,112,.96),
            rgba(38,47,104,.96) 60%,
            rgba(77,43,119,.94));
        border: 1px solid rgba(125,211,252,.25);
        border-radius: 25px;
        padding: 34px 36px;
        margin: 18px 0 25px;
        box-shadow: 0 20px 55px rgba(0,0,0,.24);
    }}

    .hero:after {{
        content: '';
        position: absolute;
        width: 280px;
        height: 280px;
        right: -70px;
        top: -125px;
        border: 1px solid rgba(255,255,255,.14);
        border-radius: 50%;
        box-shadow:
            0 0 0 30px rgba(255,255,255,.025),
            0 0 0 65px rgba(255,255,255,.018);
        pointer-events: none;
    }}

    .eyebrow {{
        color: #7DD3FC;
        font-size: .7rem;
        font-weight: 800;
        letter-spacing: .19em;
        text-transform: uppercase;
        margin-bottom: .75rem;
    }}

    .hero-title {{
        color: #fff;
        font-family: 'Manrope',sans-serif;
        font-size: clamp(2rem,3.5vw,2.9rem);
        line-height: 1.1;
        font-weight: 800;
        letter-spacing: -.055em;
        margin: 0;
    }}

    .hero-subtitle {{
        color: #D1E1F2;
        font-size: .97rem;
        max-width: 760px;
        margin-top: .9rem;
        margin-bottom: 0;
        line-height: 1.7;
    }}

    /* SECTION HEADINGS */

    .section-heading {{
        color: #F8FAFC;
        font-family: 'Manrope',sans-serif;
        font-size: 1.2rem;
        font-weight: 800;
        letter-spacing: -.025em;
        margin: .7rem 0 .3rem;
    }}

    .section-note {{
        color: #91A3BB;
        font-size: .83rem;
        margin-bottom: 1rem;
    }}

    .panel {{
        background: linear-gradient(145deg,rgba(23,39,63,.96),rgba(15,27,46,.96));
        border: 1px solid var(--border);
        border-radius: 19px;
        padding: 19px 21px;
        box-shadow: 0 10px 30px rgba(0,0,0,.13);
    }}

    /* SIDEBAR BRAND */

    .sidebar-brand {{
        padding: 5px 5px 19px;
        border-bottom: 1px solid var(--border);
        margin-bottom: 19px;
    }}

    .sidebar-brand strong {{
        color: #F8FAFC;
        font-size: 1.1rem;
        display: block;
        font-family: 'Manrope',sans-serif;
    }}

    .sidebar-brand span {{
        color: #8295AE;
        font-size: .68rem;
        letter-spacing: .14em;
    }}

    .status-dot {{
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #34D399;
        margin-right: 7px;
        box-shadow: 0 0 10px rgba(52,211,153,.7);
    }}

    .footer {{
        color: #718096;
        font-size: .75rem;
        text-align: center;
        padding-top: 1.6rem;
        margin-top: 2rem;
        border-top: 1px solid var(--border);
        letter-spacing: .04em;
    }}

    @media(max-width:700px) {{
        .hero {{ padding: 24px 20px; }}
        .app-topbar {{
            align-items: flex-start;
            flex-direction: column;
        }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

    """,
    unsafe_allow_html=True,
)

# =========================================================
# HELPERS
# =========================================================
def reset_filters():
    for key in ("category_filter", "brand_filter", "rating_filter", "price_filter"):
        st.session_state.pop(key, None)


def style_plotly(fig, height=340):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans, sans-serif", color="#DCE7F5", size=12),
        title=dict(font=dict(size=15, color="#F8FAFC"), x=0.02, xanchor="left"),
        margin=dict(l=18, r=18, t=58, b=22),
        height=height,
        colorway=[BLUE, PURPLE, ORANGE, GREEN, "#F472B6", "#FACC15"],
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="#101A2B", bordercolor="#334155", font_color="#F8FAFC"),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor="rgba(148,163,184,.18)")
    fig.update_yaxes(gridcolor="rgba(148,163,184,.10)", zeroline=False)
    return fig


def section_title(title, note=None):
    st.markdown(f'<div class="section-heading">{title}</div>', unsafe_allow_html=True)
    if note:
        st.markdown(f'<div class="section-note">{note}</div>', unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================
st.markdown(
    """
    <div class="app-topbar">
        <div class="brand-lockup"><div class="brand-mark">✦</div><div>FLIPKART <span style="color:#67D5FF">INSIGHTS</span><div class="top-meta">PRODUCT INTELLIGENCE PLATFORM</div></div></div>
        <div class="live-pill"><span class="live-dot"></span> ANALYTICS WORKSPACE</div>
    </div>
    <div class="hero">
        <div class="eyebrow">BUSINESS INTELLIGENCE &nbsp; / &nbsp; INSIGHTS STUDIO</div>
        <div class="hero-title">Turn product data into<br>smarter decisions.</div>
        <p class="hero-subtitle">A unified command center to explore product performance, pricing patterns, category trends and seller activity — powered by your MySQL data.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# SIDEBAR — DATABASE CONNECTION
# =========================================================
with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <strong>🛍️ Flipkart Insights</strong>
            <span>ANALYTICS WORKSPACE</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("### Database connection")
    username = st.text_input("MySQL username", value="root")
    password = st.text_input("MySQL password", type="password")

    connect_clicked = st.button("Connect to MySQL", use_container_width=True)

    if connect_clicked:
        try:
            connection = get_connection(username, password)
            if connection and connection.is_connected():
                query = """
                    SELECT
                        p.product_id,
                        p.product_name,
                        p.brand,
                        p.retail_price,
                        p.discount_price,
                        p.discount_percentage,
                        p.rating,
                        p.num_reviews,
                        p.stock_status,
                        p.rating_category,
                        c.category_name,
                        c.sub_category,
                        s.seller_name
                    FROM flipkart_products p
                    LEFT JOIN category_catalog c
                        ON p.category_id = c.category_id
                    LEFT JOIN seller_performance s
                        ON p.seller_id = s.seller_id
                """
                cursor = connection.cursor(dictionary=True)
                cursor.execute(query)
                data = cursor.fetchall()
                df_loaded = pd.DataFrame(data)

                cursor.execute("SELECT COUNT(*) AS total_categories FROM category_catalog")
                category_result = cursor.fetchone()

                cursor.close()
                connection.close()

                st.session_state["product_data"] = df_loaded
                st.session_state["total_categories"] = category_result["total_categories"]
                st.session_state["db_connected"] = True
                st.success("Database connected. Product data loaded.")
            else:
                st.error("Connection failed. Check your MySQL credentials and server.")
        except Exception as exc:
            st.error(f"Database error: {exc}")

    if st.session_state.get("db_connected", False):
        st.markdown(
            '<div class="panel"><span class="status-dot"></span><b>Connected</b><br>'
            '<small style="color:#94A3B8">Data loaded from MySQL</small></div>',
            unsafe_allow_html=True,
        )
    else:
        st.caption("Connect to MySQL to load the dashboard.")

# =========================================================
# LOAD + PREPARE DATA
# =========================================================
if "product_data" not in st.session_state:
    st.info("Use the sidebar to connect to your MySQL database and load product data.")
    st.stop()

df = st.session_state["product_data"].copy()

if df.empty:
    st.warning("The database connection worked, but the product query returned no rows.")
    st.stop()

numeric_columns = [
    "retail_price", "discount_price", "discount_percentage", "rating", "num_reviews"
]
for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

for col, fallback in {
    "brand": "Unknown",
    "category_name": "Unclassified",
    "seller_name": "Unknown",
    "product_name": "Unnamed Product",
}.items():
    if col in df.columns:
        df[col] = df[col].fillna(fallback).astype(str)

if "sub_category" in df.columns:
    df["sub_category"] = df["sub_category"].fillna("Unclassified").astype(str)

# =========================================================
# FILTERS
# =========================================================
with st.sidebar:
    st.markdown("---")
    st.markdown("### 🔎 Explore products")

    categories = sorted(df["category_name"].dropna().unique().tolist())
    brands = sorted(df["brand"].dropna().unique().tolist())

    selected_categories = st.multiselect(
        "Categories", categories, default=categories, key="category_filter"
    )
    selected_brands = st.multiselect(
        "Brands", brands, default=brands, key="brand_filter"
    )

    min_rating, max_rating = st.slider(
        "Rating range",
        min_value=0.0,
        max_value=5.0,
        value=(0.0, 5.0),
        step=0.1,
        key="rating_filter",
    )

    valid_prices = df["discount_price"].dropna()
    if not valid_prices.empty:
        price_min = float(valid_prices.min())
        price_max = float(valid_prices.max())
    else:
        price_min, price_max = 0.0, 0.0

    if price_min < price_max:
        price_range = st.slider(
            "Discounted price range (₹)",
            min_value=price_min,
            max_value=price_max,
            value=(price_min, price_max),
            step=max((price_max - price_min) / 100, 1.0),
            key="price_filter",
        )
    else:
        price_range = (price_min, price_max)

    st.button("↺ Reset all filters", use_container_width=True, on_click=reset_filters)

filtered_df = df[
    df["category_name"].isin(selected_categories)
    & df["brand"].isin(selected_brands)
    & df["rating"].between(min_rating, max_rating)
    & df["discount_price"].between(price_range[0], price_range[1])
].copy()

with st.sidebar:
    st.markdown("---")
    st.metric("Products in current view", f"{len(filtered_df):,}")

# =========================================================
# KPI OVERVIEW
# =========================================================
total_products = len(filtered_df)
average_price = filtered_df["discount_price"].mean()
average_rating = filtered_df["rating"].mean()
total_categories = int(st.session_state.get("total_categories", df["category_name"].nunique()))
total_brands = filtered_df["brand"].nunique()

section_title("Performance at a glance", "Key metrics update automatically when you change the filters.")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total products", f"{total_products:,}")
k2.metric(
    "Average selling price",
    f"₹{average_price:,.0f}" if pd.notna(average_price) else "N/A",
)
k3.metric(
    "Average rating",
    f"{average_rating:.2f} / 5" if pd.notna(average_rating) else "N/A",
)
k4.metric("Brands in view", f"{total_brands:,}")

st.markdown("")

# =========================================================
# MAIN TABS
# =========================================================
tab_overview, tab_categories, tab_products, tab_sellers = st.tabs(
    ["◈  Overview", "▦  Categories", "▣  Products", "♙  Sellers"]
)

# ---------------------------------------------------------
# OVERVIEW
# ---------------------------------------------------------
with tab_overview:
    section_title("Product analytics", "A high-level view of the current product selection.")
    left, right = st.columns(2)

    with left:
        category_data = (
            filtered_df.groupby("category_name")
            .size()
            .reset_index(name="Total Products")
            .sort_values("Total Products", ascending=False)
        )
        fig = px.bar(
            category_data,
            x="category_name",
            y="Total Products",
            title="Products by category",
            color="category_name",
            text_auto=True,
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(style_plotly(fig), use_container_width=True)

    with right:
        price_data = filtered_df.dropna(subset=["discount_price"])
        fig = px.histogram(
            price_data,
            x="discount_price",
            nbins=28,
            title="Selling price distribution",
            labels={"discount_price": "Discounted price (₹)", "count": "Products"},
        )
        fig.update_traces(marker_color=PURPLE, marker_line_color="rgba(255,255,255,.15)")
        st.plotly_chart(style_plotly(fig), use_container_width=True)

    left, right = st.columns(2)
    with left:
        rating_data = (
            filtered_df["rating"].dropna().round(1).value_counts()
            .rename_axis("Rating").reset_index(name="Products").sort_values("Rating")
        )
        fig = px.bar(
            rating_data, x="Rating", y="Products",
            title="Product rating distribution", text_auto=True,
        )
        fig.update_traces(marker_color=ORANGE)
        st.plotly_chart(style_plotly(fig), use_container_width=True)

    with right:
        brand_data = (
            filtered_df.groupby("brand").size().reset_index(name="Products")
            .sort_values("Products", ascending=False).head(10)
        )
        fig = px.bar(
            brand_data, x="Products", y="brand", orientation="h",
            title="Top 10 brands by product count", text_auto=True,
        )
        fig.update_traces(marker_color=BLUE)
        fig.update_layout(yaxis=dict(autorange="reversed"))
        st.plotly_chart(style_plotly(fig), use_container_width=True)

# ---------------------------------------------------------
# CATEGORY ANALYSIS
# ---------------------------------------------------------
with tab_categories:
    section_title("Category performance", "Compare product volume, average selling price and customer ratings.")

    category_analysis = (
        filtered_df.groupby("category_name")
        .agg(
            Total_Products=("product_id", "count"),
            Average_Price=("discount_price", "mean"),
            Average_Rating=("rating", "mean"),
        )
        .reset_index()
        .rename(
            columns={
                "category_name": "Category",
                "Total_Products": "Total products",
                "Average_Price": "Average price (₹)",
                "Average_Rating": "Average rating",
            }
        )
    )

    if not category_analysis.empty:
        pie_col, table_col = st.columns([1, 1.25])
        with pie_col:
            fig = px.pie(
                category_analysis,
                names="Category",
                values="Total products",
                title="Category share",
                hole=0.58,
            )
            fig.update_traces(textposition="inside", textinfo="percent+label")
            st.plotly_chart(style_plotly(fig, 380), use_container_width=True)
        with table_col:
            st.markdown("#### Category summary")
            st.dataframe(
                category_analysis.style.format(
                    {"Average price (₹)": "₹{:,.0f}", "Average rating": "{:.2f}"}
                ),
                use_container_width=True,
                hide_index=True,
            )
    else:
        st.info("No category data matches the selected filters.")

    if "sub_category" in filtered_df.columns:
        sub_data = (
            filtered_df.groupby("sub_category").size()
            .reset_index(name="Products")
            .sort_values("Products", ascending=False)
            .head(12)
        )
        fig = px.bar(
            sub_data, x="Products", y="sub_category", orientation="h",
            title="Top sub-categories by product count", text_auto=True,
        )
        fig.update_traces(marker_color=PURPLE)
        fig.update_layout(yaxis=dict(autorange="reversed"))
        st.plotly_chart(style_plotly(fig), use_container_width=True)

# ---------------------------------------------------------
# PRODUCT EXPLORER
# ---------------------------------------------------------
with tab_products:
    section_title("Product explorer", "Search, inspect and export the products in your current selection.")
    search_col, count_col = st.columns([3, 1])
    with search_col:
        search = st.text_input("Search by product name or brand", placeholder="e.g. Samsung, shoes...")
    product_view = filtered_df.copy()

    if search:
        product_view = product_view[
            product_view["product_name"].str.contains(search, case=False, na=False)
            | product_view["brand"].str.contains(search, case=False, na=False)
        ]

    with count_col:
        st.metric("Matching products", f"{len(product_view):,}")

    display_columns = [
        col for col in [
            "product_id", "product_name", "brand", "category_name", "sub_category",
            "retail_price", "discount_price", "discount_percentage", "rating",
            "num_reviews", "stock_status",
        ] if col in product_view.columns
    ]
    st.dataframe(
        product_view[display_columns],
        use_container_width=True,
        hide_index=True,
        height=440,
    )

    csv_data = product_view.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇  Download filtered product data",
        data=csv_data,
        file_name="flipkart_filtered_products.csv",
        mime="text/csv",
    )

# ---------------------------------------------------------
# SELLER ANALYSIS
# ---------------------------------------------------------
with tab_sellers:
    section_title("Seller performance", "Identify sellers with the highest product volume and compare their averages.")

    seller_analysis = (
        filtered_df.groupby("seller_name")
        .agg(
            Total_Products=("product_id", "count"),
            Average_Price=("discount_price", "mean"),
            Average_Rating=("rating", "mean"),
        )
        .reset_index()
        .rename(
            columns={
                "seller_name": "Seller",
                "Total_Products": "Total products",
                "Average_Price": "Average price (₹)",
                "Average_Rating": "Average rating",
            }
        )
        .sort_values("Total products", ascending=False)
    )

    if not seller_analysis.empty:
        top_sellers = seller_analysis.head(10)
        fig = px.bar(
            top_sellers.sort_values("Total products"),
            x="Total products",
            y="Seller",
            orientation="h",
            title="Top 10 sellers by product count",
            text_auto=True,
        )
        fig.update_traces(marker_color=GREEN)
        st.plotly_chart(style_plotly(fig, 390), use_container_width=True)

        st.markdown("#### Seller summary")
        st.dataframe(
            seller_analysis.style.format(
                {"Average price (₹)": "₹{:,.0f}", "Average rating": "{:.2f}"}
            ),
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No seller data matches the selected filters.")

# =========================================================
# FOOTER
# =========================================================
st.markdown(
    """
    <div class="footer">
        FLIPKART PRODUCT ANALYTICS &nbsp;·&nbsp; Python · Pandas · MySQL · Streamlit · Plotly
    </div>
    """,
    unsafe_allow_html=True,
)
