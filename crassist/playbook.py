"""Legal team playbook: turn extracted terms into RED/AMBER flags.
Thresholds are example settings a Legal team would set, not legal advice."""
PLAYBOOK = {
    "min_notice_days": 30,
    "max_pay_days": 60,
    "preferred_laws": {"England", "Wales"},
    "required_clauses": {"data_protection", "confidentiality", "liability_cap", "governing_law"},
}

def check(found, rules=PLAYBOOK):
    """found: list of (label, text, fields). Returns list of (level, message)."""
    flags, labels = [], {l for l, _, _ in found}
    for label, text, f in found:
        if label == "termination" and f.get("notice_days") and f["notice_days"] < rules["min_notice_days"]:
            flags.append(("AMBER", f"Short termination notice ({f['notice_days']} days): {text[:80]}"))
        if label == "auto_renewal":
            flags.append(("AMBER", f"Auto-renews every {f.get('renew_months') or '?'} months - add to renewals calendar"))
        if label == "liability_cap" and f.get("cap") == "unlimited":
            flags.append(("RED", "Unlimited liability"))
        if label == "governing_law" and f.get("law") and f["law"] not in rules["preferred_laws"]:
            flags.append(("AMBER", f"Non-preferred governing law: {f['law']}"))
        if label == "payment_terms" and f.get("pay_days") and f["pay_days"] > rules["max_pay_days"]:
            flags.append(("AMBER", f"Long payment terms ({f['pay_days']} days)"))
        if label == "data_protection" and any(w in text.lower() for w in ["united states", "outside the uk", "transferred"]) \
                and "consent" not in text.lower():
            flags.append(("RED", "Personal data may leave the UK without a stated safeguard"))
    for need in sorted(rules["required_clauses"] - labels):
        flags.append(("RED", f"Missing clause: {need.replace('_', ' ')}"))
    return flags
