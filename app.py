import streamlit as st
import openai
import os
import random

# --- OpenAI API key ---
openai.api_key = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="Health Helper App", page_icon="🏥", layout="wide")

st.title("🏥 Health Helper App 💪")
st.write("AI-powered health advice + daily tips!")

# --- Session state for history ---
if "history" not in st.session_state:
    st.session_state.history = []

# --- Random tips ---
tips = {
    "Hydration": ["Drink at least 8 glasses of water today.", "Avoid sugary drinks."],
    "Exercise": ["Take a 30-minute walk.", "Do 10 push-ups or stretches."],
    "Sleep": ["Aim for 7-8 hours of sleep.", "Avoid screens 1 hour before bed."],
    "Nutrition": ["Eat more fruits and vegetables.", "Limit processed foods."],
    "Mental Health": ["Take 5 minutes to meditate.", "Practice deep breathing."]
}

category = random.choice(list(tips.keys()))
tip = random.choice(tips[category])

# --- Layout with columns ---
left_col, right_col = st.columns([2, 1])

with left_col:
    st.subheader("Check Your Symptom 🤒")
    symptom = st.text_input("Enter your symptom here:")
    if st.button("Get Info"):
        if symptom:
            st.write("AI is thinking... 🤖")
            st.session_state.history.append(symptom)
            try:
                response = openai.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": f"I have this symptom: {symptom}. Provide safe, general advice."}]
                )
                answer = response.choices[0].message.content
                st.success(answer)
            except Exception as e:
                st.error(f"Something went wrong: {e}")
        else:
            st.warning("Please enter a symptom first.")
    
    # Symptom history in expander
    with st.expander("Your Symptom History 📋"):
        if st.session_state.history:
            for i, item in enumerate(st.session_state.history[::-1], start=1):
                st.write(f"{i}. {item}")
        else:
            st.write("No symptoms yet.")

with right_col:
    st.subheader("Daily Health Tip 💡")
    st.info(f"**{category} Tip:** {tip}")
    
    st.subheader("Trusted Resources 🌐")
    st.markdown("[CDC - Symptoms](https://www.cdc.gov/health/symptoms.html)")
    st.markdown("[WebMD - Symptom Checker](https://www.webmd.com/symptoms)")
    st.markdown("[WHO - Health Topics](https://www.who.int/health-topics)")

