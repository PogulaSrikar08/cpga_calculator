import streamlit as st

# Website title
st.title("🎓 CGPA Calculator")
st.write("Calculate your CGPA easily!")

# Number of subjects
subjects = st.number_input(
    "Enter number of subjects:",
    min_value=1,
    max_value=15,
    step=1
)

# Variables to store totals
total_credits = 0
total_grade_points = 0

# Create inputs for every subject
for i in range(subjects):

    st.subheader(f"Subject {i + 1}")

    credits = st.number_input(
        "Credits:",
        min_value=1,
        max_value=10,
        step=1,
        key=f"credit{i}"
    )

    grade = st.number_input(
        "Grade Point:",
        min_value=0,
        max_value=10,
        step=1,
        key=f"grade{i}"
    )

    # Calculate totals
    total_credits = total_credits + credits
    total_grade_points = total_grade_points + (credits * grade)


# Calculate button
if st.button("Calculate CGPA"):

    cgpa = total_grade_points / total_credits

    st.success(f"🎉 Your CGPA is: {cgpa:.2f}")