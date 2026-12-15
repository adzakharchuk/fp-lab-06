# Лабораторна робота 6. Замикання та декоратори (варіант 5 — Обмеження частоти викликів)

## Запуск
```
pip install -r requirements.txt
python -m pytest -q
python -m lab06.main
python -m black --check .
python -m ruff check .
python -m mypy lab06
```

## Що перевіряється
Замикання зі станом (`make_counter`, `nonlocal`), параметризовані декоратори
`timed` і `rate_limit` (з `functools.wraps`, `ParamSpec`/`TypeVar`) та їх
композиція. `clock` і `logger` ін'єктуються, тому тести не використовують
реальний час чи `sleep`.
