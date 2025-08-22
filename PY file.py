import streamlit as st

# ---------------------------
# Page Setup
# ---------------------------
st.set_page_config(page_title="Audit Issue 1 – Estimated Liabilities", layout="centered")

# ---------------------------
# Title
# ---------------------------
st.title("Audit Issue 1 – Estimated Liabilities (Cell Phone Warranties)")

# ---------------------------
# Critical Thinking Refresher
# ---------------------------
st.write("### Critical Thinking Steps Refresher")
st.write("List the 3 critical thinking steps you will be applying (in the appropriate order).")

step1 = st.text_area("1.", height=50)
step2 = st.text_area("2.", height=50)
step3 = st.text_area("3.", height=50)

st.write("---")

# ---------------------------
# Audit Assignment
# ---------------------------
st.write("### Your Audit Assignment")
st.write("Verify the accuracy and completeness of the recorded liability for cell phone warranties.")

# ---------------------------
# Step Prompt
# ---------------------------
st.write("**Step 1**")
st.write("Ask yourself: What is the specific issue I need to resolve?")
st.write("✅ Do not list audit procedures yet. Focus on sub-questions.")

student_response = st.text_area("Enter your thoughts here:", height=100)

# ---------------------------
# Word Bank (Hidden from Student)
# ---------------------------
keywords_praise = ["new model", "new product", "new phone"]   # praise trigger
keywords_nudge = ["history", "warranty history", "check history"]  # too generic

# ---------------------------
# Feedback Logic
# ---------------------------
feedback = ""
if st.button("Submit Response"):
    response_lower = student_response.lower()
    if any(word in response_lower for word in keywords_praise):
        feedback = "✅ Excellent — you’ve identified the new product line risk."
    elif any(word in response_lower for word in keywords_nudge):
        feedback = "⚠️ Try to be more specific. For example, does the historical defect rate apply to the new phone?"
    elif student_response.strip() != "":
        feedback = "Good start — consider assumptions, benchmarks, economic conditions, or management bias that could affect the estimate."
    else:
        feedback = "Please enter a response before submitting."

if feedback:
    st.info(feedback)
