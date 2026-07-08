import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

# ---------------------------------
# Page Configuration
# ---------------------------------
st.set_page_config(
    page_title="Model Performance",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Model Performance Comparison")

st.write(
    "This page compares the performance of the Machine Learning algorithms used in this project."
)

st.markdown("---")

# ---------------------------------
# Accuracy Values
# ---------------------------------
# Replace these values with your actual accuracies

knn_accuracy = 0.937
rf_accuracy = 0.987

# ---------------------------------
# Accuracy Table
# ---------------------------------

performance = pd.DataFrame({
    "Algorithm": [
        "K-Nearest Neighbors",
        "Random Forest"
    ],
    "Accuracy": [
        knn_accuracy,
        rf_accuracy
    ]
})

st.subheader("📋 Accuracy Comparison")

st.dataframe(
    performance,
    use_container_width=True
)

st.markdown("---")

# ---------------------------------
# Accuracy Chart
# ---------------------------------

st.subheader("📈 Accuracy Graph")

fig, ax = plt.subplots(figsize=(7,4))

bars = ax.bar(
    performance["Algorithm"],
    performance["Accuracy"]
)

ax.set_ylim(0,1)

ax.set_ylabel("Accuracy")

ax.set_title("Model Accuracy Comparison")

for bar in bars:

    height = bar.get_height()

    ax.text(
        bar.get_x()+bar.get_width()/2,
        height+0.01,
        f"{height:.2f}",
        ha="center"
    )

st.pyplot(fig)

st.markdown("---")

# ---------------------------------
# Best Model
# ---------------------------------

best_algorithm = performance.loc[
    performance["Accuracy"].idxmax(),
    "Algorithm"
]

best_accuracy = performance["Accuracy"].max()

st.success(
    f"🏆 Best Performing Model: **{best_algorithm}**"
)

st.metric(
    "Highest Accuracy",
    f"{best_accuracy*100:.2f}%"
)

st.markdown("---")

# ---------------------------------
# Evaluation Metrics
# ---------------------------------

st.subheader("📌 Evaluation Metrics Used")

st.write("""

✅ Accuracy

Measures how many predictions are correct.

---

✅ Confusion Matrix

Shows correct and incorrect predictions.

---

✅ Classification Report

Includes:

• Precision

• Recall

• F1 Score

""")

st.markdown("---")

st.info(
"""
The Random Forest model achieved the best performance for this dataset,
making it the preferred model for deployment.
"""
)