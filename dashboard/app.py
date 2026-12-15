
from pathlib import Path

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="European Banking | Churn Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. PROFESSIONAL DASHBOARD DESIGN
# =====================================================

st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FB;
    }

    [data-testid="stSidebar"] {
        background-color: #10243A;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    .main-title {
        color: #10243A;
        font-size: 32px;
        font-weight: 800;
        margin-bottom: 2px;
    }

    .subtitle {
        color: #60758B;
        font-size: 15px;
        margin-bottom: 22px;
    }

    .section-title {
        color: #10243A;
        font-size: 21px;
        font-weight: 700;
        margin-top: 12px;
    }

    div[data-testid="stMetric"] {
        background: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E2EAF2;
        box-shadow: 0 2px 7px rgba(16,36,58,0.05);
    }

    div[data-testid="stMetricLabel"] {
        color: #60758B;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: #10243A;
        font-weight: 800;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #E2EAF2;
        border-radius: 10px;
    }

    .insight {
        background: #E8F0FA;
        padding: 14px 17px;
        border-left: 4px solid #2673B8;
        border-radius: 7px;
        color: #173B5E;
        margin: 8px 0 15px 0;
    }

    .footer {
        color: #708198;
        text-align: center;
        font-size: 12px;
        padding: 20px;
    }
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. LOAD DATA
# =====================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "DATA" / "European_Bank_Analyzed.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

try:
    df = load_data()
except FileNotFoundError:
    st.error("Dataset not found. Please check DATA/European_Bank_Analyzed.csv")
    st.stop()

required_columns = [
    "CustomerId", "Geography", "Gender", "Age",
    "Age_Group", "Balance", "NumOfProducts",
    "IsActiveMember", "Exited", "Risk_Category"
]

missing_columns = [c for c in required_columns if c not in df.columns]

if missing_columns:
    st.error(f"Missing required columns: {missing_columns}")
    st.stop()

# =====================================================
# 4. SIDEBAR FILTERS
# =====================================================

st.sidebar.markdown("## 🏦 BANKING ANALYTICS")
st.sidebar.caption("CUSTOMER CHURN INTELLIGENCE")
st.sidebar.divider()

st.sidebar.markdown("### Dashboard Filters")

countries = st.sidebar.multiselect(
    "Geography",
    options=sorted(df["Geography"].dropna().unique()),
    default=sorted(df["Geography"].dropna().unique())
)

genders = st.sidebar.multiselect(
    "Gender",
    options=sorted(df["Gender"].dropna().unique()),
    default=sorted(df["Gender"].dropna().unique())
)

age_options = list(df["Age_Group"].dropna().unique())

preferred_age_order = [
    "Below 30", "30–45", "46–60", "Above 60"
]

age_options = (
    [x for x in preferred_age_order if x in age_options]
    + [x for x in age_options if x not in preferred_age_order]
)

age_groups = st.sidebar.multiselect(
    "Age Group",
    options=age_options,
    default=age_options
)

risk_options = sorted(df["Risk_Category"].dropna().unique())

risk_groups = st.sidebar.multiselect(
    "Risk Category",
    options=risk_options,
    default=risk_options
)

st.sidebar.divider()
st.sidebar.caption("Dataset: European Banking | 2025")

filtered_df = df[
    df["Geography"].isin(countries)
    & df["Gender"].isin(genders)
    & df["Age_Group"].isin(age_groups)
    & df["Risk_Category"].isin(risk_groups)
].copy()

# =====================================================
# 5. HELPER FUNCTIONS
# =====================================================

def calculate_churn(data):
    if len(data) == 0:
        return 0
    return data["Exited"].mean() * 100


def make_bar_chart(data, x, y, title, xlabel, ylabel,
                   horizontal=False, rotation=0):

    fig, ax = plt.subplots(figsize=(9, 4.2))

    if horizontal:
        sns.barplot(data=data, x=y, y=x, ax=ax, color="#2673B8")
        ax.set_xlabel(ylabel)
        ax.set_ylabel(xlabel)
    else:
        sns.barplot(data=data, x=x, y=y, ax=ax, color="#2673B8")
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        plt.xticks(rotation=rotation)

    ax.set_title(title, fontsize=14, fontweight="bold", color="#10243A")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.2)

    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f", padding=3, fontsize=9)

    fig.tight_layout()
    return fig


def grouped_summary(data, column):
    result = data.groupby(column, observed=False).agg(
        Total_Customers=("Exited", "count"),
        Churned_Customers=("Exited", "sum")
    )

    result["Churn_Rate (%)"] = (
        result["Churned_Customers"] /
        result["Total_Customers"] * 100
    )

    return result.reset_index()


# =====================================================
# 6. DASHBOARD HEADER
# =====================================================

st.markdown(
    '<div class="main-title">European Banking Customer Analytics</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Customer Segmentation | Churn Intelligence | '
    'Risk Analysis | Retention Strategy</div>',
    unsafe_allow_html=True
)

st.divider()

# =====================================================
# 7. KEY PERFORMANCE INDICATORS
# =====================================================

st.markdown(
    '<div class="section-title">Executive Overview</div>',
    unsafe_allow_html=True
)

total_customers = len(filtered_df)
total_churned = int(filtered_df["Exited"].sum())
total_retained = total_customers - total_churned
overall_churn = calculate_churn(filtered_df)

high_balance = filtered_df[filtered_df["Balance"] > 100000]
high_balance_churn = calculate_churn(high_balance)

inactive = filtered_df[filtered_df["IsActiveMember"] == 0]
inactive_churn = calculate_churn(inactive)

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Customers", f"{total_customers:,}")
k2.metric("Churned Customers", f"{total_churned:,}")
k3.metric("Retained Customers", f"{total_retained:,}")
k4.metric("Overall Churn Rate", f"{overall_churn:.2f}%")

k5, k6, k7, k8 = st.columns(4)

k5.metric("High-Balance Churn", f"{high_balance_churn:.2f}%")
k6.metric("Inactive Churn", f"{inactive_churn:.2f}%")
k7.metric(
    "Average Customer Age",
    f"{filtered_df['Age'].mean():.1f}" if total_customers else "N/A"
)
k8.metric(
    "Average Products",
    f"{filtered_df['NumOfProducts'].mean():.2f}" if total_customers else "N/A"
)

st.divider()

if total_customers == 0:
    st.warning("No customers match the selected filters. Please change your filters.")
    st.stop()

# =====================================================
# 8. ANALYTICS TABS
# =====================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Churn Overview",
    "🌍 Geography & Demographics",
    "⚠️ Risk Analysis",
    "💰 Financial Exposure",
    "👥 Customer Explorer"
])

# =====================================================
# TAB 1: CHURN OVERVIEW
# =====================================================

with tab1:

    st.markdown("### Customer Retention Overview")

    left, right = st.columns(2)

    with left:
        churn_counts = (
            filtered_df["Exited"]
            .value_counts()
            .reindex([0, 1], fill_value=0)
        )

        fig, ax = plt.subplots(figsize=(6, 4))
        ax.pie(
            churn_counts.values,
            labels=["Retained", "Churned"],
            autopct="%1.1f%%",
            startangle=90,
            colors=["#2673B8", "#E28A59"],
            wedgeprops={"edgecolor": "white"}
        )
        ax.set_title("Customer Retention Distribution",
                     fontweight="bold")
        st.pyplot(fig)
        plt.close(fig)

    with right:
        age_data = grouped_summary(filtered_df, "Age_Group")

        age_data["Age_Group"] = pd.Categorical(
            age_data["Age_Group"],
            categories=age_options,
            ordered=True
        )

        age_data = age_data.sort_values("Age_Group")

        fig = make_bar_chart(
            age_data,
            "Age_Group",
            "Churn_Rate (%)",
            "Churn Rate by Age Group",
            "Age Group",
            "Churn Rate (%)"
        )
        st.pyplot(fig)
        plt.close(fig)

    st.markdown(
        '<div class="insight">The overall churn rate represents the '
        'share of customers who exited within the dataset.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Customer Activity")

    activity_data = filtered_df.copy()
    activity_data["Activity_Status"] = activity_data[
        "IsActiveMember"
    ].map({0: "Inactive", 1: "Active"})

    activity_summary = grouped_summary(
        activity_data, "Activity_Status"
    )

    fig = make_bar_chart(
        activity_summary,
        "Activity_Status",
        "Churn_Rate (%)",
        "Churn Rate: Active vs Inactive",
        "Activity Status",
        "Churn Rate (%)"
    )
    st.pyplot(fig)
    plt.close(fig)

# =====================================================
# TAB 2: GEOGRAPHY AND DEMOGRAPHICS
# =====================================================

with tab2:

    st.markdown("### Geographic Churn Analysis")

    geo_data = grouped_summary(filtered_df, "Geography")

    col1, col2 = st.columns([1.3, 1])

    with col1:
        fig = make_bar_chart(
            geo_data,
            "Geography",
            "Churn_Rate (%)",
            "Country-wise Churn Rate",
            "Country",
            "Churn Rate (%)"
        )
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        st.markdown("#### Geography Summary")
        st.dataframe(
            geo_data.round(2),
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    st.markdown("### Gender Analysis")

    gender_data = grouped_summary(filtered_df, "Gender")

    fig = make_bar_chart(
        gender_data,
        "Gender",
        "Churn_Rate (%)",
        "Churn Rate by Gender",
        "Gender",
        "Churn Rate (%)"
    )

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    st.markdown("### Age and Geography Interaction")

    age_geo = filtered_df.pivot_table(
        index="Geography",
        columns="Age_Group",
        values="Exited",
        aggfunc="mean",
        observed=False
    ) * 100

    age_geo = age_geo.reindex(columns=age_options)

    fig, ax = plt.subplots(figsize=(10, 4.5))

    sns.heatmap(
        age_geo,
        annot=True,
        fmt=".1f",
        cmap="Blues",
        linewidths=0.5,
        ax=ax,
        cbar_kws={"label": "Churn Rate (%)"}
    )

    ax.set_title("Geography vs Age Group Churn Heatmap",
                 fontweight="bold")
    ax.set_xlabel("Age Group")
    ax.set_ylabel("Country")

    st.pyplot(fig)
    plt.close(fig)

# =====================================================
# TAB 3: RISK ANALYSIS
# =====================================================

with tab3:

    st.markdown("### Customer Risk Segmentation")

    risk_data = grouped_summary(filtered_df, "Risk_Category")

    st.dataframe(
        risk_data.round(2),
        use_container_width=True,
        hide_index=True
    )

    fig = make_bar_chart(
        risk_data,
        "Risk_Category",
        "Churn_Rate (%)",
        "Churn Rate by Customer Risk Category",
        "Risk Category",
        "Churn Rate (%)"
    )

    st.pyplot(fig)
    plt.close(fig)

    st.markdown(
        '<div class="insight">Risk categories are rule-based analytical '
        'groups, not predictions from a validated machine-learning model.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Risk Group Distribution")

    risk_counts = filtered_df["Risk_Category"].value_counts()

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.pie(
        risk_counts.values,
        labels=risk_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=["#DCEAF7", "#2673B8", "#E28A59"],
        wedgeprops={"edgecolor": "white"}
    )

    ax.set_title("Customer Distribution by Risk Category",
                 fontweight="bold")

    st.pyplot(fig)
    plt.close(fig)

    st.markdown("### High-Risk Customer Summary")

    high_risk_df = filtered_df[
        filtered_df["Risk_Category"] == "High Risk"
    ]

    st.metric("High-Risk Customers", f"{len(high_risk_df):,}")
    st.metric(
        "High-Risk Churn Rate",
        f"{calculate_churn(high_risk_df):.2f}%"
    )

# =====================================================
# TAB 4: FINANCIAL EXPOSURE
# =====================================================

with tab4:

    st.markdown("### Customer Balance Exposure Analysis")

    churned_df = filtered_df[filtered_df["Exited"] == 1]
    retained_df = filtered_df[filtered_df["Exited"] == 0]

    churned_balance = churned_df["Balance"].sum()
    retained_balance = retained_df["Balance"].sum()
    total_balance = filtered_df["Balance"].sum()

    exposure_rate = (
        churned_balance / total_balance * 100
        if total_balance > 0 else 0
    )

    f1, f2, f3 = st.columns(3)

    f1.metric("Balance Associated with Churn",
              f"{churned_balance:,.2f}")

    f2.metric("Balance of Retained Customers",
              f"{retained_balance:,.2f}")

    f3.metric("Churned Balance Share",
              f"{exposure_rate:.2f}%")

    st.divider()

    financial_data = pd.DataFrame({
        "Customer Status": ["Churned", "Retained"],
        "Balance": [churned_balance, retained_balance]
    })

    fig, ax = plt.subplots(figsize=(8, 4))

    sns.barplot(
        data=financial_data,
        x="Customer Status",
        y="Balance",
        ax=ax,
        color="#2673B8"
    )

    ax.set_title("Account Balance by Customer Status",
                 fontweight="bold")
    ax.set_ylabel("Total Account Balance")

    for container in ax.containers:
        ax.bar_label(container, fmt="%.0f", padding=4)

    st.pyplot(fig)
    plt.close(fig)

    st.markdown(
        '<div class="insight">These figures represent customer account '
        'balance associated with churn, not confirmed bank revenue, '
        'profit or financial loss. The dataset does not specify a currency.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### High-Balance Customer Analysis")

    high_balance_df = filtered_df[
        filtered_df["Balance"] > 100000
    ]

    st.write("Customers with account balances above 100,000.")

    hb1, hb2 = st.columns(2)

    hb1.metric("High-Balance Customers", f"{len(high_balance_df):,}")

    hb2.metric(
        "High-Balance Churn Rate",
        f"{calculate_churn(high_balance_df):.2f}%"
    )

# =====================================================
# TAB 5: CUSTOMER EXPLORER
# =====================================================

with tab5:

    st.markdown("### Customer-Level Data Explorer")

    st.caption(
        "Explore customer records using the selected dashboard filters."
    )

    customer_status = st.selectbox(
        "Customer Status",
        ["All", "Churned", "Retained"]
    )

    explorer_df = filtered_df.copy()

    if customer_status == "Churned":
        explorer_df = explorer_df[explorer_df["Exited"] == 1]

    elif customer_status == "Retained":
        explorer_df = explorer_df[explorer_df["Exited"] == 0]

    display_columns = [
        "CustomerId",
        "Geography",
        "Gender",
        "Age",
        "Age_Group",
        "Balance",
        "NumOfProducts",
        "IsActiveMember",
        "Risk_Category",
        "Exited"
    ]

    available_columns = [
        c for c in display_columns if c in explorer_df.columns
    ]

    st.metric("Customers in Current View", f"{len(explorer_df):,}")

    st.dataframe(
        explorer_df[available_columns],
        use_container_width=True,
        hide_index=True,
        height=400
    )

    csv_data = explorer_df[available_columns].to_csv(index=False)

    st.download_button(
        label="Download Filtered Customer Data",
        data=csv_data,
        file_name="filtered_banking_customers.csv",
        mime="text/csv"
    )

# =====================================================
# 9. RETENTION RECOMMENDATIONS
# =====================================================

st.divider()

st.markdown(
    '<div class="section-title">Strategic Retention Recommendations</div>',
    unsafe_allow_html=True
)

st.markdown("""
- **Geographic focus:** Review customer experience and retention processes
  in regions with higher observed churn.
- **Customer engagement:** Investigate ways to improve engagement among
  inactive customers.
- **Age-based analysis:** Examine the needs and service experiences of
  customer groups with higher observed churn.
- **High-balance customers:** Consider targeted relationship management
  and proactive retention outreach.
- **Risk monitoring:** Use the rule-based risk categories as an initial
  screening tool, not as a validated predictive score.
""")

# =====================================================
# 10. FOOTER
# =====================================================

st.divider()

st.markdown("""
<div class="footer">
    EUROPEAN BANKING CUSTOMER SEGMENTATION & CHURN ANALYTICS<br>
    Academic Analytics Project | Dataset Year: 2025<br>
    1 = Churned Customer | 0 = Retained Customer
</div>
""", unsafe_allow_html=True)
