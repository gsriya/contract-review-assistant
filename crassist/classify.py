"""Clause classifier: TF-IDF (words + character n-grams) + logistic regression."""
import csv, os, re, runpy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline, make_union

KEYWORDS = {  # simple baseline a team might start with
    "termination": ["terminate", "termination"],
    "auto_renewal": ["renew", "renewal"],
    "liability_cap": ["liability"],
    "governing_law": ["governed by", "jurisdiction"],
    "data_protection": ["personal data", "gdpr"],
    "payment_terms": ["invoice", "payment"],
    "confidentiality": ["confidential"],
}

def load(path):
    if path.endswith("train_clauses.csv") and not os.path.exists(path):
        runpy.run_path("data/make_train.py")  # training data is generated, not stored
    with open(path) as f:
        return list(csv.DictReader(f))

def keyword_baseline(text):
    t = text.lower()
    for lab, words in KEYWORDS.items():
        if any(w in t for w in words):
            return lab
    return "other"

def train(rows):
    model = make_pipeline(
        make_union(TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True),
                   TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True)),
        LogisticRegression(max_iter=2000, C=10))
    model.fit([r["text"] for r in rows], [r["label"] for r in rows])
    return model

def split_clauses(contract_text):
    """Split a contract into clauses: numbered lines or sentences."""
    parts = re.split(r"(?:\n\s*\d+(?:\.\d+)*[.)]?\s+)|(?<=[.;])\s+(?=[A-Z])", "\n" + contract_text)
    return [p.strip() for p in parts if len(p.strip()) > 15]
