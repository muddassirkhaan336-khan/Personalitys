# ==================================
# ASSESSMENT HEADER
# ==================================

st.markdown("""
<div style="
background: linear-gradient(135deg,#4f46e5,#7c3aed);
padding:35px;
border-radius:20px;
text-align:center;
margin-bottom:20px;
">
<h1 style="color:white;">
🧠 Personality DNA Assessment
</h1>

<p style="color:white;font-size:18px;">
Complete all sections to unlock your AI Personality Profile
</p>

</div>
""", unsafe_allow_html=True)

# ==================================
# TABS
# ==================================

tab1, tab2, tab3, tab4 = st.tabs([
    "👥 Social Intelligence",
    "🧠 Personality",
    "🚀 Leadership",
    "🎯 Goals & Lifestyle"
])

# ==================================
# TAB 1
# ==================================

with tab1:

    st.subheader("Social Intelligence Assessment")

    socializing = st.slider(
        "I enjoy meeting new people",
        1,5,3
    )

    communication = st.slider(
        "I communicate confidently",
        1,5,3
    )

    empathy = st.slider(
        "I understand other people's emotions",
        1,5,3
    )

    teamwork = st.slider(
        "I enjoy teamwork and collaboration",
        1,5,3
    )

# ==================================
# TAB 2
# ==================================

with tab2:

    st.subheader("Personality & Creativity")

    reading = st.slider(
        "I frequently read books or articles",
        1,5,3
    )

    creativity = st.slider(
        "I often generate new ideas",
        1,5,3
    )

    adaptability = st.slider(
        "I adapt easily to change",
        1,5,3
    )

    stress = st.slider(
        "I stay calm under pressure",
        1,5,3
    )

# ==================================
# TAB 3
# ==================================

with tab3:

    st.subheader("Leadership Assessment")

    leadership = st.slider(
        "I like leading others",
        1,5,3
    )

    confidence = st.slider(
        "I feel confident making decisions",
        1,5,3
    )

    decision = st.slider(
        "I take responsibility for difficult decisions",
        1,5,3
    )

    risk = st.slider(
        "I am comfortable taking calculated risks",
        1,5,3
    )

# ==================================
# TAB 4
# ==================================

with tab4:

    st.subheader("Goals & Lifestyle")

    exercise = st.slider(
        "I maintain healthy habits",
        1,5,3
    )

    planning = st.slider(
        "I plan tasks before starting",
        1,5,3
    )

    goal = st.slider(
        "I set long-term goals",
        1,5,3
    )

    st.success(
        "✅ Assessment Completed"
    )

# ==================================
# PROGRESS
# ==================================

progress_score = (
    socializing +
    communication +
    empathy +
    teamwork +
    reading +
    creativity +
    adaptability +
    stress +
    leadership +
    confidence +
    decision +
    risk +
    exercise +
    planning +
    goal
)

progress_percent = int((progress_score / 75) * 100)

st.markdown("### 📊 Assessment Completion")

st.progress(progress_percent)

st.write(f"Completion Score: {progress_percent}%")

# ==================================
# ANALYSE BUTTON
# ==================================

analyse = st.button(
    "🚀 Generate Personality DNA"
)

# ==================================
# PREDICTION
# ==================================

if analyse:

    with st.spinner("🧠 Analysing Behaviour Patterns..."):
        import time
        time.sleep(1)

    with st.spinner("📊 Calculating Personality DNA..."):
        time.sleep(1)

    with st.spinner("🎯 Building Intelligence Report..."):
        time.sleep(1)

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

    avatars = {
        "Natural Leader":"🦸",
        "Creative Innovator":"🎨",
        "Strategic Thinker":"🧠",
        "Social Connector":"🤝",
        "Balanced Personality":"⚖️"
    }

    avatar = avatars.get(prediction,"🧠")

    st.markdown(f"""
    <div style="
    background:#1e293b;
    padding:25px;
    border-radius:25px;
    text-align:center;
    ">
        <h1 style="font-size:100px;">
        {avatar}
        </h1>

        <h2 style="color:#60a5fa;">
        {prediction}
        </h2>

    </div>
    """, unsafe_allow_html=True)

    st.balloons()