import json
import re
import spacy
from spacy import load
from spacy.matcher import PhraseMatcher
from skillNer.skill_extractor_class import SkillExtractor

with open("synonyms.json", "r") as f:
    synonym_map = json.load(f)

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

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

skill_extractor = SkillExtractor(nlp, skills_db=skills_db, phraseMatcher=PhraseMatcher)

# phrase_matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
# patterns = [nlp(skill) for skill in set(synonym_map.keys())]
# phrase_matcher.add("SKILL", patterns)

def normalize_skill(skill):
    return synonym_map.get(skill.lower().strip(), skill.lower().strip())

def parse_job_description(text):
    doc = nlp(text)

    annotations = skill_extractor.annotate(text)
    extracted_skills = {
        normalize_skill(match["doc_node_value"])
        for match in annotations.get("results", {}).get("full_matches", [])}

    # matches = phrase_matcher(doc)
    # keyword_skills = {
    #     normalize_skill(doc[start:end].text)
    #     for _, start, end in matches}

    all_skills = sorted(extracted_skills)

    experience_match = re.search(r'(\d+)\+?\s*(?:years|yrs)', text.lower())
    experience_required = int(experience_match.group(1)) if experience_match else None

    return {
        "text": text,
        "skills_required": all_skills,
        "experience_required": experience_required}