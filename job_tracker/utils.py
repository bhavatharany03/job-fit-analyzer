import os
import json
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# ── Configure Groq client ─────────────────────────────────────────────────────
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL  = "llama-3.3-70b-versatile"   # Best free model on Groq — fast + smart


def _call_groq(prompt: str) -> str:
    """Call Groq and return raw text response."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=2048,
    )
    return response.choices[0].message.content.strip()


def _parse_json_from_response(text: str) -> dict:
    """Extract JSON from LLM response, even if wrapped in markdown code blocks."""
    clean = re.sub(r"```(?:json)?", "", text).replace("```", "").strip()
    try:
        return json.loads(clean)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", clean, re.DOTALL)
        if match:
            return json.loads(match.group())
        return {}


# ── 1. Extract skills from Job Description ────────────────────────────────────
def extract_skills_from_jd(jd_text: str) -> dict:
    prompt = f"""
You are an expert HR analyst. Analyze this job description and extract key information.

Return ONLY a valid JSON object (no extra text, no markdown) with this exact structure:
{{
  "role_type": "string - the job title / role type",
  "experience": "string - years of experience required",
  "required_skills": ["skill1", "skill2", "skill3"],
  "responsibilities": ["responsibility1", "responsibility2"]
}}

Rules:
- required_skills must be individual technology/tool/skill names (e.g. "Python", "SQL", "TensorFlow")
- Include both technical skills and soft skills if mentioned
- Keep responsibilities concise (max 10 words each), max 10 responsibilities
- Include ALL technical skills mentioned
- Return raw JSON only, no markdown fences

Job Description:
{jd_text}
"""
    raw  = _call_groq(prompt)
    data = _parse_json_from_response(raw)
    return {
        "role_type":        data.get("role_type", "Not specified"),
        "experience":       data.get("experience", "Not specified"),
        "required_skills":  [s.strip() for s in data.get("required_skills", [])],
        "responsibilities": data.get("responsibilities", [])
    }


# ── 2. Match resume skills against JD skills ──────────────────────────────────
def match_resume_to_jd(resume_text: str, required_skills: list) -> dict:
    if not required_skills:
        return {"matched_skills": [], "missing_skills": [], "score": 0}

    skills_str = ", ".join(required_skills)
    prompt = f"""
You are an expert resume screener. Given a resume and a list of required skills,
identify which skills are present in the resume (even if mentioned implicitly or
with slight name variations, e.g. "ML" = "Machine Learning", "Postgres" = "PostgreSQL").

Return ONLY a valid JSON object (no extra text, no markdown fences):
{{
  "matched_skills": ["skill1", "skill2"],
  "missing_skills": ["skill3", "skill4"]
}}

Required Skills: {skills_str}

Resume:
{resume_text}
"""
    raw  = _call_groq(prompt)
    data = _parse_json_from_response(raw)

    matched = data.get("matched_skills", [])
    missing = data.get("missing_skills", [])
    total   = len(required_skills)
    score   = round((len(matched) / total) * 100) if total > 0 else 0

    return {"matched_skills": matched, "missing_skills": missing, "score": score}


# ── 3. Generate AI career coach suggestions ───────────────────────────────────
def get_ai_suggestions(resume_text: str, jd_text: str,
                        missing_skills: list, fit_score: int) -> str:
    missing_str = ", ".join(missing_skills) if missing_skills else "none"
    prompt = f"""
You are a friendly career coach specialising in tech and data science jobs.

A candidate has a {fit_score}% fit score for a job. Their missing skills are: {missing_str}.

Based on their resume and the job description, give them:
1. One specific strength they should highlight in their cover letter
2. The top 2 missing skills to focus on learning first (with a free resource suggestion)
3. One quick tip to immediately improve their resume for this role

Keep the tone warm, practical, and motivating. Max 150 words. Write in natural paragraphs.

Resume: {resume_text[:800]}
Job Description: {jd_text[:800]}
"""
    return _call_groq(prompt)