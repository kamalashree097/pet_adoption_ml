import streamlit as st
import pandas as pd
import pickle

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Predict Pet Adoption",
    page_icon="🐶",
    layout="wide"
)

# -----------------------------
# Load Models
# -----------------------------
with open("random_forest_model.pkl", "rb") as file:
    rf_model = pickle.load(file)

with open("knn_model.pkl", "rb") as file:
    knn_model = pickle.load(file)

with open("label_encoders.pkl", "rb") as file:
    encoders = pickle.load(file)

with open("scaler.pkl", "rb") as file:
    scaler = pickle.load(file)

# -----------------------------
# Title
# -----------------------------
st.markdown("""
<h1 style='text-align:center;color:#1565C0;'>
🐾 Pet Adoption Prediction
</h1>
""", unsafe_allow_html=True)

st.info("Fill in all the pet details and click Predict.")

st.markdown("---")

# -----------------------------
# Select Algorithm
# -----------------------------
algorithm = st.selectbox(
    "🤖 Select Machine Learning Algorithm",
    ["Random Forest"]
)

st.markdown("---")

# -----------------------------
# Input Columns
# -----------------------------
col1, col2 = st.columns(2)

with col1:

    pet_type = st.selectbox(
        "🐶 Pet Type",
        encoders["PetType"].classes_
    )

    age = st.slider(
        "🎂 Age (Months)",
        1,
        120,
        12
    )

    gender = st.selectbox(
        "🚻 Gender",
        encoders["Gender"].classes_
    )

    breed = st.selectbox(
        "🐕 Breed",
        encoders["Breed"].classes_
    )

    vaccinated = st.selectbox(
        "💉 Vaccinated",
        encoders["Vaccinated"].classes_
    )

with col2:

    sterilized = st.selectbox(
        "🩺 Sterilized",
        encoders["Sterilized"].classes_
    )

    health = st.selectbox(
        "❤️ Health",
        encoders["Health"].classes_
    )

    fee = st.number_input(
        "💰 Adoption Fee",
        min_value=0,
        max_value=5000,
        value=100
    )

    color = st.selectbox(
        "🎨 Color",
        encoders["Color"].classes_
    )

    quantity = st.slider(
        "🐾 Quantity",
        1,
        5,
        1
    )

st.markdown("---")

predict = st.button(
    "🔍 Predict Adoption",
    use_container_width=True
)

# -----------------------------
# Prediction
# -----------------------------
if predict:

    sample = pd.DataFrame({

        "PetType":[encoders["PetType"].transform([pet_type])[0]],
        "AgeMonths":[age],
        "Gender":[encoders["Gender"].transform([gender])[0]],
        "Breed":[encoders["Breed"].transform([breed])[0]],
        "Vaccinated":[encoders["Vaccinated"].transform([vaccinated])[0]],
        "Sterilized":[encoders["Sterilized"].transform([sterilized])[0]],
        "Health":[encoders["Health"].transform([health])[0]],
        "AdoptionFee":[fee],
        "Color":[encoders["Color"].transform([color])[0]],
        "Quantity":[quantity]

    })

    # -----------------------------
    # Prediction
    # -----------------------------
    if algorithm == "Random Forest":

        prediction = rf_model.predict(sample)[0]
        probability = rf_model.predict_proba(sample)[0]

    else:

        sample_scaled = scaler.transform(sample)

        prediction = knn_model.predict(sample_scaled)[0]
        probability = knn_model.predict_proba(sample_scaled)[0]

    # -----------------------------
    # Confidence
    # -----------------------------
    if prediction == 1:
        confidence = probability[1] * 100
    else:
        confidence = probability[0] * 100

    st.markdown("---")

    st.subheader("📊 Prediction Result")

    if prediction == 1:

        st.success("🐶 High Adoption Chance!")

        st.balloons()

    else:

        st.error("⚠️ Low Adoption Chance!")

    st.progress(min(int(confidence), 100))

    st.metric(
        "Prediction Confidence",
        f"{confidence:.2f}%"
    )

    st.markdown("---")

    st.subheader("📋 Pet Details")

    c1, c2 = st.columns(2)

    with c1:
        st.write(f"**Pet Type:** {pet_type}")
        st.write(f"**Age:** {age} Months")
        st.write(f"**Gender:** {gender}")
        st.write(f"**Breed:** {breed}")
        st.write(f"**Vaccinated:** {vaccinated}")

    with c2:
        st.write(f"**Sterilized:** {sterilized}")
        st.write(f"**Health:** {health}")
        st.write(f"**Adoption Fee:** ₹ {fee}")
        st.write(f"**Color:** {color}")
        st.write(f"**Quantity:** {quantity}")

    st.markdown("---")

    st.info(
        f"🤖 Prediction generated using the **{algorithm}** Machine Learning model."
    )