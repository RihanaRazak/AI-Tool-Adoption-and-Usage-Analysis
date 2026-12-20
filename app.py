
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# Page configuration
st.set_page_config(
    page_title="AI Tool Adoption Analysis",
    page_icon="🤖",
    layout="wide"
)

# Load dataset
DATA_PATH = "dataset/cleaned_ai_tool_adoption.csv"

st.title("🤖 AI Tool Adoption and Usage Analysis")
st.write(
    "An interactive dashboard exploring AI tool adoption, "
    "usage patterns, productivity and user satisfaction."
)

if not os.path.exists(DATA_PATH):
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()

df = pd.read_csv(DATA_PATH)

# Sidebar filters
st.sidebar.title("Dashboard Filters")

filtered_df = df.copy()

if "AI_Tool" in df.columns:
    tools = sorted(df["AI_Tool"].dropna().astype(str).unique())
    selected_tools = st.sidebar.multiselect(
        "Select AI Tools",
        tools,
        default=tools
    )
    filtered_df = filtered_df[
        filtered_df["AI_Tool"].astype(str).isin(selected_tools)
    ]

st.sidebar.write("Use the filters to explore the dataset.")

# Dashboard metrics
st.subheader("Project Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Users", f"{len(filtered_df):,}")

if "AI_Tool" in filtered_df.columns:
    col2.metric(
        "AI Tools",
        filtered_df["AI_Tool"].nunique()
    )

if "AI_Usage_Hours_Per_Day" in filtered_df.columns:
    usage = pd.to_numeric(
        filtered_df["AI_Usage_Hours_Per_Day"],
        errors="coerce"
    ).mean()
    col3.metric(
        "Average Daily Usage",
        f"{usage:.2f} hours" if pd.notna(usage) else "N/A"
    )

if "Productivity_Score" in filtered_df.columns:
    productivity = pd.to_numeric(
        filtered_df["Productivity_Score"],
        errors="coerce"
    ).mean()
    col4.metric(
        "Average Productivity",
        f"{productivity:.2f}" if pd.notna(productivity) else "N/A"
    )

st.divider()

# AI Tool Analysis
st.subheader("AI Tool Usage Analysis")

left, right = st.columns(2)

if "AI_Tool" in filtered_df.columns:
    tool_counts = (
        filtered_df["AI_Tool"]
        .value_counts()
        .rename_axis("AI Tool")
        .reset_index(name="Users")
    )

    fig = px.bar(
        tool_counts,
        x="AI Tool",
        y="Users",
        title="AI Tool Popularity",
        color="Users"
    )
    left.plotly_chart(fig, use_container_width=True)

if "AI_Purpose" in filtered_df.columns:
    purpose_counts = (
        filtered_df["AI_Purpose"]
        .value_counts()
        .rename_axis("Purpose")
        .reset_index(name="Users")
    )

    fig = px.pie(
        purpose_counts,
        names="Purpose",
        values="Users",
        title="Purpose of AI Tool Usage"
    )
    right.plotly_chart(fig, use_container_width=True)

# Demographic Analysis
st.subheader("Demographic Analysis")

left, right = st.columns(2)

if "Gender" in filtered_df.columns:
    gender_counts = (
        filtered_df["Gender"]
        .value_counts()
        .rename_axis("Gender")
        .reset_index(name="Users")
    )

    fig = px.bar(
        gender_counts,
        x="Gender",
        y="Users",
        title="Users by Gender",
        color="Gender"
    )
    left.plotly_chart(fig, use_container_width=True)

if "Age_Group" in filtered_df.columns:
    age_counts = (
        filtered_df["Age_Group"]
        .value_counts()
        .rename_axis("Age Group")
        .reset_index(name="Users")
    )

    fig = px.bar(
        age_counts,
        x="Age Group",
        y="Users",
        title="Users by Age Group"
    )
    right.plotly_chart(fig, use_container_width=True)

# Productivity and Satisfaction
st.subheader("Productivity and Satisfaction Analysis")

left, right = st.columns(2)

if "Productivity_Score" in filtered_df.columns:
    fig = px.histogram(
        filtered_df,
        x="Productivity_Score",
        title="Productivity Score Distribution"
    )
    left.plotly_chart(fig, use_container_width=True)

if "Satisfaction_Score" in filtered_df.columns:
    fig = px.histogram(
        filtered_df,
        x="Satisfaction_Score",
        title="Satisfaction Score Distribution"
    )
    right.plotly_chart(fig, use_container_width=True)

if (
    "Productivity_Score" in filtered_df.columns
    and "Satisfaction_Score" in filtered_df.columns
):
    fig = px.scatter(
        filtered_df,
        x="Satisfaction_Score",
        y="Productivity_Score",
        title="Satisfaction vs Productivity",
        hover_data=["AI_Tool"] if "AI_Tool" in filtered_df.columns else None
    )
    st.plotly_chart(fig, use_container_width=True)

# Existing project visualisations
st.divider()
st.subheader("Project Visualisations")

image_files = [
    "01_tool_satisfaction.png",
    "02_profession_purpose.png",
    "03_usage_productivity.png",
    "05_ai_cost_usage.png",
    "06_recommendation.png",
    "07_correlation_heatmap.png",
    "age_group_analysis.png",
    "gender_distribution.png",
    "productivity_score.png",
    "satisfaction_score.png",
    "time_saved.png"
]

for i in range(0, len(image_files), 2):
    cols = st.columns(2)

    for j in range(2):
        index = i + j

        if index < len(image_files):
            image_path = os.path.join(
                "visualizations",
                image_files[index]
            )

            if os.path.exists(image_path):
                cols[j].image(
                    image_path,
                    caption=image_files[index].replace(".png", "").replace("_", " ").title(),
                    use_container_width=True
                )

# Dataset preview
st.divider()
st.subheader("Dataset Preview")
st.dataframe(filtered_df.head(20), use_container_width=True)

st.caption("AI Tool Adoption and Usage Analysis | Python EDA Project")
