import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(page_title="Housing Market Dashboard",
                   layout="wide")

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv("housing.csv")

current_year = datetime.now().year

df['House Age'] = current_year - df['yr_built']

df['Years Since Renovation'] = df['yr_renovated'].apply(
    lambda x: 0 if x == 0 else current_year - x
)

df['Renovation Status'] = df['yr_renovated'].apply(
    lambda x: "Not Renovated" if x == 0 else "Renovated"
)

df['Age Group'] = pd.cut(df['House Age'],
                         bins=[0,20,40,60,100],
                         labels=["0-20","21-40","41-60","60+"])

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("🔎 Filter Options")

price_range = st.sidebar.slider(
    "Select Price Range",
    int(df['price'].min()),
    int(df['price'].max()),
    (int(df['price'].min()), int(df['price'].max()))
)

feature_option = st.sidebar.selectbox(
    "Select Feature for Scenario 4",
    ["bedrooms", "bathrooms", "floors"]
)

df = df[(df['price'] >= price_range[0]) &
        (df['price'] <= price_range[1])]

# -----------------------------
# Title
# -----------------------------
st.title("🏠 Housing Market Trends Analysis")
st.markdown("### ABC Company – Sales & Feature Insights Dashboard")

st.markdown("---")

# -----------------------------
# Scenario 1: KPI Overview
# -----------------------------
st.subheader("📊 Scenario 1: Overall Data Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Houses", len(df))
col2.metric("Average Sale Price ($)",
            f"{df['price'].mean():,.2f}")
col3.metric("Total Basement Area (sqft)",
            f"{df['sqft_basement'].sum():,}")

st.markdown("---")

# -----------------------------
# Scenario 2: Renovation Histogram
# -----------------------------
st.subheader("📈 Scenario 2: Sales by Years Since Renovation")

fig1, ax1 = plt.subplots(figsize=(8,4))
sns.histplot(df['Years Since Renovation'],
             bins=20,
             kde=True,
             color="#4A90E2",
             ax=ax1)

ax1.set_xlabel("Years Since Renovation")
ax1.set_ylabel("Count")
st.pyplot(fig1)

st.markdown("---")

# -----------------------------
# Scenario 3: Renovation Pie Chart
# -----------------------------
st.subheader("🥧 Scenario 3: Renovation Status Distribution")

fig2, ax2 = plt.subplots(figsize=(5,5))

df['Renovation Status'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%',
    colors=["#4A90E2", "#FF7F50"],
    textprops={'fontsize': 12},
    ax=ax2
)

ax2.set_ylabel("")
st.pyplot(fig2)

st.markdown("---")

# -----------------------------
# Scenario 4: Feature Analysis
# -----------------------------
st.subheader("📊 Scenario 4: House Age Distribution by Features")

fig3, ax3 = plt.subplots(figsize=(8,5))

sns.boxplot(data=df,
            x=feature_option,
            y='House Age',
            palette="Blues",
            ax=ax3)

ax3.set_xlabel(feature_option.capitalize())
ax3.set_ylabel("House Age")
st.pyplot(fig3)