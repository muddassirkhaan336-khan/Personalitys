import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier

# ==================================
# PAGE CONFIG
# ==================================

st.set_page_config(
    page_title="MindScope AI",
    page_icon="🧠",
    layout="wide"
)

# ==================================
# CUSTOM DESIGN
# ==================================

st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#0f172a,#111827);
color:white;
}

.card{
background:#1e293b;
padding:20px;
border-radius:20px;
border:1px solid #334155;
}

.big-title{
font-size:55px;
font-weight:800;
text-align:center;
color:#60a5fa;
}

.subtitle{
text-align:center;
font-size:20px;
color:#cbd5e1;
}

.badge{
background:#16a34a;
padding:10px;
border-radius:15px;
text-align:center;
font-size:24px;
font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# MODEL TRAINING
# ==================================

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

model.fit(X,y)

# ==================================
# HEADER
# ==================================

st.markdown("""
<div class='big-title'>
🧠 MindScope AI
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='subtitle'>
AI Powered Personality Intelligence Platform
</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================
# SIDEBAR
# ==================================

st.sidebar.title("📋 Assessment")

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

if st.sidebar.button("🚀 Analyse Personality"):

    data = pd.DataFrame([[
        exercise,reading,socializing,leadership,
        planning,risk,creativity,confidence,
        teamwork,stress,communication,empathy,
        adaptability,decision,goal
    ]], columns=X.columns)

    personality = model.predict(data)[0]

    avatars = {
        "Natural Leader":"🦸",
        "Creative Innovator":"🎨",
        "Strategic Thinker":"🧠",
        "Social Connector":"🤝",
        "Balanced Personality":"⚖️"
    }

    avatar = avatars.get(personality,"🧠")

    st.markdown(f"# {avatar}")

    st.markdown(f"""
    <div class='badge'>
    {personality}
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    leadership_score = leadership*20
    creativity_score = creativity*20
    confidence_score = confidence*20
    communication_score = communication*20
    empathy_score = empathy*20
    discipline_score = planning*20

    metrics = {
        "Leadership":leadership_score,
        "Creativity":creativity_score,
        "Confidence":confidence_score,
        "Communication":communication_score,
        "Empathy":empathy_score,
        "Discipline":discipline_score
    }

    # RADAR CHART

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=list(metrics.values()),
        theta=list(metrics.keys()),
        fill='toself',
        name='Profile'
    ))

    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0,100])),
        showlegend=False,
        template="plotly_dark",
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("📊 Personality DNA")

    for k,v in metrics.items():
        st.write(f"**{k}**")
        st.progress(v)

    st.divider()

    st.subheader("🏆 Strength Analysis")

    for k,v in metrics.items():
        if v >= 80:
            st.success(f"Strong {k}")

    st.divider()

    st.subheader("💼 Career Match Score")

    careers = {
        "Software Engineer":95,
        "Data Scientist":92,
        "Business Analyst":88,
        "Project Manager":85,
        "Researcher":80
    }

    for c,s in careers.items():
        st.write(f"**{c}**")
        st.progress(s)

    st.divider()

    st.subheader("🎯 AI Insights")

    st.info(f"""
    Your profile indicates traits of a
    **{personality}**.

    You demonstrate strong problem-solving,
    planning and behavioural intelligence.

    Recommended focus areas:
    • Leadership Development
    • Strategic Thinking
    • Communication Growth

    Overall Potential Score: **{round(sum(metrics.values())/len(metrics),1)}%**
    """)

else:

    st.info("👈 Complete the assessment and click Analyse Personality")