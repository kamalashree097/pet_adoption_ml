import streamlit as st

# -------------------------------
# Page Title
# -------------------------------
st.title("🏠 Home")

st.markdown("""
# 🐶 Welcome to Pet Adoption Success Prediction
""")

st.write("""
This application uses **Machine Learning** to predict whether a pet is likely to be adopted based on its characteristics.
""")

st.markdown("---")

# -------------------------------
# Objective & Algorithms
# -------------------------------

col1, col2 = st.columns(2)

with col1:

    st.info("""
### 🎯 Project Objective

To help animal shelters and adoption centers identify pets that are more or less likely to be adopted.

This can help improve adoption strategies and provide better care for pets.
""")

with col2:

    st.success("""
### 🤖 Algorithms Used

✅ K-Nearest Neighbors (KNN)

✅ Random Forest

✅ XGBoost
""")

st.markdown("---")

# -------------------------------
# Features Used
# -------------------------------

st.subheader("📋 Features Used")

c1, c2 = st.columns(2)

with c1:
    st.write("""
🐶 Pet Type

📅 Age

🚻 Gender

🐕 Breed

💉 Vaccinated
""")

with c2:
    st.write("""
🩺 Sterilized

❤️ Health

🎨 Color

💰 Adoption Fee

🐾 Quantity
""")

st.markdown("---")

# -------------------------------
# Workflow
# -------------------------------

st.subheader("⚙️ Project Workflow")

st.markdown("""""")

st.markdown("---")

# -------------------------------
# Dataset Information
# -------------------------------

st.subheader("📊 Dataset Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Dataset Size", "5000")

with col2:
    st.metric("Input Features", "10")

with col3:
    st.metric("Target", "Adoption Status")

st.markdown("---")

# -------------------------------
# Why This Project?
# -------------------------------

st.subheader("💡 Why This Project?")

st.write("""
- 🏡 Helps animal shelters make informed decisions.
- 📈 Predicts adoption chances using Machine Learning.
- 🤖 Compares multiple ML algorithms.
- ❤️ Encourages faster and better pet adoption.
""")

st.markdown("---")

# -------------------------------
# Footer
# -------------------------------

st.markdown("""
<div style="text-align:center; color:gray;">
<h4>🐾 Every pet deserves a loving home ❤️</h4>

Developed using <b>Python | Streamlit | Scikit-learn | XGBoost</b>
</div>
""", unsafe_allow_html=True)