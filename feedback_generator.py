from transformers import pipeline

# Load TinyLlama for CPU-friendly text generation
feedback_model = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    tokenizer="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    max_new_tokens=512,
    temperature=0.7,
    do_sample=True)

def generate_feedback(resume_text, job_text, score):
    match_score_percent = round(score * 100, 2)
    
    if score >= 0.6:
        tone_instruction = """
The candidate seems to be a good match for the job. Write positive, professional feedback.
Highlight key strengths that align with the job, acknowledge relevant experience, and recommend shortlisting.
"""
    else:
        tone_instruction = """
The candidate appears to be a weak match for the job. Write professionally but critically.
Point out key gaps or concerns, especially missing core skills. Suggest that the candidate may not be the best fit.
"""

    prompt = f"""
### Instruction:
You're a recruiter evaluating a resume.

{tone_instruction}

Job Description:
{job_text}

Resume:
{resume_text}

Matched Skills: {", ".join(matched_skills) if matched_skills else "None"}
Missing Skills: {", ".join(missing_skills) if missing_skills else "None"}
Candidate Match Score: {match_score_percent}%

Write a professional assessment that includes:
- Strengths
- Potential concerns
- A decision: Should this person be shortlisted?

### Response:
"""
    output = feedback_model(prompt)[0]["generated_text"]
    return output.split("### Response:")[-1].strip()
