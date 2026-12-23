"""Pull key terms out of a clause with regular expressions."""
import re

WORDNUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "ten": 10,
           "twelve": 12, "fourteen": 14, "thirty": 30, "forty-five": 45, "sixty": 60, "ninety": 90}
UNIT_DAYS = {"day": 1, "week": 7, "month": 30, "year": 365}
LAWS = ["England", "Wales", "Scotland", "Ireland", "New York", "Delaware", "California", "Singapore"]

def _num(s):
    s = s.lower().replace(",", "")
    return int(s) if s.isdigit() else WORDNUM.get(s)

def period_days(text):
    m = re.search(r"\b(\d+|[a-z-]+)\s*(?:\(\d+\)\s*)?(day|week|month|year)s?'?", text, re.I)
    if m and _num(m.group(1)):
        return _num(m.group(1)) * UNIT_DAYS[m.group(2).lower()]
    return None

def renew_months(text):
    t = text.lower()
    m = re.search(r"\b(\d+|[a-z-]+)[\s-]*months?", t)
    if m and _num(m.group(1)):
        return _num(m.group(1))
    if "annual" in t or "first year" in t or "each year" in t:
        return 12
    return None

def liability_cap(text):
    t = text.lower()
    if "unlimited" in t or "not limit" in t or "nothing in this agreement limits" in t:
        return "unlimited"
    m = re.search(r"[£$€]\s?([\d,]+)", text)
    if m:
        return m.group(1).replace(",", "")
    if "fees" in t or "amount you paid" in t or "paid us" in t:
        return "fees"
    return None

def governing_law(text):
    for law in LAWS:
        if law.lower() in text.lower():
            return law
    if re.search(r"\benglish\b", text, re.I):
        return "England"
    if re.search(r"\birish\b", text, re.I):
        return "Ireland"
    return None

def extract(label, text):
    if label in ("termination",):
        return {"notice_days": period_days(text)}
    if label == "payment_terms":
        return {"pay_days": period_days(text)}
    if label == "auto_renewal":
        return {"renew_months": renew_months(text)}
    if label == "liability_cap":
        return {"cap": liability_cap(text)}
    if label == "governing_law":
        return {"law": governing_law(text)}
    return {}
