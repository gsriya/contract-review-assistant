"""Builds the TRAINING clauses from templates (synthetic, written for this project).
The TEST set (data/test_clauses.csv) is hand-written separately so the model is not
scored on sentences that share templates with training."""
import csv, random

random.seed(0)
T = {
 "termination": [
  "Either party may terminate this Agreement by giving {n} days' written notice to the other party.",
  "The Customer may end this Agreement at any time on {n} days' notice in writing.",
  "This Agreement may be terminated immediately if the other party commits a material breach which is not remedied within {n} days.",
  "{p} shall be entitled to terminate the services upon not less than {n} days' prior written notice.",
 ],
 "auto_renewal": [
  "This Agreement shall automatically renew for successive periods of {m} months unless either party gives notice of non-renewal.",
  "Upon expiry of the Initial Term, the subscription will renew automatically for a further {m} months.",
  "The term shall be extended automatically by {m} months at the end of each renewal period.",
  "Unless cancelled at least {n} days before the renewal date, the Order Form renews for another {m} months.",
 ],
 "liability_cap": [
  "{p}'s total aggregate liability under this Agreement shall not exceed {amt}.",
  "In no event shall either party's liability exceed the fees paid in the {m} months preceding the claim.",
  "The maximum liability of the Supplier for all claims is limited to {amt}.",
  "Liability for any loss arising under this contract is capped at {amt} in aggregate.",
 ],
 "governing_law": [
  "This Agreement shall be governed by and construed in accordance with the laws of {law}.",
  "The courts of {law} shall have exclusive jurisdiction over any dispute arising from this Agreement.",
  "Any claim shall be subject to the laws of {law}.",
  "This contract and any non-contractual obligations are governed by {law} law.",
 ],
 "data_protection": [
  "{p} shall process Personal Data only on the documented instructions of the Customer in line with the UK GDPR.",
  "Each party shall comply with all applicable Data Protection Legislation.",
  "The Supplier shall notify the Customer without undue delay after becoming aware of a Personal Data Breach.",
  "Personal data shall not be transferred outside the UK without the prior written consent of the Customer.",
 ],
 "payment_terms": [
  "The Customer shall pay each valid invoice within {n} days of the date of the invoice.",
  "Fees are payable {n} days from receipt of invoice.",
  "Invoices shall be settled within {n} days, and late payments shall accrue interest at {r}% per annum.",
  "{p} will invoice monthly in arrears and payment is due within {n} days.",
 ],
 "confidentiality": [
  "Each party shall keep the other party's Confidential Information secret and shall not disclose it to any third party.",
  "The Recipient shall use Confidential Information solely for the purposes of this Agreement.",
  "The obligations of confidentiality shall survive termination for a period of {y} years.",
  "{p} shall not disclose any confidential information except to employees who need to know it.",
 ],
 "other": [
  "This Agreement constitutes the entire agreement between the parties.",
  "Headings are for convenience only and do not affect interpretation.",
  "No variation of this Agreement shall be effective unless it is in writing and signed by both parties.",
  "{p} shall deliver the services with reasonable skill and care.",
  "Neither party shall be liable for delay caused by events beyond its reasonable control.",
  "Notices shall be sent to the addresses set out at the start of this Agreement.",
 ],
}
fill = lambda s: s.format(n=random.choice([7, 14, 30, 45, 60, 90]), m=random.choice([6, 12, 24, 36]),
    p=random.choice(["The Supplier", "The Customer", "Vendor", "The Licensor"]),
    amt=random.choice(["£100,000", "£1,000,000", "£250,000", "the total fees paid", "$500,000"]),
    law=random.choice(["England and Wales", "Scotland", "New York", "Delaware", "Ireland", "Singapore"]),
    r=random.choice([4, 8]), y=random.choice([2, 3, 5]))
rows = [(fill(t), lab) for lab, ts in T.items() for t in ts for _ in range(6)]
with open("data/train_clauses.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["text", "label"]); w.writerows(rows)
print(len(rows), "training clauses")
