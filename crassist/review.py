"""Review a contract: python -m crassist.review examples/supplier_agreement.txt"""
import sys
from .classify import load, train, split_clauses
from .extract import extract
from .playbook import check

MIN_CONF = 0.35  # below this, send the clause to a person instead of guessing

def review(text, model):
    found, unsure = [], []
    for clause in split_clauses(text):
        probs = model.predict_proba([clause])[0]
        label, conf = model.classes_[probs.argmax()], probs.max()
        if conf < MIN_CONF:
            unsure.append((clause, label, conf))
            continue
        if label != "other":
            found.append((label, clause, extract(label, clause)))
    return found, unsure, check(found)

def report(name, found, unsure, flags):
    out = [f"# Contract review: {name}", "", "## Flags"]
    out += [f"- **{lvl}** {msg}" for lvl, msg in sorted(flags)] or ["- None"]
    out += ["", "## Key terms found"]
    out += [f"- {lab}: {f if f else ''} - \"{txt[:90]}\"" for lab, txt, f in found]
    if unsure:
        out += ["", "## Needs a human look (low confidence)"]
        out += [f"- ({lab}? {c:.2f}) {cl[:90]}" for cl, lab, c in unsure]
    out += ["", "_Draft produced by a prototype to speed up first review. A lawyer makes the final call._"]
    return "\n".join(out)

if __name__ == "__main__":
    model = train(load("data/train_clauses.csv"))
    for path in sys.argv[1:]:
        print(report(path, *review(open(path).read(), model)), "\n")
