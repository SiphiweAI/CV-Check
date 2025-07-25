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
    prompt = f"""
### Instruction:
You're a recruiter evaluating a resume.

Job Description:
{job_text}

Resume:
{resume_text}

Candidate Match Score: {score}/100

Write a professional assessment that includes:
- Strengths
- Potential concerns
- A decision: Should this person be shortlisted?

### Response:
"""
    output = feedback_model(prompt)[0]["generated_text"]
    return output.split("### Response:")[-1].strip()
