# Contract Review Assistant - one-page summary

**Problem:** The first read of a routine contract (find the notice period, renewal, liability cap, governing law, payment terms, data protection) is repetitive and easy to get slightly different each time.

**What the prototype does:** It reads a contract, lists those key terms, and marks risks as RED or AMBER using rules the Legal team sets. Anything it is unsure about is passed to a person.

**How well it works (test of 28 hand-written clauses):**
- Finds the right clause type 89% of the time, vs 43% for simple keyword search.
- Pulls out the numbers (days, months, caps, law) correctly 17 out of 17 times.

**What it does not do:** It does not give legal advice or approve contracts. It was built and tested on made-up contracts only.

**Recommendation:** Test it on 200–300 real, anonymised clauses with the Legal team before any wider use, and measure time saved per contract.
