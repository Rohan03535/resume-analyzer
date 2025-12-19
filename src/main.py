from matcher import ResumeMatcher
from pdf_loader import extract_text_from_pdf
import os
import json

def load_text(input_data):
    """
    Helper to return text from a string or a PDF file path.
    """
    if input_data.strip().endswith('.pdf') and os.path.exists(input_data):
        print(f"... Loading PDF from {input_data} ...")
        return extract_text_from_pdf(input_data)
    return input_data

def main():
    print("--- Resume Analyzer & Job Matching System ---")
    
    # Updated Test Case: Candidate A
    resume_text = """
    Name: Candidate G

    Education:
    B.Des in Interaction Design

    Skills:
    HTML, CSS, JavaScript, Figma, UI/UX Design, Adobe XD

    Experience:
    Designed user interfaces for web and mobile applications.
    Created wireframes, prototypes, and design systems.
    Collaborated with developers to improve user experience.

    Projects:
    Redesigned an e-commerce website to improve usability.
    Built interactive prototypes using Figma.

    Tools:
    Figma, Adobe XD, Sketch

    """
    
    # JD Tailored to Match Candidate A (to verify system CAN score high)
    # The user expects a match for: Python, Java, Data Structures, REST APIs, MongoDB, SQL, Git.
    # So we ensure the JD asks for these.
    jd_text = """
    Job Title: Backend Software Engineer

    We are hiring a Backend Software Engineer to design and maintain scalable server-side systems.

    Responsibilities:
    - Develop backend services using Java and Spring Boot
    - Design RESTful APIs and microservices
    - Work with relational databases such as MySQL or PostgreSQL
    - Apply data structures and algorithms to solve backend problems
    - Implement authentication and authorization
    - Collaborate with frontend and DevOps teams

    Required Skills:
    - Java
    - Spring Boot
    - REST APIs
    - SQL (MySQL / PostgreSQL)
    - Data Structures and Algorithms
    - Backend system design
    - Git

    Preferred Skills:
    - Docker
    - Kubernetes
    - AWS

    """
    
    print("\n[INPUT RESUME]:")
    print(resume_text.strip())
    print("\n[INPUT JOB DESCRIPTION]:")
    print(jd_text.strip())
    
    # Initialize Matcher
    matcher = ResumeMatcher()
    
    # Process Inputs (Handles raw text or PDF paths)
    resume_content = load_text(resume_text)
    jd_content = load_text(jd_text)
    
    # Run Analysis
    print("\n--- Running Analysis ---")
    results = matcher.match(resume_content, jd_content)
    
    # Display Results
    print("\n[ANALYSIS RESULTS]")
    print(f"Final Match Score: {results['final_score'] * 100:.2f}%")
    print(f"  > Content Similarity: {results['similarity_score'] * 100:.2f}%")
    print(f"  > Skill Match: {results['skill_match_score'] * 100:.2f}%")
    
    print("\n[SKILL GAP ANALYSIS]")
    print(f"JD Skills Required: {', '.join(results['jd_skills'])}")
    print(f"Resume Skills Found: {', '.join(results['resume_skills'])}")
    print(f"Common Skills: {', '.join(results['common_skills'])}")
    
    if results['missing_skills']:
        print(f"MISSING SKILLS: {', '.join(results['missing_skills'])}")
    else:
        print("NO MISSING SKILLS - Great Match!")
        
    print("\n" + "="*30)

if __name__ == "__main__":
    main()
