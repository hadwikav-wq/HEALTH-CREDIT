import streamlit as st

# ---------------- PAGE SETUP ----------------
st.set_page_config(
    page_title="Health Credit",
    page_icon="❤️",
    layout="wide"
)
# ---------------- HEALTH CREDIT CALCULATION ----------------

def calculate_health_score(
    daily_steps,
    exercise_minutes,
    sleep_hours,
    water_liters,
    healthy_meals,
    stress_level,
    smoking,
    alcohol,
    preventive_checkup
):
    # Activity
    step_score = min(daily_steps / 8000 * 100, 100)
    exercise_score = min(exercise_minutes / 30 * 100, 100)

    activity_score = round(
        (step_score + exercise_score) / 2
    )

    # Sleep
    if 7 <= sleep_hours <= 9:
        sleep_score = 100
    elif sleep_hours < 7:
        sleep_score = max(0, 100 - (7 - sleep_hours) * 20)
    else:
        sleep_score = max(0, 100 - (sleep_hours - 9) * 20)

    sleep_score = round(sleep_score)

    # Nutrition
    water_score = min(water_liters / 2.5 * 100, 100)
    meal_score = min(healthy_meals / 3 * 100, 100)

    nutrition_score = round(
        (water_score + meal_score) / 2
    )

    # Prevention
    stress_score = {
        "Low": 100,
        "Medium": 70,
        "High": 40
    }.get(stress_level, 70)

    smoking_score = 100 if smoking == "No" else 40
    alcohol_score = 100 if alcohol == "No" else 60
    checkup_score = 100 if preventive_checkup == "Yes" else 50

    prevention_score = round(
        (
            stress_score
            + smoking_score
            + alcohol_score
            + checkup_score
        ) / 4
    )

    # Overall Health Credit Score
    overall_score = round(
        (
            activity_score
            + sleep_score
            + nutrition_score
            + prevention_score
        ) * 2.5
    )

    return {
        "activity": activity_score,
        "sleep": sleep_score,
        "nutrition": nutrition_score,
        "prevention": prevention_score,
        "overall": overall_score
    }
# ---------------- TITLE ----------------
st.title("❤️ Health Credit")
st.subheader("Your health has a history.")

st.divider()

# ---------------- MAIN SCORE CARDS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Health Credit Score",
        value="742 / 1000",
        delta="+18"
    )

with col2:
    st.metric(
        label="Health Credits",
        value="1,240 HC",
        delta="+120"
    )

with col3:
    st.metric(
        label="Monthly Improvement",
        value="18%",
        delta="Improving"
    )

st.divider()

# ---------------- HEALTH OVERVIEW ----------------
st.header("📊 Your Health Overview")

c1, c2, c3, c4 = st.columns(4)

# Activity
with c1:
    st.subheader("🏃 Activity")
    st.metric("Score", "82 / 100")
    st.progress(0.82)

# Sleep
with c2:
    st.subheader("💤 Sleep")
    st.metric("Score", "71 / 100")
    st.progress(0.71)

# Nutrition
with c3:
    st.subheader("🥗 Nutrition")
    st.metric("Score", "76 / 100")
    st.progress(0.76)

# Prevention
with c4:
    st.subheader("🩺 Prevention")
    st.metric("Score", "91 / 100")
    st.progress(0.91)

st.divider()

# ---------------- STATUS ----------------
st.header("🎯 Your HCS Status")

st.success(
    "Your Health Credit Score is **Good**. "
    "You are building positive health habits."
)

# ---------------- IMPROVEMENT ----------------
st.header("💡 Biggest Opportunity")

st.info(
    "Your **Sleep score (71/100)** is currently your biggest "
    "opportunity for improvement."
)

# ---------------- HEALTH CREDITS ----------------
st.header("⭐ Health Credit Activity")

a1, a2, a3 = st.columns(3)

with a1:
    st.metric("Daily Assessment", "+5 HC")

with a2:
    st.metric("Activity Goal", "+20 HC")

with a3:
    st.metric("Healthy Habit", "+15 HC")

st.divider()

# ---------------- WEEKLY PROGRESS ----------------
st.header("📈 Weekly HCS Progress")

weekly_scores = {
    "Monday": 680,
    "Tuesday": 695,
    "Wednesday": 710,
    "Thursday": 705,
    "Friday": 725,
    "Saturday": 735,
    "Sunday": 742
}

st.line_chart(weekly_scores)

st.divider()

# ---------------- HEALTH COACH ----------------
st.header("🤖 HCS Health Coach")

question = st.text_input(
    "Ask your Health Coach",
    placeholder="How can I improve my health score?"
)

if question:
    st.info(
        "Based on your current score, focus first on improving "
        "sleep consistency while maintaining your activity and "
        "prevention habits."
    )

st.divider()

st.caption(
    "HCS is a wellness scoring prototype and is not a medical diagnosis."
)
# ---------------- TEST CALCULATION ----------------

test_score = calculate_health_score(
    daily_steps=7000,
    exercise_minutes=30,
    sleep_hours=7,
    water_liters=2,
    healthy_meals=2,
    stress_level="Low",
    smoking="No",
    alcohol="No",
    preventive_checkup="Yes"
)

st.write("Test HCS:", test_score)