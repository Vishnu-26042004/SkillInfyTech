# resume_shortlisting.py
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

# === 1. Folder path where your resumes are stored ===
RESUME_DIR = r"C:\Users\user\Desktop\ALL INTERNSHIPS (IMP)\14) SkillinfyTech (26th September-21st November)\ANSWERS\resumes"

# === 2. Load all .txt resumes from the folder ===
resumes = {}
for filename in os.listdir(RESUME_DIR):
    if filename.endswith(".txt"):
        path = os.path.join(RESUME_DIR, filename)
        with open(path, "r", encoding="utf-8") as f:
            resumes[filename] = f.read()

if not resumes:
    print("⚠️ No .txt files found in the specified folder!")
    exit()

print(f"Loaded {len(resumes)} resumes from folder ✅")

# === 3. Define the job description ===
job_description = """
We are looking for a Python Developer skilled in Machine Learning, Data Science, and Flask frameworks.
"""

# === 4. Compute TF-IDF similarity ===
docs = [job_description] + list(resumes.values())

vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(docs)
similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

# === 5. Rank resumes ===
ranked = sorted(zip(resumes.keys(), similarity_scores), key=lambda x: x[1], reverse=True)

# === 6. Save and display results ===
df = pd.DataFrame(ranked, columns=["Resume File", "Match Score"])
print("\n🔍 Resume Shortlisting Results:\n")
print(df)

output_path = os.path.join(os.path.dirname(__file__), "shortlisted_candidates.csv")
df.to_csv(output_path, index=False)
print(f"\nResults saved to: {output_path}")