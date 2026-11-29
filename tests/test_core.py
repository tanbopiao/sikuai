import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from sikuai.core import audit


def test_audit_reports_every_diff():
    r = audit({"a": 10.0, "b": 5.0}, {"a": 10.0, "b": 4.5, "c": 2.0})
    assert r["matched"] == 1 and not r["clean"]
    assert set(r["mismatches"]) == {"b", "c"}
    assert r["mismatches"]["b"]["diff"] == -0.5


def test_audit_clean_when_equal():
    assert audit({"x": 1.0}, {"x": 1.0})["clean"]
