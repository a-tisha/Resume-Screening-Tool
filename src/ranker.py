import os
from src.extractor import extract_skills  # Corrected absolute import

def calculate_match_score(jd_text, resume_text, must_haves):
    """
    Calculates a match score between the job description and the resume.
    """
    # Simple logic example: checking for must-have skills
    resume_text_lower = resume_text.lower()
    matches = [skill for skill in must_haves if skill.lower() in resume_text_lower]
    
    if not must_haves:
        return 0.0
    
    score = len(matches) / len(must_haves)
    return score