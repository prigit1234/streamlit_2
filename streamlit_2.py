import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Student Info App",
    page_icon="🎓",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
/* Main app background - soft gradient */
.stApp {
    background: linear-gradient(135deg, #dbeafe, #c7d2fe);  /* light blue gradient */
}

/* Title */
.title {
    text-align: center;
    font-size: 40px;
    font-weight: 700;
    color: #1e3a8a; /* dark blue */
    margin-bottom: 20px;
}

/* Card style */
.card {
    background-color: #f3f4f6;  /* soft gray */
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0px 10px 25px rgba(0, 0, 0, 0.1);
    margin-bottom: 20px;
}

/* Button styling */
.stButton > button {
    background-color: #1e40af;  /* dark blue */
    color: white;
    font-size: 16px;
    padding: 8px 20px;
    border-radius: 10px;
    border: none;
}

.stButton > button:hover {
    background-color: #1e3a8a;
}

/* Input labels */
label {
    font-weight: 600;
    color: #1e3a8a;
}

/* Dataframe table */
.stDataFrame div.block-container div.element-container div[data-testid="stDataFrame"] table {
    background-color: #e0e7ff !important; /* light blue for table background */
    color: #1e293b !important; /* dark text */
}

.stDataFrame th {
    background-color: #1e40af !important;  /* dark blue headers */
    color: white !important;
}

.stDataFrame td {
    background-color: #f3f4f6 !important;  /* soft gray cells */
    color: #1e293b !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown('<div class="title">🎓 Student Information App</div>', unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "students" not in st.session_state:
    st.session_state.students = pd.DataFrame(
        columns=["Roll No", "Name", "Course", "Marks"]
    )

# ---------------- INPUT FORM ----------------
st.markdown('<div class="card">', unsafe_allow_html=True)
st.subheader("➕ Add Student Details")

col1, col2 = st.columns(2)

with col1:
    roll_no = st.text_input("Roll Number")
    name = st.text_input("Student Name")

with col2:
    course = st.selectbox("Course", ["BCA", "BSc", "BCom", "BA", "MCA"])
    marks = st.number_input("Marks", min_value=0, max_value=100)

if st.button("Add Student"):
    if roll_no and name:
        new_data = pd.DataFrame([[roll_no, name, course, marks]],
                                columns=st.session_state.students.columns)
        st.session_state.students = pd.concat(
            [st.session_state.students, new_data],
            ignore_index=True
        )
        st.success("Student added successfully!")
    else:
        st.error("Please fill all required fields.")

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- DISPLAY DATA ----------------
st.markdown('<div class="card">', unsafe_allow_html=True)
st.subheader("📋 Student Records")

if st.session_state.students.empty:
    st.info("No student records available.")
else:
    st.dataframe(st.session_state.students, use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)
