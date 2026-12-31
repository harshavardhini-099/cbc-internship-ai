# day-09/meaning_search.py  
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import make_union
from sklearn.metrics.pairwise import cosine_similarity

faq = pd.read_csv("data/faq.csv")
docs = faq["question"].tolist()

# whole words + character pieces (3 to 5 letters), so "fee" also matches "fees"
vec = make_union(
        TfidfVectorizer(stop_words="english", sublinear_tf=True),                      # whole words
        TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True))    # word pieces: fee ~ fees
E = vec.fit_transform(docs)
print("Each FAQ is now a vector of", E.shape[1], "numbers")

for q in ["how do I pay the fee?", "when are the exams", "I lost my portal password"]:
    scores = cosine_similarity(vec.transform([q]), E)[0]
    best = scores.argmax()
    print(f"\nQ: {q}\n   best match ({scores[best]:.2f}): {faq.question[best]}\n   -> {faq.answer[best]}")

