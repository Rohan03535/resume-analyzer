from preprocess import clean_text
from skill_extractor import extract_skills
from vectorizer import TextVectorizer
from similarity import calculate_similarity

class ResumeMatcher:
    def __init__(self):
        self.vectorizer = TextVectorizer()

    def match(self, resume_text, jd_text, weight_similarity=0.7, weight_skills=0.3):
        """
        Analyzes the compatibility between a resume and a job description.
        
        Args:
            resume_text (str): Raw text of the resume.
            jd_text (str): Raw text of the job description.
            weight_similarity (float): Weight for content similarity score (0-1).
            weight_skills (float): Weight for skill match score (0-1).
            
        Returns:
            dict: Analysis results including scores, extracted skills, and missing skills.
        """
        # 1. Preprocessing
        clean_resume = clean_text(resume_text)
        clean_jd = clean_text(jd_text)
        
        # 2. Skill Extraction
        resume_skills = extract_skills(resume_text) # Extract from original text to preserve casing issues if any, though extractor handles case
        jd_skills = extract_skills(jd_text)
        
        # Calculate Skill Match Score
        if not jd_skills:
            skill_score = 1.0 if not resume_skills else 0.0 # Edge case: no skills in JD
            missing_skills = set()
        else:
            intersection = resume_skills.intersection(jd_skills)
            skill_score = len(intersection) / len(jd_skills)
            missing_skills = jd_skills - resume_skills
            
        # 3. Vectorization & Similarity
        # We fit on the pair to ensure vocabulary overlap is captured for this specific comparison
        # In a real system, you might fit on a large corpus of resumes/JDs.
        corpus = [clean_resume, clean_jd]
        tfidf_matrix = self.vectorizer.fit_transform(corpus)
        
        # tfidf_matrix[0] is resume, [1] is JD
        # Convert sparse matrix to dense array for our simple similarity function
        vec_resume = tfidf_matrix[0].toarray()
        vec_jd = tfidf_matrix[1].toarray()
        
        similarity_score = calculate_similarity(vec_resume, vec_jd)
        
        # 4. Final Weighted Score
        final_score = (similarity_score * weight_similarity) + (skill_score * weight_skills)
        
        return {
            "final_score": round(final_score, 4),
            "similarity_score": round(similarity_score, 4),
            "skill_match_score": round(skill_score, 4),
            "resume_skills": list(resume_skills),
            "jd_skills": list(jd_skills),
            "missing_skills": list(missing_skills),
            "common_skills": list(resume_skills.intersection(jd_skills))
        }
