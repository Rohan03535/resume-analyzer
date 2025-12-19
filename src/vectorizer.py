from sklearn.feature_extraction.text import TfidfVectorizer
import pickle
import os

class TextVectorizer:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=1000, use_idf=False)
        self.is_fitted = False

    def fit_transform(self, corpus):
        """
        Fits the vectorizer on the corpus and returns the vectors.
        corpus: List of strings.
        """
        self.is_fitted = True
        return self.vectorizer.fit_transform(corpus)

    def transform(self, corpus):
        """
        Transforms the corpus using the fitted vectorizer.
        """
        if not self.is_fitted:
            raise ValueError("Vectorizer is not fitted yet. Call fit_transform first.")
        return self.vectorizer.transform(corpus)
    
    def save(self, path="models/tfidf_vectorizer.pkl"):
        """Save the vectorizer object."""
        with open(path, 'wb') as f:
            pickle.dump(self.vectorizer, f)
            
    def load(self, path="models/tfidf_vectorizer.pkl"):
        """Load the vectorizer object."""
        if os.path.exists(path):
            with open(path, 'rb') as f:
                self.vectorizer = pickle.load(f)
            self.is_fitted = True
        else:
            print(f"Model file not found at {path}")
