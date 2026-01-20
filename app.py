import streamlit as st
from resume_generator import generate_resume, generate_cover_letter
from fpdf import FPDF

# ---------------------------------
# Page Config
# ---------------------------------
st.set_page_config(page_title="AI Resume Builder", layout="wide")
st.title("📄 AI Resume & Portfolio Builder")

# ---------------------------------
# Utility Functions
# ---------------------------------
def clean_for_pdf(text):
    replacements = {
        "–": "-",
        "—": "-",
        "’": "'",
        "“": '"',
        "”": '"',
        "•": "-",
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text


def split_name_and_body(resume_text):
    lines = resume_text.strip().split("\n")
    name = lines[0]
    body = "\n".join(lines[1:])
    return name, body

# ---------------------------------
# User Inputs
# ---------------------------------
name = st.text_input("Full Name")
education = st.text_area("Education")
skills = st.text_area("Skills (comma separated)")
projects = st.text_area("Projects")
experience = st.text_area("Experience")
role = st.text_input("Target Job Role")

# ---------------------------------
# Generate Resume
# ---------------------------------
if st.button("🚀 Generate Resume"):
    data = {
        "name": name,
        "education": education,
        "skills": skills,
        "projects": projects,
        "experience": experience,
        "role": role
    }

    resume_text = generate_resume(data)
    cover_letter = generate_cover_letter(data)

    # -----------------------------
    # Display on Screen
    # -----------------------------
    st.subheader("📝 Generated Resume")
    st.text(resume_text)

    st.subheader("✉️ Cover Letter")
    st.text(cover_letter)

    # -----------------------------
    # PDF Generation
    # -----------------------------
    resume_text_pdf = clean_for_pdf(resume_text)
    name_text, body_text = split_name_and_body(resume_text_pdf)

    pdf = FPDF()
    pdf.add_page()

    # Name (Centered + Bold)
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 12, name_text.upper(), ln=True, align="C")

    pdf.ln(6)

    # Body
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, body_text)

    pdf_bytes = pdf.output(dest="S").encode("latin-1")

    st.download_button(
        label="📥 Download Resume as PDF",
        data=pdf_bytes,
        file_name="AI_Resume.pdf",
        mime="application/pdf"
    )
