import streamlit as st
import math

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="🥗 AI Diet Plan Generator",
    page_icon="🥗",
    layout="wide"
)

# -------------------------------
# CUSTOM CSS
# -------------------------------
st.markdown("""
<style>

body{
    background-color:#f2fff5;
}

.main{
    background:#f8fff8;
}

.title{
    font-size:45px;
    color:#1b5e20;
    font-weight:bold;
    text-align:center;
}

.subtitle{
    text-align:center;
    font-size:20px;
    color:#4caf50;
}

.box{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 0px 15px rgba(0,0,0,0.2);
}

.result{
    background:#e8f5e9;
    padding:20px;
    border-radius:15px;
    border-left:8px solid green;
}

.tip{
    background:#fff8e1;
    padding:15px;
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# TITLE
# -------------------------------

st.markdown("<div class='title'>🥗 AI Diet Plan Generator</div>", unsafe_allow_html=True)

st.markdown("<div class='subtitle'>Personalized Healthy Diet Recommendation</div>", unsafe_allow_html=True)

st.write("")
st.write("")
left,right = st.columns(2)

with left:

    name = st.text_input("👤 Enter Your Name")

    age = st.number_input(
        "🎂 Age",
        min_value=5,
        max_value=100,
        value=20
    )

    gender = st.selectbox(
        "⚧ Gender",
        [
            "Male",
            "Female"
        ]
    )

    height = st.number_input(
        "📏 Height (cm)",
        min_value=80,
        max_value=250,
        value=170
    )

    weight = st.number_input(
        "⚖ Weight (kg)",
        min_value=20,
        max_value=200,
        value=65
    )

with right:

    goal = st.selectbox(
        "🎯 Goal",
        [
            "Weight Loss",
            "Weight Gain",
            "Maintain Weight"
        ]
    )

    activity = st.selectbox(
        "🏃 Activity Level",
        [
            "Sedentary",
            "Light",
            "Moderate",
            "Active"
        ]
    )

    food = st.radio(
        "🍽 Food Preference",
        [
            "Vegetarian",
            "Non Vegetarian"
        ]
    )

    disease = st.selectbox(
        "🩺 Health Condition",
        [
            "None",
            "Diabetes",
            "Blood Pressure",
            "Thyroid"
        ]
    )

st.write("")

generate = st.button(
    "🥗 Generate Diet Plan",
    use_container_width=True
)
# ----------------------------------------
# BMI & CALORIE CALCULATION
# ----------------------------------------

if generate:

    height_m = height / 100

    bmi = weight / (height_m ** 2)

    bmi = round(bmi, 1)

    # BMI Category

    if bmi < 18.5:
        bmi_status = "Underweight"
        color = "blue"

    elif bmi < 25:
        bmi_status = "Normal"
        color = "green"

    elif bmi < 30:
        bmi_status = "Overweight"
        color = "orange"

    else:
        bmi_status = "Obese"
        color = "red"

    # -----------------------------
    # BMR
    # -----------------------------

    if gender == "Male":

        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5

    else:

        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

    # -----------------------------
    # Activity Multiplier
    # -----------------------------

    activity_factor = {

        "Sedentary":1.2,
        "Light":1.375,
        "Moderate":1.55,
        "Active":1.725

    }

    calories = bmr * activity_factor[activity]

    # -----------------------------
    # Goal Wise Calories
    # -----------------------------

    if goal == "Weight Loss":

        calories -= 500

    elif goal == "Weight Gain":

        calories += 500

    calories = int(calories)

    # -----------------------------
    # RESULTS
    # -----------------------------

    st.success(f"Hello {name} 👋")

    col1,col2,col3 = st.columns(3)

    with col1:

        st.metric(
            "BMI",
            bmi
        )

    with col2:

        st.metric(
            "Calories",
            f"{calories} kcal"
        )

    with col3:

        st.metric(
            "Goal",
            goal
        )

    st.write("")

    st.subheader("📊 BMI Status")

    if bmi_status == "Underweight":

        st.info(bmi_status)

    elif bmi_status == "Normal":

        st.success(bmi_status)

    elif bmi_status == "Overweight":

        st.warning(bmi_status)

    else:

        st.error(bmi_status)

    progress = min(int((bmi / 40) * 100), 100)

    st.progress(progress)

    st.write("")
        # ----------------------------------------
    # DIET PLAN
    # ----------------------------------------

    st.header("🥗 Your Personalized Diet Plan")

    if food == "Vegetarian":

        if goal == "Weight Loss":

            breakfast = [
                "🥣 Oats with Milk",
                "🍎 Apple",
                "🥜 5 Almonds"
            ]

            lunch = [
                "🍚 Brown Rice",
                "🥗 Salad",
                "🥣 Dal"
            ]

            snacks = [
                "🍊 Orange",
                "🥛 Green Tea"
            ]

            dinner = [
                "🥗 Vegetable Soup",
                "🥬 Salad"
            ]

        elif goal == "Weight Gain":

            breakfast = [
                "🥛 Milk",
                "🥜 Dry Fruits",
                "🥪 Peanut Butter Sandwich"
            ]

            lunch = [
                "🍚 Rice",
                "🧀 Paneer Curry",
                "🥣 Dal"
            ]

            snacks = [
                "🍌 Banana Shake"
            ]

            dinner = [
                "🍞 Chapati",
                "🧀 Paneer",
                "🥛 Curd"
            ]

        else:

            breakfast = [
                "🥣 Oats",
                "🥛 Milk",
                "🍎 Apple"
            ]

            lunch = [
                "🍚 Rice",
                "🥣 Dal",
                "🥗 Salad"
            ]

            snacks = [
                "🍇 Fruits"
            ]

            dinner = [
                "🍞 Chapati",
                "🥬 Mixed Vegetables"
            ]

    else:

        if goal == "Weight Loss":

            breakfast = [
                "🥚 Boiled Eggs",
                "🍎 Apple"
            ]

            lunch = [
                "🍗 Grilled Chicken",
                "🥗 Salad"
            ]

            snacks = [
                "🥜 Almonds"
            ]

            dinner = [
                "🐟 Fish",
                "🥦 Vegetables"
            ]

        elif goal == "Weight Gain":

            breakfast = [
                "🥚 Omelette",
                "🥛 Milk"
            ]

            lunch = [
                "🍗 Chicken",
                "🍚 Rice"
            ]

            snacks = [
                "🍌 Banana Shake"
            ]

            dinner = [
                "🐟 Fish",
                "🍞 Chapati"
            ]

        else:

            breakfast = [
                "🥚 Eggs",
                "🥛 Milk"
            ]

            lunch = [
                "🍗 Chicken",
                "🥗 Salad"
            ]

            snacks = [
                "🍎 Fruits"
            ]

            dinner = [
                "🐟 Fish",
                "🍞 Chapati"
            ]

    c1, c2 = st.columns(2)

    with c1:

        st.subheader("🍳 Breakfast")
        for item in breakfast:
            st.write("✔", item)

        st.subheader("🍛 Lunch")
        for item in lunch:
            st.write("✔", item)

    with c2:

        st.subheader("🍎 Snacks")
        for item in snacks:
            st.write("✔", item)

        st.subheader("🌙 Dinner")
        for item in dinner:
            st.write("✔", item)
                # ----------------------------------------
    # WATER INTAKE
    # ----------------------------------------

    st.write("")
    st.header("💧 Daily Water Intake")

    water = round(weight * 0.035, 1)

    st.info(f"You should drink approximately **{water} Litres** of water every day.")

    # ----------------------------------------
    # EXERCISE PLAN
    # ----------------------------------------

    st.write("")
    st.header("🏃 Recommended Exercise")

    if goal == "Weight Loss":

        exercise = [
            "🚶 45 Minutes Brisk Walking",
            "🏃 20 Minutes Jogging",
            "🚴 Cycling",
            "🧘 Yoga",
            "🔥 15 Minutes Cardio"
        ]

    elif goal == "Weight Gain":

        exercise = [
            "🏋 Strength Training",
            "💪 Weight Lifting",
            "🥛 High Protein Diet",
            "😴 Sleep 8 Hours",
            "🚶 Light Walking"
        ]

    else:

        exercise = [
            "🚶 30 Minutes Walking",
            "🧘 Yoga",
            "🤸 Stretching",
            "🚴 Cycling",
            "🏸 Outdoor Games"
        ]

    for item in exercise:
        st.write("✔", item)

    # ----------------------------------------
    # HEALTH TIPS
    # ----------------------------------------

    st.write("")
    st.header("💡 Health Tips")

    tips = []

    if disease == "Diabetes":

        tips = [
            "Avoid sugary drinks.",
            "Eat more vegetables.",
            "Choose whole grains.",
            "Walk for 30 minutes daily."
        ]

    elif disease == "Blood Pressure":

        tips = [
            "Reduce salt intake.",
            "Eat fruits daily.",
            "Exercise regularly.",
            "Avoid processed foods."
        ]

    elif disease == "Thyroid":

        tips = [
            "Eat iodine-rich foods.",
            "Include protein in meals.",
            "Exercise daily.",
            "Sleep well."
        ]

    else:

        tips = [
            "Eat fresh fruits.",
            "Avoid junk food.",
            "Sleep at least 8 hours.",
            "Exercise regularly.",
            "Stay hydrated."
        ]

    for tip in tips:
        st.write("✅", tip)

    # ----------------------------------------
    # HEALTH SCORE
    # ----------------------------------------

    st.write("")
    st.header("⭐ Health Score")

    score = 100

    if bmi < 18.5 or bmi > 30:
        score -= 20

    if activity == "Sedentary":
        score -= 10

    if disease != "None":
        score -= 15

    score = max(score, 50)

    st.progress(score)

    st.success(f"🎉 Your Health Score: {score}/100")

    # ----------------------------------------
    # MOTIVATION
    # ----------------------------------------

    st.write("")
    st.balloons()

    st.success(f"""
{name},

Stay consistent with your healthy lifestyle.

✔ Eat Healthy
✔ Exercise Daily
✔ Drink Enough Water
✔ Sleep Well

Small healthy habits lead to big results!
""")

    # ----------------------------------------
    # FOOTER
    # ----------------------------------------

    st.write("---")
    st.caption("🥗 AI Diet Plan Generator | Built with Python & Streamlit ❤️")