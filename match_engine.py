from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def semantic_match_score(resume_text, job_text):
    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    job_embedding = model.encode(job_text, convert_to_tensor=True)
    score = util.pytorch_cos_sim(resume_embedding, job_embedding).item()
    return round(score * 100, 2)

def hybrid_match_score(resume, job, weight_semantic=0.7, weight_skill=0.3):
    semantic_score = semantic_match_score(resume["text"], job["text"]) / 100

    resume_skills = set(resume["skills"])
    job_skills = set(job["skills_required"])
    matched_skills = resume_skills & job_skills
    missing_skills = job_skills - resume_skills
    skill_overlap = len(matched_skills) / len(job_skills) if job_skills else 0.0

    final_score = (semantic_score * weight_semantic) + (skill_overlap * weight_skill)

    return {
        "match_score": round(final_score * 100, 2),
        "semantic_score": round(semantic_score * 100, 2),
        "skill_overlap_score": round(skill_overlap * 100, 2),
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills)
    }
