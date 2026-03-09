import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import pickle
import numpy as np

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------------------------
# PROFESSIONAL CSS
# -------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #f4f6fb;
}

h1, h2, h3 {
    font-weight: 600;
}

[data-testid="stSidebar"] {
    background-color: #0f172a;
}

[data-testid="stSidebar"] * {
    color: white;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0px 8px 20px rgba(0,0,0,0.05);
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# LOAD DATA
# -------------------------------------------------

df = pd.read_csv(r"C:\Users\Raidan\Desktop\Student_Performance_Analysis\data\clean_students.csv")

model = pickle.load(open("models/student_model.pkl","rb"))

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------

st.sidebar.title("📊 Dashboard Navigation")

page = st.sidebar.radio(

"Select Page",

[
"Overview",
"Data Exploration",
"Prediction",
"Model Insights"
]

)

# -------------------------------------------------
# TITLE
# -------------------------------------------------

st.title("🎓 Student Performance Analytics")
st.write("Interactive dashboard for analyzing student performance using Machine Learning")

# -------------------------------------------------
# PAGE 1 — OVERVIEW
# -------------------------------------------------

if page == "Overview":

    st.header("📊 Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👨 Male Students", (df["gender"]=="male").sum())

    col2.metric("👩 Female Students", (df["gender"]=="female").sum())

    col3.metric("📘 Avg Math Score", round(df["math_score"].mean(),2))

    col4.metric("📗 Avg Reading Score", round(df["reading_score"].mean(),2))


    col5, col6 = st.columns(2)

    with col5:

        st.metric("✍️ Avg Writing Score", round(df["writing_score"].mean(),2))

    with col6:

        st.metric("👥 Total Students", len(df))


    st.divider()

    st.subheader("📁 Dataset Preview")

    st.dataframe(df, use_container_width=True)

    st.download_button(
        "⬇ Download Dataset",
        df.to_csv(index=False),
        "students_dataset.csv",
        "text/csv"
    )

    st.divider()

    st.subheader("📊 Distribution Analysis")

    variable = st.selectbox(

        "Choose Variable",

        df.columns

    )

    chart_type = st.selectbox(

        "Choose Chart Type",

        ["Histogram","Box","Violin","Bar"]

    )

    if chart_type == "Histogram":

        fig = px.histogram(df, x=variable)

    elif chart_type == "Box":

        fig = px.box(df, y=variable)

    elif chart_type == "Violin":

        fig = px.violin(df, y=variable)

    elif chart_type == "Bar":

        fig = px.histogram(df, x=variable)

    st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# PAGE 2 — DATA EXPLORATION
# -------------------------------------------------

elif page == "Data Exploration":

    st.header("🔎 Advanced Data Exploration")

    col1, col2 = st.columns(2)

    with col1:

        x_variable = st.selectbox(

            "Select X Variable",

            df.columns

        )

    with col2:

        y_variable = st.selectbox(

            "Select Y Variable",

            df.columns

        )

    chart_type = st.selectbox(

        "Select Chart Type",

        ["Scatter","Box","Violin","Histogram"]

    )

    if chart_type == "Scatter":

        fig = px.scatter(df, x=x_variable, y=y_variable)

    elif chart_type == "Box":

        fig = px.box(df, x=x_variable, y=y_variable)

    elif chart_type == "Violin":

        fig = px.violin(df, x=x_variable, y=y_variable)

    elif chart_type == "Histogram":

        fig = px.histogram(df, x=x_variable)

    st.plotly_chart(fig, use_container_width=True)

# -------------------------------------------------
# PAGE 3 — PREDICTION
# -------------------------------------------------

elif page == "Prediction":

    st.header("🤖 Predict Student Performance")

    st.info("Enter student information to estimate expected average score")

    col1, col2 = st.columns(2)

    with col1:

        gender = st.selectbox("Gender", ["male","female"])

        nationality = st.selectbox(
            "Nationality",
            df["nationality"].unique()
        )

        parent_education = st.selectbox(
            "Parent Education",
            df["parent_education"].unique()
        )

    with col2:

        lunch = st.selectbox(
            "Lunch",
            df["lunch"].unique()
        )

        test_course = st.selectbox(
            "Test Preparation",
            df["test_preparation_course"].unique()
        )

    st.subheader("📚 Student Scores")

    math = st.slider("Math Score",0,100,50)
    reading = st.slider("Reading Score",0,100,50)
    writing = st.slider("Writing Score",0,100,50)

    if st.button("Predict Score"):

        gender = 1 if gender == "male" else 0

        lunch = 1 if lunch == "standard" else 0

        test_course = 1 if test_course == "completed" else 0

        nationality = list(df["nationality"].unique()).index(nationality)

        parent_education = list(df["parent_education"].unique()).index(parent_education)

        input_data = np.array([[

            gender,
            nationality,
            parent_education,
            lunch,
            test_course,
            math,
            reading,
            writing

        ]])

        prediction = model.predict(input_data)

        st.success(f"🎯 Predicted Average Score: {prediction[0]:.2f}")

# -------------------------------------------------
# PAGE 4 — MODEL INSIGHTS
# -------------------------------------------------

elif page == "Model Insights":

    st.header("🧠 Machine Learning Model Insights")

    st.write("Model Used: Random Forest Regressor")

    st.write("Target Variable: Average Student Score")

    if hasattr(model, "feature_importances_"):

        features = [

        "gender",
        "nationality",
        "parent_education",
        "lunch",
        "test_preparation_course",
        "math_score",
        "reading_score",
        "writing_score"

        ]

        importance = model.feature_importances_

        importance_df = pd.DataFrame({

        "Feature":features,
        "Importance":importance

        })

        fig = px.bar(

            importance_df,
            x="Importance",
            y="Feature",
            orientation="h"

        )

        st.plotly_chart(fig, use_container_width=True)