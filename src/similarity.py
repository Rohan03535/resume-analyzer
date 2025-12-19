from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(vec1, vec2):
    """
    Computes cosine similarity between two vectors.
    Returns a float between 0 and 1.
    """
    # cosine_similarity returns a matrix, we want the single value
    return cosine_similarity(vec1, vec2)[0][0]
