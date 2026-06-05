import streamlit as st
import pandas as pd
import numpy as np
import os   # optional but good

# 👇 YAHAN PE ADD KARNA HAI (MOST IMPORTANT)
file_path = os.path.join(os.path.dirname(__file__), "sales_data.csv")
df = pd.read_csv(file_path, encoding="latin1")

# ab niche tera code start hota hai
st.title("Sales Dashboard")
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from sklearn.linear_model import LinearRegression
from streamlit_lottie import st_lottie
import requests

# ----------------------------
# LOTTIE FUNCTION
# ----------------------------
def load_lottie(url):
    r = requests.get(url)
    if r.status_code == 200:
        return r.json()
    return None

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="AI Sales Dashboard",
    layout="wide"
)

# ----------------------------
# PREMIUM CSS
# ----------------------------
st.markdown("""
<style>

.stApp{
background: linear-gradient(
135deg,
#0F172A,
#111827,
#1E293B
);
}

.main-title{
text-align:center;
font-size:55px;
font-weight:bold;
background:linear-gradient(
90deg,
#4F46E5,
#06B6D4,
#8B5CF6
);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
}

[data-testid="stMetric"]{
background: rgba(255,255,255,0.08);
backdrop-filter: blur(15px);
border: 1px solid rgba(255,255,255,0.15);
border-radius: 20px;
padding: 20px;
box-shadow: 0 8px 32px rgba(0,0,0,0.35);
transition: all 0.3s ease;
}

[data-testid="stMetric"]:hover{
transform: translateY(-8px);
box-shadow: 0 20px 40px rgba(79,70,229,0.5);
}

.element-container{
animation: slideUp 1s ease-in-out;
}

@keyframes slideUp{
0%{
opacity:0;
transform:translateY(40px);
}
100%{
opacity:1;
transform:translateY(0px);
}
}

section[data-testid="stSidebar"]{
background:#111827;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# TITLE
# ----------------------------
st.markdown("""
<h1 class="main-title">
📊 AI Sales Analytics Dashboard
</h1>
""", unsafe_allow_html=True)

# HEADER
col1,col2,col3 = st.columns([6,2,1])

with col1:
    st.text_input("🔍 Search Dashboard")

with col2:
    st.date_input("📅 Date")

with col3:
    st.button("🔔")

# ----------------------------
# LOTTIE
# ----------------------------
lottie_url = "https://assets9.lottiefiles.com/packages/lf20_qp1q7mct.json"
lottie_data = load_lottie(lottie_url)

if lottie_data:
    st_lottie(
        lottie_data,
        height=250,
        speed=1,
        loop=True
    )

st.info(
    "🚀 Welcome to the AI Powered Sales Analytics Dashboard"
)

st.caption(
    "Real-time Sales Intelligence & AI Forecasting Dashboard"
)

# ----------------------------
# LOAD DATA
# ----------------------------
with st.spinner("🚀 Loading Dashboard..."):
    import time
    time.sleep(1)
    import os
import pandas as pd
import streamlit as st

# File ka exact absolute path nikalne ke liye
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, "sales_data.csv")

# Ab is csv_path ko read karein
df = pd.read_csv(csv_path, encoding="latin1")

df = pd.read_csv(
    "sales_data.csv",
    encoding="latin1"
)

# ----------------------------
# SIDEBAR
# ----------------------------
st.sidebar.markdown("""
# 🚀 Uttam Jangid

### AI Sales Dashboard

Data Analytics Project
""")

selected_region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + list(df["Region"].unique()),
    key="region_filter"
)

if selected_region != "All":
    df = df[df["Region"] == selected_region]

# ----------------------------
# KPI CARDS
# ----------------------------
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = len(df)
average_sale = df["Sales"].mean()

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.metric(
        "💰 Total Sales",
        f"${total_sales:,.2f}"
    )

with col2:
    st.metric(
        "📈 Total Profit",
        f"${total_profit:,.2f}"
    )

with col3:
    st.metric(
        "📦 Total Orders",
        total_orders
    )

with col4:
    st.metric(
        "📊 Avg Sale",
        f"${average_sale:,.2f}"
    )

st.markdown("---")

# ----------------------------
# DATA PREVIEW
# ----------------------------
st.subheader("📋 Dataset Preview")

with st.expander("Click To View Dataset"):
    st.dataframe(df.head(10))

st.markdown("---")

# ----------------------------
# MONTHLY TREND + AI PREDICTION
# ----------------------------
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Month"] = df["Order Date"].dt.month

monthly_data = (
    df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)

X = monthly_data[["Month"]]
y = monthly_data["Sales"]

model = LinearRegression()
model.fit(X, y)

next_month = monthly_data["Month"].max() + 1
prediction = model.predict([[next_month]])

col_left, col_right = st.columns((2,1))

with col_left:

    st.subheader("📈 Monthly Sales Trend")

    fig = px.line(
        monthly_data,
        x="Month",
        y="Sales",
        markers=True
    )

    fig.update_traces(
        line=dict(
            color="#06B6D4",
            width=6,
            shape="spline"
        ),
        marker=dict(size=10)
    )

    fig.update_layout(
        template="plotly_dark",
        height=450,
        hovermode="x unified",
        transition_duration=1500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col_right:

    st.subheader("🤖 AI Prediction")

    st.metric(
        "🚀 Predicted Sales",
        f"${prediction[0]:,.2f}"
    )
    # ----------------------------
# FORECAST CHART
# ----------------------------

    st.write("#### Forecast Overview")

    future_months = list(
        range(1, next_month + 1)
    )

    future_sales = list(
        model.predict(
            np.array(
                future_months
            ).reshape(-1,1)
        )
    )

    df_forecast = pd.DataFrame({
        "Month": future_months,
        "Sales": future_sales
    })

    fig_fore = px.line(
        df_forecast,
        x="Month",
        y="Sales",
        markers=True,
        title="AI Forecast"
    )

    fig_fore.update_traces(
        line=dict(
            color="#8B5CF6",
            width=5,
            shape="spline"
        ),
        marker=dict(size=8)
    )

    fig_fore.update_layout(
        template="plotly_dark",
        height=350,
        hovermode="x unified",
        transition_duration=2000
    )

    st.plotly_chart(
        fig_fore,
        use_container_width=True
    )

st.markdown("---")

# ----------------------------
# TOP PRODUCTS + REGION SALES
# ----------------------------

col_left, col_right = st.columns(2)

with col_left:

    st.subheader(
        "🏆 Top 10 Products"
    )

    top_products = (
        df.groupby("Product Name")["Sales"]
        .sum()
        .sort_values(
            ascending=False
        )
        .head(10)
    )

    fig2 = px.bar(
        top_products.reset_index(),
        x="Product Name",
        y="Sales",
        title="🏆 Top Products"
    )

    fig2.update_traces(
        marker_color="#06B6D4"
    )

    fig2.update_layout(
        template="plotly_dark",
        height=450,
        transition_duration=1500
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

with col_right:

    st.subheader(
        "🌎 Region-wise Sales"
    )

    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
    )

    fig3 = px.pie(
        region_sales.reset_index(),
        names="Region",
        values="Sales",
        title="Region Sales Distribution"
    )

    fig3.update_layout(
        template="plotly_dark",
        height=450,
        transition_duration=1500
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

st.markdown("---")

# ----------------------------
# BUSINESS INSIGHTS
# ----------------------------

st.subheader(
    "💡 AI Business Insights"
)

best_region = (
    region_sales.idxmax()
)

best_product = (
    top_products.index[0]
)

insight1, insight2 = st.columns(2)

with insight1:
    st.success(
        f"🏆 Best Region: {best_region}"
    )

with insight2:
    st.success(
        f"🔥 Best Selling Product: {best_product}"
    )

st.markdown("---")

# ----------------------------
# DOWNLOAD DATA
# ----------------------------

st.subheader(
    "📥 Download Data"
)

csv = df.to_csv(
    index=False
)

st.download_button(
    label="⬇ Download Dataset",
    data=csv,
    file_name="sales_report.csv",
    mime="text/csv"
)

st.markdown("---")

# ----------------------------
# FOOTER
# ----------------------------

st.markdown(
"""
<div style='text-align:center;'>

<h3>
🚀 Built By Uttam Jangid
</h3>

<p>
AI Sales Analytics Dashboard
</p>

<p>
Python • Pandas • Plotly • Machine Learning • Streamlit
</p>

</div>
""",
unsafe_allow_html=True
)
