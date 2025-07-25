import fitz  # PyMuPDF
import re
import spacy
import spacy.cli
from spacy.matcher import PhraseMatcher
from skillNer.skill_extractor_class import SkillExtractor
import json

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

with open("synonyms.json", "r") as f:
    synonym_map = json.load(f)

# Convert synonym_map keys into the richer skills_db format skillNer needs
skills_db = {}
for skill_key in synonym_map.keys():
    cleaned_skill = skill_key.strip().lower()

    # Make sure the skill name is not empty
    if not cleaned_skill:
        continue
        
    skills_db[skill_key] = {
        "skill_len": len(skill_key.split()),
        "high_surfce_forms": {"full": cleaned_skill},
        "low_surface_forms": [cleaned_skill],
        "match_on_tokens": True 
    }

# phrase_matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
# patterns = [nlp.make_doc(skill) for skill in synonym_map.keys()]
# phrase_matcher.add("SKILL", patterns)

skill_extractor = SkillExtractor(nlp, skills_db=skills_db, phraseMatcher=PhraseMatcher)

def normalize_skill(skill):
    return synonym_map.get(skill.lower().strip(), skill.lower().strip())

def extract_text_from_pdf(path):
    doc = fitz.open(path)
    return " ".join(page.get_text() for page in doc)

def parse_cv(text):
    doc = nlp(text)

    annotations = skill_extractor.annotate(text)
    skillner_skills = {
        normalize_skill(match["doc_node_value"])
        for match in annotations.get("results", {}).get("full_matches", [])
    }

    # matches = phrase_matcher(doc)
    # keyword_skills = {
    #     normalize_skill(doc[start:end].text)
    #     for _, start, end in matches
    # }

    all_skills = sorted(skillner_skills)

    experience_match = re.search(r'(\d+)\+?\s*(?:years|yrs)', text.lower())
    years_exp = int(experience_match.group(1)) if experience_match else None

    return {
        "text": text,
        "skills": all_skills,
        "years_experience": years_exp
    }