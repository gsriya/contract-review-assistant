import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
os.chdir(os.path.dirname(os.path.dirname(__file__)))
from crassist.classify import load, train, split_clauses, keyword_baseline
from crassist.extract import period_days, liability_cap, governing_law, renew_months
from crassist.playbook import check
from crassist.review import review

def test_extract_periods():
    assert period_days("on 14 days' notice") == 14
    assert period_days("one month's notice") == 30
    assert period_days("two weeks' notice") == 14
    assert renew_months("rolls over annually") == 12

def test_extract_cap_and_law():
    assert liability_cap("capped at £2,000,000") == "2000000"
    assert liability_cap("liability shall be unlimited") == "unlimited"
    assert governing_law("English law applies") == "England"

def test_playbook_flags():
    found = [("liability_cap", "x", {"cap": "unlimited"}), ("termination", "x", {"notice_days": 7})]
    flags = check(found)
    assert ("RED", "Unlimited liability") in flags
    assert any("Short termination" in m for _, m in flags)
    assert any("Missing clause: confidentiality" in m for _, m in flags)

def test_split():
    assert len(split_clauses("1. First clause here is long.\n2. Second clause here is long.")) == 2

def test_model_beats_baseline():
    model = train(load("data/train_clauses.csv"))
    test = load("data/test_clauses.csv")
    acc = sum(p == r["label"] for p, r in zip(model.predict([r["text"] for r in test]), test)) / len(test)
    base = sum(keyword_baseline(r["text"]) == r["label"] for r in test) / len(test)
    assert acc > base + 0.3

def test_clean_contract_has_no_flags():
    model = train(load("data/train_clauses.csv"))
    _, _, flags = review(open("examples/consultancy_agreement.txt").read(), model)
    assert flags == []
