# Тести для OpenFrame BIM Workbench

Ця папка містить unit тести для OpenFrame BIM Workbench.

## Запуск тестів

### Запуск всіх тестів
```bash
python -m pytest tests/
```

або

```bash
python -m unittest discover tests/
```

### Запуск конкретного тесту
```bash
python -m pytest tests/test_wall.py
```

або

```bash
python tests/test_wall.py
```

## Структура тестів

- `test_wall.py` - тести для модуля стін
- `test_column.py` - тести для модуля колон
- `test_beam.py` - тести для модуля балок (TODO)
- `test_slab.py` - тести для модуля плит (TODO)
- `test_ifc.py` - тести для IFC імпорту/експорту (TODO)

## Вимоги

Для запуску тестів потрібно:
- FreeCAD (встановлений як Python модуль або доступний в PYTHONPATH)
- pytest (опціонально, але рекомендується)

## Примітки

Деякі тести можуть бути пропущені, якщо FreeCAD недоступний в середовищі тестування.
