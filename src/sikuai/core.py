"""司会核心算子：账实审计。铭文：会稽账实，毫厘不欺。"""
from __future__ import annotations
from typing import Any, Dict


def audit(ledger: Dict[str, float], reality: Dict[str, float]) -> Dict[str, Any]:
    """逐条核对账面与实际。差异（含方向）全部呈报，不抹平。"""
    keys = sorted(set(ledger) | set(reality))
    mismatches = {}
    for k in keys:
        book, real = ledger.get(k, 0.0), reality.get(k, 0.0)
        if abs(book - real) > 1e-9:
            mismatches[k] = {"book": book, "real": real, "diff": round(real - book, 9)}
    return {"matched": len(keys) - len(mismatches), "mismatches": mismatches,
            "clean": not mismatches}

DISPATCH = {"audit": audit}
TOOLS_META = {"audit": {"desc": "司会账实核对", "schema": {"type": "object", "properties": {"ledger": {"type": "object"}, "reality": {"type": "object"}}, "required": ["ledger", "reality"]}}}
