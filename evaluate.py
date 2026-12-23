"""Score the prototype on the hand-written test set (never used for training)."""
from sklearn.metrics import classification_report, accuracy_score, f1_score
from crassist.classify import load, train, keyword_baseline
from crassist.extract import extract

train_rows, test = load("data/train_clauses.csv"), load("data/test_clauses.csv")
y = [r["label"] for r in test]
base = [keyword_baseline(r["text"]) for r in test]
model = train(train_rows)
pred = list(model.predict([r["text"] for r in test]))

print(f"Test clauses: {len(test)} (hand-written, different wording from training)")
print(f"Keyword baseline: accuracy {accuracy_score(y, base):.2f}, macro F1 {f1_score(y, base, average='macro'):.2f}")
print(f"TF-IDF + LogReg:  accuracy {accuracy_score(y, pred):.2f}, macro F1 {f1_score(y, pred, average='macro'):.2f}")
print(classification_report(y, pred, zero_division=0))
print("Misclassified:")
for r, p in zip(test, pred):
    if p != r["label"]:
        print(f"  true={r['label']:<15} pred={p:<15} {r['text'][:70]}")

ok = tot = 0
print("\nField extraction (using the true clause label):")
for r in test:
    if not r["field"]:
        continue
    key, want = r["field"].split("=")
    got = extract(r["label"], r["text"]).get(key)
    tot += 1; ok += str(got) == want
    if str(got) != want:
        print(f"  MISS {key}: want {want}, got {got} | {r['text'][:60]}")
print(f"Field extraction accuracy: {ok}/{tot}")
