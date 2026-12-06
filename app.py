
import streamlit as st

st.set_page_config(
    page_title="Student Marks Calculator",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Student Marks Calculator")
st.write("Calculate your total marks and percentage.")

name = st.text_input("Enter Student Name")

st.subheader("Enter Subject Marks")

subjects = ["Physics", "Chemistry", "Maths", "English", "Hindi"]

marks = []

for subject in subjects:
    mark = st.number_input(
        subject,
        min_value=0,
        max_value=100,
        value=0,
        step=1
    )
    marks.append(mark)

if st.button("Calculate Result"):
    if not name.strip():
        st.warning("Please enter student name.")
    else:
        total = sum(marks)
        percentage = total / 5

        st.success(f"Result for {name}")
        st.metric("Total Marks", f"{total}/500")
        st.metric("Percentage", f"{percentage:.2f}%")

        if all(mark >= 33 for mark in marks):
            st.success("Congratulations! PASS 🎉")
        else:
            st.error("Result: FAIL")

st.caption("Made with Python and Streamlit")
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 33:
    grade = "D"
else:
    grade = "Fail"

st.metric("Grade", grade)

st.subheader("🏆 Student Result Card")

st.write(f"**Student Name:** {name}")
st.write(f"**Total Marks:** {total}/500")
st.write(f"**Percentage:** {percentage:.2f}%")
st.write(f"**Grade:** {grade}")

st.write("### Subject-wise Marks")

for subject, mark in zip(subjects, marks):
    st.write(f"{subject}: {mark}/100")
st.metric("Grade", grade)if all(mark >= 33 for mark in marks):
    status = "PASS"
else:
    status = "FAIL"

st.metric("Result Status", status)
