import streamlit as st

# ---------------------------------
# Page Configuration
# ---------------------------------
st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

# ---------------------------------
# Title
# ---------------------------------
st.title("ℹ️ About the Project")

st.markdown("---")

# ---------------------------------
# Project Description
# ---------------------------------
st.header("📌 Project Description")

st.write("""
The **Pet Adoption Success Prediction System** is a Machine Learning application
that predicts whether a pet is likely to be adopted based on its characteristics.

This project helps animal shelters and adoption centers identify pets that may need
additional care or promotional efforts to improve their chances of adoption.
""")

st.markdown("---")

# ---------------------------------
# Objectives
# ---------------------------------
st.header("🎯 Objectives")

st.write("""
- Predict the likelihood of pet adoption.
- Compare multiple Machine Learning algorithms.
- Assist animal shelters in decision-making.
- Build a user-friendly prediction system using Streamlit.
""")

st.markdown("---")

# ---------------------------------
# Features Used
# ---------------------------------
st.header("📋 Features Used")

col1, col2 = st.columns(2)

with col1:
    st.write("""
- 🐶 Pet Type
- 🎂 Age (Months)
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

st.markdown("---")

# ---------------------------------
# Algorithms
# ---------------------------------
st.header("🤖 Machine Learning Algorithms")

st.success("""
✅ K-Nearest Neighbors (KNN)

✅ Random Forest Classifier
""")

st.markdown("---")

# ---------------------------------
# Technologies
# ---------------------------------
st.header("💻 Technologies Used")

st.write("""
- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Pickle
""")

st.markdown("---")

# ---------------------------------
# Workflow
# ---------------------------------
st.header("⚙️ Project Workflow")

st.code("""
Dataset
   │
   ▼
Data Preprocessing
   │
   ▼
Label Encoding
   │
   ▼
Train-Test Split
   │
   ▼
Machine Learning Models
(KNN & Random Forest)
   │
   ▼
Prediction
""")

st.markdown("---")

# ---------------------------------
# Evaluation Metrics
# ---------------------------------
st.header("📊 Evaluation Metrics")

st.write("""
The models were evaluated using:

✅ Accuracy

✅ Cross Validation

✅ Hyperparameter Tuning

✅ Confusion Matrix

✅ Classification Report
""")

st.markdown("---")

# ---------------------------------
# Advantages
# ---------------------------------
st.header("⭐ Advantages")

st.write("""
✔ Fast prediction

✔ Easy to use

✔ Helps improve pet adoption planning

✔ Supports multiple Machine Learning algorithms

✔ User-friendly interface
""")

st.markdown("---")

# ---------------------------------
# Future Scope
# ---------------------------------
st.header("🚀 Future Scope")

st.write("""
- Add image-based pet prediction.
- Integrate Deep Learning models.
- Deploy on cloud platforms.
- Connect with real-time adoption databases.
- Develop a mobile application.
""")

st.markdown("---")

# ---------------------------------
# Developer
# ---------------------------------
st.header("👩‍💻 Developer")

st.info("""
**Project:** Pet Adoption Success Prediction

**Developed Using:** Python, Streamlit & Machine Learning

**Algorithms:** KNN & Random Forest
""")

st.markdown("---")

st.markdown(
"""
<div style="text-align:center">

## 🐾 Every Pet Deserves a Loving Home ❤️

Thank you for using this application.

</div>
""",
unsafe_allow_html=True
)