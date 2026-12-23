# Contract Review Assistant

A small AI prototype for a **corporate Legal team**: it reads a supplier or customer contract, finds the key clauses, pulls out the terms that matter and flags risks against the team's own playbook, so a lawyer starts the review from a one-page summary instead of a blank page.

> All contracts and clauses in this repo are **synthetic**, written for this project. No real contracts were used. This is a prototype to support a first review, not legal advice.

## The business problem
Legal teams in large companies review many similar contracts (software subscriptions, consultancy, data processing). Much of the first pass is the same every time: where is the termination clause, how much notice, does it auto-renew, is liability capped, which law applies, how long are payment terms, is personal data protected? This prototype automates that first pass and makes it consistent.

## What it does
1. **Splits** a contract into clauses.
2. **Classifies** each clause into 8 types (termination, auto-renewal, liability cap, governing law, data protection, payment terms, confidentiality, other) with TF-IDF (word + character n-grams) and logistic regression.
3. **Extracts** key terms with rules: notice days, renewal months, liability cap, governing law, payment days (handles "one month", "two weeks", "ninety days", "£2,000,000").
4. **Checks a playbook** the Legal team controls (`crassist/playbook.py`): e.g. notice under 30 days → AMBER, unlimited liability → RED, missing confidentiality clause → RED, personal data leaving the UK with no safeguard → RED.
5. **Sends low-confidence clauses to a person** (confidence < 0.35) instead of guessing.
6. Writes a short **Markdown report** (see `docs/sample_report_supplier.md`).

```
pip install scikit-learn
python -m crassist.review examples/supplier_agreement.txt
python evaluate.py
python -m pytest -q tests     # 6 tests
```

## Evaluation
Training data: 204 clauses generated from templates (`data/make_train.py`). Test data: **28 clauses I wrote by hand** with different wording (`data/test_clauses.csv`), never used for training.

| Method | Accuracy | Macro F1 |
|---|---|---|
| Keyword rules (baseline) | 0.43 | 0.36 |
| TF-IDF + logistic regression | **0.89** | **0.90** |

Field extraction (notice days, renewal months, cap, law, payment days): **17 / 17** correct on the test clauses, given the right clause type.

Full output: `docs/evaluation_output.txt`.

**Errors the model still makes (3 of 28):**
- "interpreted under the law of the State of California" → predicted *other* (governing law phrased without "governed by").
- "protect the disclosing party's proprietary information" → *other* (confidentiality without the word "confidential").
- "named account manager" → *data protection* (false positive).

**What I tried and rejected:** in the sample supplier contract, the "initial term of 12 months" clause is wrongly tagged as auto-renewal. Adding two "initial term" examples to training fixed that, but test accuracy fell from 0.89 to 0.86 and the real renewal clause ("rolls over annually") was then missed completely instead of being sent to a human. A missed renewal is worse than a false alarm, so I kept the original model and list this as a known issue.

## Limitations
- Small, synthetic data; real contracts are longer, messier, and often PDFs with tables.
- 28 test clauses is too few for confident numbers; results should be re-measured on a set of real, anonymised clauses labelled by the Legal team.
- Clause splitting assumes numbered clauses or sentences.
- The playbook thresholds are examples; the Legal team must own them.

## Next steps (what I'd do in the internship)
1. Sit with the Legal team to agree the clause types and playbook rules that matter most.
2. Label 200–300 real clauses with them and re-run the same evaluation.
3. Compare against an LLM (zero-shot and with examples) on the same test set, including cost per contract and failure cases, and keep the cheaper method if it is as accurate.
4. Add PDF/Word input and a simple web page for non-technical users.
5. Track time saved per contract and how often reviewers change the flags.

See `docs/stakeholder_summary.md` for a one-page summary for non-technical readers.

Author: Sriya Gurrawar - github.com/gsriya
