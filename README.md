# 司会 · sikuai

> 铭文：会稽账实，毫厘不欺

## 逻辑本体

账实核对体：账本记的是「应然」，实物是「实然」；审计即逐条核对两者，差异无论大小一律呈报，不自行抹平。

## 架构

```
src/sikuai/
├── core.py    # audit 账实核对算子
├── cli.py
└── ...
tests/test_core.py
```

## 算子注册

- `sikuai.audit.v1`

## 用法

```
python -c "from sikuai.core import audit; audit(ledger, reality)"
```
