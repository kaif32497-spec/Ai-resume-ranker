# filepath: c:\Users\feezu\OneDrive\Desktop\AI resume ranker\run_utils.py
from utils import compute_similarity

jd_text = "Looking for a data scientist with Python experience."
resume_text = "Experienced Python developer and data scientist."

similarity = compute_similarity(jd_text, resume_text)
print("Similarity score:", similarity)