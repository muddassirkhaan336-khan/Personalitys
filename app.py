import streamlit as st
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestClassifier

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="AI Personality Analysis System",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# TRAIN MODEL INSIDE APP
# ==========================================

X = pd.DataFrame({
    'Exercise':[1,2,3,4,5,4,3,2],
    'Reading':[5,4,3,2,1,5,4,3],
    'Socializing':[1,2,3,4,5,4,5,3],
    'Leadership':[2,3,4,5,5,4,3,2],
    'Planning':[5,5,4,3,2,5,4,5],
    'RiskTaking':[1,2,3,4,5,3,4,2],
    'Creativity':[3,4,5,5,4,5,3,4],
    'Confidence':[2,3,4,5,5,4,5,3],
    'Teamwork':[3,3,4,5,5,4,5,4],
    'StressHandling':[2,3,4,4,5,4,4,3],
    'Communication':[2,3,4,5,5,4,5,3],
    'Empathy':[5,4,4,3,2,4,3,5],
    'Adaptability':[2,3,4,5,5,4,5,3],
    'DecisionMaking':[2,3,4,5,5,4,5,3],
    'GoalSetting':[5,5,4,3,2,5,4,5]
})

y = [
    "Strategic Thinker",
    "Strategic Thinker",
    "Balanced Personality",
    "Natural Leader",
    "Social Connector",
    "Natural Leader",
    "Creative Innovator",
    "Balanced Personality"
]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# ==========================================
# STYLING
# ==========================================

st.markdown("""
<style>

.main {
background-color:#f5f7fa;
}

.title {
text-align:center;
font-size:48px;
font-weight:bold;
color:#1f4e79;
}

.subtitle {
text-align:center;
font-size:18px;
color:gray;
}

.result-box {
background:#e8f5e9;
padding:20px;
border-left:8px solid #4CAF50;
border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================

st.markdown(
"""
<div class='title'>
🧠 AI Personality Analysis System
</div>
""",
unsafe_allow_html=True
)

st.markdown(
"""
<div class='subtitle'>
Behaviour • Personality • Career Insights
</div>
""",
unsafe_allow_html=True
)

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("📋 Personality Assessment")

exercise = st.sidebar.slider("Exercise",1,5,3)
reading = st.sidebar.slider("Reading",1,5,3)
socializing = st.sidebar.slider("Socializing",1,5,3)
leadership = st.sidebar.slider("Leadership",1,5,3)
planning = st.sidebar.slider("Planning",1,5,3)
risk = st.sidebar.slider("Risk Taking",1,5,3)
creativity = st.sidebar.slider("Creativity",1,5,3)
confidence = st.sidebar.slider("Confidence",1,5,3)
teamwork = st.sidebar.slider("Teamwork",1,5,3)
stress = st.sidebar.slider("Stress Handling",1,5,3)
communication = st.sidebar.slider("Communication",1,5,3)
empathy = st.sidebar.slider("Empathy",1,5,3)
adaptability = st.sidebar.slider("Adaptability",1,5,3)
decision = st.sidebar.slider("Decision Making",1,5,3)
goal = st.sidebar.slider("Goal Setting",1,5,3)

analyse = st.sidebar.button("🚀 Analyse Personality")

if analyse:

    input_data = pd.DataFrame([[
        exercise,
        reading,
        socializing,
        leadership,
        planning,
        risk,
        creativity,
        confidence,
        teamwork,
        stress,
        communication,
        empathy,
        adaptability,
        decision,
        goal
    ]], columns=X.columns)

    prediction = model.predict(input_data)[0]

    leadership_score = leadership * 20
    creativity_score = creativity * 20
    confidence_score = confidence * 20
    communication_score = communication * 20
    discipline_score = planning * 20
    teamwork_score = teamwork * 20
    empathy_score = empathy * 20

    col1,col2,col3,col4 = st.columns(4)

    col1.metric("Leadership",f"{leadership_score}%")
    col2.metric("Creativity",f"{creativity_score}%")
    col3.metric("Confidence",f"{confidence_score}%")
    col4.metric("Discipline",f"{discipline_score}%")

    st.divider()

    left,right = st.columns([1,1])

    with left:

        st.markdown(
        f"""
        <div class="result-box">
        <h2>Predicted Personality</h2>
        <h1>{prediction}</h1>
        </div>
        """,
        unsafe_allow_html=True
        )

    with right:

        st.subheader("📊 Personality Scores")

        st.write("Leadership")
        st.progress(leadership_score)

        st.write("Creativity")
        st.progress(creativity_score)

        st.write("Confidence")
        st.progress(confidence_score)

        st.write("Communication")
        st.progress(communication_score)

        st.write("Discipline")
        st.progress(discipline_score)

    st.divider()

    st.subheader("✅ Strengths")

    strengths = []

    if leadership >= 4:
        strengths.append("Leadership")

    if creativity >= 4:
        strengths.append("Creativity")

    if teamwork >= 4:
        strengths.append("Teamwork")

    if planning >= 4:
        strengths.append("Strategic Planning")

    if empathy >= 4:
        strengths.append("Empathy")

    for strength in strengths:
        st.success(strength)

    st.divider()

    if prediction == "Natural Leader":

        careers = [
            "Project Manager",
            "Team Lead",
            "Business Manager"
        ]

    elif prediction == "Creative Innovator":

        careers = [
            "Graphic Designer",
            "Content Creator",
            "UX Designer"
        ]

    elif prediction == "Social Connector":

        careers = [
            "Marketing Specialist",
            "Sales Manager",
            "HR Specialist"
        ]

    elif prediction == "Strategic Thinker":

        careers = [
            "Software Engineer",
            "Data Scientist",
            "Business Analyst"
        ]

    else:

        careers = [
            "Coordinator",
            "Administrator",
            "Operations Officer"
        ]

    st.subheader("💼 Recommended Careers")

    c1,c2,c3 = st.columns(3)

    c1.success(careers[0])
    c2.success(careers[1])
    c3.success(careers[2])

else:

    st.info(
        "👈 Complete the questionnaire in the sidebar and click Analyse Personality."
    )