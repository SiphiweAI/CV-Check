---
title: AI Resume Matcher
emoji: 📄
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: "1.24.0"
app_file: app.py
pinned: true
---

# 📄 AI Resume Matcher (Open-Source LLM Edition)

A fully open-source app that matches resumes to job descriptions using semantic similarity and skill overlap — with recruiter-style feedback powered by TinyLlama.

---

## 🚀 Features

- 📄 Upload resume (PDF)
- 📋 Paste job description
- 🧠 Get match score (semantic + skill-based)
- 💬 Recruiter-style feedback from **TinyLlama**
- ⚙️ 100% open-source — deploy on Hugging Face Spaces (CPU-only)

---

## 🛠 Tech Stack

- **Frontend**: Streamlit
- **NLP & Skills**: spaCy, SkillNer
- **Embeddings**: all-MiniLM-L6-v2 (sentence-transformers)
- **LLM**: TinyLlama 1.1B Chat via `transformers`
- **PDF Parsing**: PyMuPDF

---

## 📦 Setup


# Clone repo
git clone https://huggingface.co/spaces/your-username/resume-matcher
cd resume-matcher

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
🧪 Try It Online
Run in-browser via Hugging Face Spaces:

👉 https://huggingface.co/spaces/your-username/resume-matcher

📁 Files Overview
bash
Copy
Edit
resume-matcher/
├── app.py                  # Streamlit frontend
├── resume_parser.py        # Resume PDF parser
├── job_parser.py           # Skill extraction from job text
├── match_engine.py         # Match score logic
├── feedback_generator.py   # TinyLlama recruiter feedback
├── requirements.txt        # Python dependencies
└── README.md               # Project info
📄 License
MIT License.
Note: PyMuPDF is AGPL-3.0. All models used are Apache 2.0 or MIT.

🙌 Credits
TinyLlama — Open LLM

sentence-transformers

SkillNer

spaCy

Hugging Face Spaces