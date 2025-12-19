import re

# Predefined skill set (expandable)
SKILLS_DB = {
    # Languages
    "python", "java", "c++", "c#", "javascript", "typescript", "html", "css", "sql", "noql", "go", "rust", "swift", "kotlin", "php", "ruby", "perl",
    
    # Frameworks & Libraries
    "react", "angular", "vue", "django", "flask", "fastapi", "spring", "spring boot", "node.js", "express", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "keras", "opencv", "nltk", "spacy",
    
    # Databases
    "mysql", "postgresql", "mongodb", "redis", "cassandra", "firebase", "sqlite", "oracle",
    
    # Tools & DevOps
    "git", "docker", "kubernetes", "jenkins", "aws", "azure", "gcp", "linux", "bash", "jira", "maven", "gradle",
    
    # Concepts
    "machine learning", "deep learning", "nlp", "computer vision", "data science", "data cleaning", "rest api", "graphql", "agile", "scrum", "oop", "system design", "data structures", "algorithms"
}

def extract_skills(text):
    """
    Extracts skills from the text based on the predefined SKILLS_DB.
    Returns a set of found skills.
    
    Note: Simple substring matching or whole word matching.
    Here we use a regex word boundary match to avoid partial matches (e.g., 'java' in 'javascript' - though javascript is in the list, 'go' in 'good' etc).
    """
    found_skills = set()
    text_lower = text.lower()
    
    for skill in SKILLS_DB:
        # Create a regex pattern to match the skill as a whole word
        # escape special regex chars in skill name if any (like c++)
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.add(skill)
            
    return found_skills
