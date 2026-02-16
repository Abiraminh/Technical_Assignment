
import streamlit as st
import requests
from datetime import date

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Resume Management System", layout="centered")

st.title("📄 Resume Management System")

tab1, tab2 = st.tabs(["➕ Upload Resume", "📋 View Candidates"])

# =========================
# TAB 1 : UPLOAD RESUME
# =========================
with tab1:
    st.subheader("Upload Candidate Resume")

    with st.form("upload_form"):
        full_name = st.text_input("Full Name *")

        dob = st.date_input(
            "Date of Birth *",
            min_value=date(1960, 1, 1),
            max_value=date.today()
        )

        contact = st.text_input("Contact Number *")
        address = st.text_area("Contact Address *")

        education = st.selectbox(
            "Education Qualification *",
            ["Select", "B.E / B.Tech", "B.Sc", "BCA", "M.E / M.Tech", "M.Sc", "MCA", "PhD"]
        )

        grad_year = st.selectbox(
            "Graduation Year *",
            ["Select"] + list(range(2000, 2031))
        )

        experience_type = st.selectbox(
            "Experience Type *",
            ["Select", "Fresher", "Experienced"]
        )

        if experience_type == "Fresher":
            experience = 0
            st.success("Experience automatically set to 0 for Fresher")
        elif experience_type == "Experienced":
            experience = st.number_input("Years of Experience *", 1, 40)
        else:
            experience = None

        skills_list = st.multiselect(
            "Skill Set *",
            [
                "Python", "Java", "JavaScript", "FastAPI",
                "Django", "React", "Node.js", "SQL",
                "MongoDB", "AWS", "Docker"
            ]
        )

        resume = st.file_uploader(
            "Upload Resume *",
            type=["pdf", "doc", "docx"]
        )

        submit = st.form_submit_button("Upload Resume")

    # -------- VALIDATION & SUBMISSION --------
    if submit:
        if (
            not full_name
            or not contact
            or not address
            or education == "Select"
            or grad_year == "Select"
            or experience_type == "Select"
            or not skills_list
            or resume is None
        ):
            st.error("❌ Please fill **all the required details** before uploading.")
        else:
            files = {"resume": resume}
            data = {
                "full_name": full_name,
                "dob": dob.strftime("%Y-%m-%d"),
                "contact_number": contact,
                "address": address,
                "education": education,
                "graduation_year": grad_year,
                "experience": experience,
                "skills": ", ".join(skills_list)
            }

            response = requests.post(
                f"{API_URL}/upload",
                data=data,
                files=files
            )

            if response.status_code == 200:
                st.success("✅ Resume uploaded successfully!")
            else:
                st.error("❌ Upload failed. Please check backend and try again.")

# =========================
# TAB 2 : VIEW / SEARCH
# =========================
with tab2:
    st.subheader("Search Candidates")

    skill = st.selectbox(
        "Filter by Skill",
        [""] + [
            "Python", "Java", "JavaScript", "FastAPI",
            "Django", "React", "Node.js", "SQL",
            "MongoDB", "AWS", "Docker"
        ]
    )

    experience_filter = st.selectbox(
        "Experience",
        ["", "Fresher"] + list(range(1, 41))
    )

    graduation_year_filter = st.selectbox(
        "Graduation Year",
        [""] + list(range(2000, 2031))
    )

    if st.button("🔍 Search"):
        params = {}

        if skill:
            params["skill"] = skill

        if experience_filter:
            params["experience"] = 0 if experience_filter == "Fresher" else experience_filter

        if graduation_year_filter:
            params["graduation_year"] = graduation_year_filter

        res = requests.get(f"{API_URL}/candidates", params=params)

        if res.status_code == 200 and res.json():
            st.success(f"Found {len(res.json())} candidate(s)")
            st.json(res.json())
        else:
            st.warning("No candidates found")
