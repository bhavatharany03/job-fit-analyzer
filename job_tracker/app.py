import streamlit as st
from utils import extract_skills_from_jd, match_resume_to_jd, get_ai_suggestions

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Job Fit Analyzer",
    page_icon="🎯",
    layout="wide"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-title  { font-size: 2rem; font-weight: 700; margin-bottom: 0; }
    .sub-title   { color: #6b7280; font-size: 1rem; margin-bottom: 2rem; }
    .score-good  { color: #16a34a; font-size: 2.5rem; font-weight: 800; }
    .score-ok    { color: #d97706; font-size: 2.5rem; font-weight: 800; }
    .score-low   { color: #dc2626; font-size: 2.5rem; font-weight: 800; }
    .skill-pill  {
        display: inline-block; padding: 4px 12px; border-radius: 20px;
        font-size: 0.8rem; font-weight: 500; margin: 3px;
    }
    .matched  { background: #dcfce7; color: #166534; }
    .missing  { background: #fee2e2; color: #991b1b; }
    .section-head { font-size: 1rem; font-weight: 600; margin-bottom: 0.5rem; }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<p class="main-title">🎯 Job Fit Analyzer</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Paste any job description + your resume → get your fit score instantly</p>', unsafe_allow_html=True)

# ── Input section ─────────────────────────────────────────────────────────────
col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("#### 📄 Your Resume")
    resume_text = st.text_area(
        label="Resume",
        placeholder="Paste your full resume text here...\n\nExample:\nPython developer with 2 years experience in machine learning...\nSkills: Python, pandas, scikit-learn, SQL, TensorFlow...",
        height=320,
        label_visibility="collapsed"
    )

with col2:
    st.markdown("#### 💼 Job Description")
    jd_text = st.text_area(
        label="Job Description",
        placeholder="Paste the job description here...\n\nExample:\nWe are looking for a Data Scientist with experience in...\nRequired: Python, SQL, Machine Learning, AWS...",
        height=320,
        label_visibility="collapsed"
    )

# ── Analyse button ────────────────────────────────────────────────────────────
col_btn, col_empty = st.columns([1, 3])
with col_btn:
    analyse_clicked = st.button("🔍 Analyse My Fit", type="primary", use_container_width=True)

st.divider()

# ── Results section ───────────────────────────────────────────────────────────
if analyse_clicked:
    if not resume_text.strip() or not jd_text.strip():
        st.warning("⚠️  Please fill in both your resume and the job description.")
        st.stop()

    with st.spinner("Analysing your fit with AI..."):
        # Step 1: Extract skills from JD
        jd_data = extract_skills_from_jd(jd_text)

        # Step 2: Match resume against JD skills
        match_data = match_resume_to_jd(resume_text, jd_data["required_skills"])

        # Step 3: Get AI suggestions
        suggestions = get_ai_suggestions(
            resume_text, jd_text,
            match_data["missing_skills"],
            match_data["score"]
        )

    score = match_data["score"]
    score_class = "score-good" if score >= 70 else ("score-ok" if score >= 40 else "score-low")
    score_emoji = "🟢" if score >= 70 else ("🟡" if score >= 40 else "🔴")

    # ── Score row ─────────────────────────────────────────────────────────────
    r1, r2, r3, r4 = st.columns(4)
    with r1:
        st.metric("Fit Score", f"{score}%")
        st.progress(score / 100)
    with r2:
        st.metric("Skills Matched", f"{len(match_data['matched_skills'])} / {len(jd_data['required_skills'])}")
    with r3:
        st.metric("Skills Missing", len(match_data["missing_skills"]))
    with r4:
        st.metric("Role Type", jd_data.get("role_type", "N/A"))

    st.markdown(f"### {score_emoji} Overall Fit: <span class='{score_class}'>{score}%</span>", unsafe_allow_html=True)

    st.divider()

    # ── Skills breakdown ──────────────────────────────────────────────────────
    col_a, col_b = st.columns(2, gap="large")

    with col_a:
        st.markdown('<p class="section-head">✅ Skills You Already Have</p>', unsafe_allow_html=True)
        if match_data["matched_skills"]:
            pills = " ".join([f'<span class="skill-pill matched">{s}</span>' for s in match_data["matched_skills"]])
            st.markdown(pills, unsafe_allow_html=True)
        else:
            st.info("No matching skills found. Try updating your resume with more keywords.")

    with col_b:
        st.markdown('<p class="section-head">❌ Skills You Are Missing</p>', unsafe_allow_html=True)
        if match_data["missing_skills"]:
            pills = " ".join([f'<span class="skill-pill missing">{s}</span>' for s in match_data["missing_skills"]])
            st.markdown(pills, unsafe_allow_html=True)
        else:
            st.success("🎉 You have all the required skills!")

    st.divider()

    # ── AI Suggestions ────────────────────────────────────────────────────────
    st.markdown("### 💡 AI Career Coach Suggestions")
    st.info(suggestions)

    # ── JD breakdown ─────────────────────────────────────────────────────────
    with st.expander("📋 Full Job Description Analysis"):
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Required Skills Detected:**")
            for skill in jd_data.get("required_skills", []):
                st.markdown(f"- {skill}")
        with c2:
            st.markdown("**Experience Required:**")
            st.write(jd_data.get("experience", "Not specified"))
            st.markdown("**Key Responsibilities:**")
            for r in jd_data.get("responsibilities", [])[:5]:
                st.markdown(f"- {r}")

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<center><small>Built with Streamlit + Google Gemini API &nbsp;|&nbsp; "
    "Your resume data is never stored</small></center>",
    unsafe_allow_html=True
)
