# Resume Analyzer & Job Matching System

Developed an NLP-based resume analysis system that evaluates resume–job description compatibility using TF-IDF vectorization and cosine similarity, and provides skill gap insights through keyword extraction.

## 📌 Problem Statement
Recruiters receive hundreds of resumes for a single position. Manually filtering them is time-consuming and prone to bias. This system automates the first level of screening by quantifying the relevance of a resume to a job description.

## 🛠 Approach & Architecture
The system uses a hybrid approach combining **Content Similarity** and **Skill Matching**:

1.  **Text Preprocessing**: Lowercasing, stopword removal, lemmatization (NLTK).
2.  **Feature Extraction**: TF-IDF (Term Frequency-Inverse Document Frequency) to convert text into numerical vectors.
3.  **Skill Extraction**: Dictionary-based keyword matching to identify technical skills.
4.  **Similarity Computation**: Cosine similarity to measure the angle between the resume and JD vectors.
5.  **Scoring Logic**: Weighted average of Content Similarity (70%) and Skill Overlap (30%).

### Pipeline
`Resume (Text/PDF)` + `Job Description` -> `Preprocessing` -> `Feature Extraction` -> `Matching` -> `Score & Gap Analysis`

## 💻 Tech Stack
-   **Python 3.10+**
-   **NLP**: NLTK, Scikit-learn
-   **Vectorization**: TF-IDF
-   **Similarity**: Cosine Similarity

## 📂 Project Structure
```
resume-analyzer/
 ├── data/
 ├── src/
 │   ├── preprocess.py       # Cleaning text
 │   ├── skill_extractor.py  # Identifying skills
 │   ├── vectorizer.py       # TF-IDF logic
 │   ├── similarity.py       # Cosine similarity
 │   ├── matcher.py          # Main core logic
 │   └── main.py             # Driver script
 ├── models/                 # Saved models (optional)
 ├── requirements.txt
 └── README.md
```

## 🚀 How to Run

1.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Demo**
    ```bash
    python src/main.py
    ```

## 📊 Sample Output
```
[ANALYSIS RESULTS]
Final Match Score: 25.74%
  > Content Similarity: 19.63% (TF-IDF Cosine Similarity)
  > Skill Match: 40.00% (Intersection of skills)

[SKILL GAP ANALYSIS]
MISSING SKILLS: sql, machine learning, aws
```

## 🔮 Future Improvements
-   Add PDF parsing integration.
-   Use Word2Vec or BERT embeddings for semantic similarity.
-   Add a Web UI (Flask/Streamlit).
