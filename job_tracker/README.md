# 🎯 Job Fit Analyzer — AI-Powered Resume Matcher

A Streamlit app that takes any job description + your resume and instantly gives
you a fit score, matched/missing skills, and personalised AI coaching tips.

Built with: Python · Streamlit · Google Gemini API

---

## 🚀 Quick Start (Local)

### Step 1 — Clone / download this project
```bash
git clone https://github.com/YOUR_USERNAME/job-fit-analyzer.git
cd job-fit-analyzer
```

### Step 2 — Create a virtual environment
```bash
python -m venv venv

# On Mac/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Get your FREE Gemini API Key
1. Go to https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key

### Step 5 — Set up your API key
```bash
# Copy the example env file
cp .env.example .env

# Open .env and replace "your_gemini_api_key_here" with your actual key
```

### Step 6 — Run the app
```bash
streamlit run app.py


```

The app will open at http://localhost:8501 🎉

---

## ☁️ Deploy to Streamlit Cloud (Free — Get a Public URL)

1. Push this project to a GitHub repo
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/job-fit-analyzer.git
   git push -u origin main
   ```

2. Go to https://share.streamlit.io and sign in with GitHub

3. Click "New app" → select your repo → set main file to `app.py`

4. Click "Advanced settings" → "Secrets" → paste:
   ```
   GEMINI_API_KEY = "your_gemini_api_key_here"
   ```

5. Click Deploy → in 2 minutes you have a live URL! 🚀

---

## 📁 Project Structure

```
job-fit-analyzer/
├── app.py              ← Main Streamlit app (UI)
├── utils.py            ← AI functions (Gemini API calls)
├── requirements.txt    ← Python dependencies
├── .env.example        ← Template for local API key
├── .streamlit/
│   └── secrets.toml.example  ← Template for cloud secrets
└── README.md
```

---

## 💡 How It Works

1. You paste your resume text and a job description
2. Gemini AI extracts all required skills from the JD
3. Gemini AI intelligently matches those skills against your resume
4. A fit score (0–100%) is calculated
5. Missing skills and personalised coaching tips are shown

---

## 🎯 Resume Bullet Points You Can Use

After building and deploying this:

- "Built and deployed an AI-powered job fit analyzer using Google Gemini API and Streamlit, featuring real-time resume-to-JD skill matching and personalized career coaching"
- "Designed prompt engineering pipeline to extract structured data (JSON) from unstructured job descriptions using LLMs"
- "Deployed full-stack AI web application on Streamlit Cloud with live public URL"

---

## 📈 Ideas to Extend This Project (for Level 2 on your resume)

- [ ] Add PDF resume upload (use pdfplumber)
- [ ] Store multiple JD analyses in a history table (use SQLite)
- [ ] Add cover letter generator tailored to the specific JD
- [ ] Add interview question predictor based on missing skills
- [ ] Email yourself the analysis report

---

Built by [Your Name] | [Your LinkedIn URL]
