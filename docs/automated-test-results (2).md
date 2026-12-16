# Результати автоматизованого тестування

**Курій Сергій · ІС-23-01 · Варіант 7 · II рівень (7–9 балів)**

Тема: Система обліку технічного обслуговування ліфтів.

Мета: перевірити класи, бізнес-логіку та обробку помилкових операцій за допомогою unittest.

## Перелік тестів

| ID | Назва | Очікуваний результат | Фактичний результат |
|---|---|---|---|
| AT-01 | test_create_elevator | Створено ліфт із заданими атрибутами та статусом «Доступний» | PASS |
| AT-02 | test_update_elevator | Адреса та модель змінені | PASS |
| AT-03 | test_duplicate_elevator | Повторний ID відхилено, кількість ліфтів не змінилася | PASS |
| AT-04 | test_invalid_transition | Завершення запланованих робіт без початку відхилено; статуси не змінено | PASS |

Усі чотири тести об’єднано в `tests/test_services.py`. Класи TestModels і TestServices розташовані в одному файлі. Окремий `test_models.py` не потрібен. Тести бізнес-логіки використовують окремі списки даних, які відновлюються після кожної перевірки. Застосовано принцип Arrange–Act–Assert.

## Запуск

У кореневій папці проєкту:

```bash
python -m unittest discover -s tests -v
```

Фактичний результат виконання в середовищі підготовки матеріалів (код після 15-го дня):

```text
test_create_elevator (test_services.TestModels.test_create_elevator) ... ok
test_update_elevator (test_services.TestModels.test_update_elevator) ... ok
test_duplicate_elevator (test_services.TestServices.test_duplicate_elevator) ... ok
test_invalid_transition (test_services.TestServices.test_invalid_transition) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

## Висновок

Виконано 4 тести: 4 успішні, 0 невдалих. Перевірено створення об'єкта, метод класу, бізнес-правило та помилкову операцію. Після копіювання файлів необхідно повторити запуск на ноутбуці та звірити результат.
