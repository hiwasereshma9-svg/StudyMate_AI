
import streamlit as st

st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖")

st.title("🤖 College FAQ Chatbot")
st.write("Welcome! Ask me anything about college.")

faqs = {
    "admission": "For admission details, contact your college admission office.",
    "fees": "For fee details, contact your college accounts department.",
    "courses": "Please check your college website for available courses.",
    "exam": "Check your college notice board for exam dates and timetable.",
    "attendance": "Attendance rules depend on your college and university.",
    "placement": "Contact your Training and Placement Cell for placement updates.",
    "library": "Contact your college library for book and timing details."
}

question = st.text_input("Ask your question:")

if st.button("Get Answer"):
    if question.strip():
        found = False

        for keyword, answer in faqs.items():
            if keyword in question.lower():
                st.success(answer)
                found = True
                break

        if not found:
            st.warning("Sorry, I don't know that answer. Please ask about admission, fees, courses, exams, attendance, placement or library.")
    else:
        st.warning("Please enter a question.")

st.caption("CodeAlpha Internship Project - Task 2")
