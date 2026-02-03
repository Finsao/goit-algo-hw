# goit-algo-hw-06

Домашнє завдання №6 — База даних студентів/груп/викладачів/предметів/оцінок + Faker.

## Що всередині
- `schema.sql` — створення таблиць
- `seed.py` — наповнення БД випадковими даними (Faker)
- `requirements.txt` — залежності для seed
- `queries/query_1.sql` ... `queries/query_12.sql` — запити (10 основних + 2 додаткових)

## База даних
За замовчуванням `seed.py` створює SQLite файл `university.db` у цій же папці.
Запити написані так, щоб працювали в SQLite (і максимально близько до стандартного SQL).

## Як запустити
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python seed.py
```

Після цього:
- у каталозі з’явиться `university.db`
- можна виконувати SQL з `queries/` у будь-якому SQL-клієнті для SQLite
  або через Python `cursor.execute(open("queries/query_1.sql").read())`

## Параметри у запитах
У файлах запитів використані плейсхолдери у стилі:
- `:subject_id`
- `:teacher_id`
- `:group_id`
- `:student_id`

У SQLite їх можна передавати як `cursor.execute(sql, {"subject_id": 1})`.
