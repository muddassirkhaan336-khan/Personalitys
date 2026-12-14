import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Training data
X = pd.DataFrame({
    'Exercise':[1,2,3,4,5],
    'Reading':[5,4,3,2,1],
    'Socializing':[1,2,3,4,5],
    'Leadership':[2,3,4,5,5],
    'Planning':[5,5,4,3,2],
    'RiskTaking':[1,2,3,4,5],
    'Creativity':[3,4,5,5,4],
    'Confidence':[2,3,4,5,5],
    'Teamwork':[3,3,4,5,5],
    'StressHandling':[2,3,4,4,5],
    'Communication':[2,3,4,5,5],
    'Empathy':[5,4,4,3,2],
    'Adaptability':[2,3,4,5,5],
    'DecisionMaking':[2,3,4,5,5],
    'GoalSetting':[5,5,4,3,2]
})

y = [
    "Strategic Thinker",
    "Strategic Thinker",
    "Balanced Personality",
    "Natural Leader",
    "Social Connector"
]

model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X, y)

st.title("✅ Personality App Working")

st.success("Model trained successfully inside Streamlit")