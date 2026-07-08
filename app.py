import streamlit as st

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Pet Adoption Success Prediction",
    page_icon="🐶",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# Load CSS
# -------------------------------
def load_css():
    try:
        with open("style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except:
        pass

load_css()

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/616/616408.png",
    width=120
)

st.sidebar.title("🐾 Pet Adoption")

st.sidebar.markdown("---")

st.sidebar.success("Navigate using the pages below.")

st.sidebar.markdown("""
### 📌 Pages

🏠 Home

🔍 Predict

📊 Model Performance

ℹ️ About
""")

# -------------------------------
# Main Title
# -------------------------------
st.markdown("""
<h1 style='text-align:center;color:#ff4b4b;'>
🐶 Pet Adoption Success Prediction 🐱
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<h4 style='text-align:center;color:gray;'>
Helping pets find loving homes using Machine Learning
</h4>
""", unsafe_allow_html=True)

# -------------------------------
# Banner Image
# -------------------------------
st.image(
    "https://images.unsplash.com/photo-1548199973-03cce0bbc87b?w=1200",
    use_container_width=True
)

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------
# Project Overview
# -------------------------------
left, right = st.columns(2)

with left:

    st.info("""
### 🎯 Project Objective

This application predicts whether a pet is likely to be adopted successfully based on its characteristics.

The prediction is made using Machine Learning algorithms trained on pet adoption data.
""")

with right:

    st.success("""
### 🤖 Algorithms Used

✅ K-Nearest Neighbors (KNN)

✅ Random Forest

The algorithms are compared to evaluate their prediction performance.
""")

# -------------------------------
# Metrics
# -------------------------------
st.markdown("---")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Dataset Size", "5000 Pets")

with c2:
    st.metric("Algorithms", "2")

with c3:
    st.metric("Target", "Adoption Status")

# -------------------------------
# Features
# -------------------------------
st.markdown("---")

st.subheader("📋 Features Used for Prediction")

col1, col2 = st.columns(2)

with col1:

    st.write("""
- 🐶 Pet Type
- 📅 Age (Months)
- 🚻 Gender
- 🐕 Breed
- 💉 Vaccinated
""")

with col2:

    st.write("""
- 🩺 Sterilized
- ❤️ Health
- 🎨 Color
- 💰 Adoption Fee
- 🐾 Quantity
""")

# -------------------------------
# Workflow
# -------------------------------
st.markdown("---")

st.subheader("⚙️ Project Workflow")

st.write("""
Dataset

⬇️

Data Preprocessing

⬇️

Machine Learning Model

⬇️

Prediction

⬇️

Adoption Status
""")

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")

st.markdown("""
<div style='text-align:center;'>

### 🐾 Every pet deserves a loving home ❤️

Developed using **Python • Streamlit • Machine Learning**

</div>
""", unsafe_allow_html=True)