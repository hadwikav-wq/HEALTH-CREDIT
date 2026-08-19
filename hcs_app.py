import streamlit as st

# Page setup
st.set_page_config(
    page_title="Health Credit",
    page_icon="❤️",
    layout="wide"
)

# Title
st.title("❤️ Health Credit")
st.subheader("Your health has a history.")

st.divider()

# Health input section
st.header("📝 Enter Your Health Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input(
        "Age",
        min_value=10,
        max_value=100,
        value=21
    )

    steps = st.number_input(
        "Daily Steps",
        min_value=0,
        max_value=50000,
        value=7000
    )

    exercise = st.number_input(
        "Exercise per day (minutes)",
        min_value=0,
        max_value=300,
        value=30
    )

    sleep = st.number_input(
        "Sleep per night (hours)",
        min_value=0.0,
        max_value=24.0,
        value=7.0,
        step=0.5
    )

with col2:
    water = st.number_input(
        "Water intake (litres/day)",
        min_value=0.0,
        max_value=10.0,
        value=2.0,
        step=0.1
    )

    healthy_meals = st.slider(
        "Healthy meals per day",
        min_value=0,
        max_value=5,
        value=3
    )

    stress = st.selectbox(
        "Stress level",
        ["Low", "Moderate", "High"]
    )

    smoking = st.selectbox(
        "Do you smoke?",
        ["No", "Yes"]
    )

    alcohol = st.selectbox(
        "Do you consume alcohol?",
        ["No", "Yes"]
    )

checkup = st.selectbox(
    "Preventive health checkup",
    ["Up to date", "Not up to date"]
)

st.divider()

# Calculate button
if st.button("🚀 Calculate My HCS", use_container_width=True):

    # Activity score
    step_score = min(steps / 10000 * 70, 70)
    exercise_score = min(exercise / 30 * 30, 30)

    activity_score = min(step_score + exercise_score, 100)

    # Sleep score
    if 7 <= sleep <= 9:
        sleep_score = 100
    elif 6 <= sleep < 7 or 9 < sleep <= 10:
        sleep_score = 80
    elif 5 <= sleep < 6 or 10 < sleep <= 11:
        sleep_score = 60
    else:
        sleep_score = 40

    # Nutrition score
    water_score = min(water / 2.5 * 50, 50)
    meal_score = min(healthy_meals / 3 * 50, 50)

    nutrition_score = min(water_score + meal_score, 100)

    # Prevention score
    if checkup == "Up to date":
        prevention_score = 100
    else:
        prevention_score = 60

    # Lifestyle score
    lifestyle_score = 100

    if stress == "Moderate":
        lifestyle_score -= 15
    elif stress == "High":
        lifestyle_score -= 30

    if smoking == "Yes":
        lifestyle_score -= 30

    if alcohol == "Yes":
        lifestyle_score -= 15

    lifestyle_score = max(lifestyle_score, 0)

    # Final HCS
    hcs = (
        activity_score * 0.25
        + sleep_score * 0.20
        + nutrition_score * 0.20
        + prevention_score * 0.20
        + lifestyle_score * 0.15
    )

    hcs = round(hcs * 10)

    # Results
    st.divider()

    st.header("📊 Your Health Credit Score")

    st.metric(
        "HCS Score",
        f"{hcs} / 1000"
    )

    # Score category
    if hcs < 400:
        category = "Needs Attention"
    elif hcs < 600:
        category = "Needs Improvement"
    elif hcs < 750:
        category = "Good"
    elif hcs < 900:
        category = "Very Good"
    else:
        category = "Excellent"

    st.success(f"Your HCS level: **{category}**")

    # Category scores
    st.subheader("Your Health Overview")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("🏃 Activity", f"{round(activity_score)}/100")
    c2.metric("💤 Sleep", f"{round(sleep_score)}/100")
    c3.metric("🥗 Nutrition", f"{round(nutrition_score)}/100")
    c4.metric("🩺 Prevention", f"{round(prevention_score)}/100")
    c5.metric("🌱 Lifestyle", f"{round(lifestyle_score)}/100")

    # Find weakest area
    scores = {
        "Activity": activity_score,
        "Sleep": sleep_score,
        "Nutrition": nutrition_score,
        "Prevention": prevention_score,
        "Lifestyle": lifestyle_score
    }

    lowest_area = min(scores, key=scores.get)

    st.divider()

    st.subheader("🎯 Your Biggest Improvement Area")

    st.info(
        f"Your current focus area is **{lowest_area}**. "
        "Improving this area can help increase your HCS."
    )

    # Recommendation
    st.subheader("💡 Personalized Recommendation")

    if lowest_area == "Activity":
        st.write(
            "Try gradually increasing your daily movement and "
            "include regular physical activity."
        )

    elif lowest_area == "Sleep":
        st.write(
            "Try maintaining a consistent sleep schedule and "
            "aim for adequate sleep each night."
        )

    elif lowest_area == "Nutrition":
        st.write(
            "Focus on balanced meals, adequate hydration, "
            "and a variety of nutritious foods."
        )

    elif lowest_area == "Prevention":
        st.write(
            "Keep routine preventive healthcare and recommended "
            "screenings up to date."
        )

    elif lowest_area == "Lifestyle":
        st.write(
            "Focus on stress management and reducing unhealthy "
            "lifestyle habits."
        )

st.divider()

st.caption(
    "HCS is a wellness scoring prototype and is not a medical diagnosis "
    "or a replacement for professional medical advice."
)