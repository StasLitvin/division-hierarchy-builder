# division_hierarchy — построение дерева подразделений

Небольшая утилита: читает выгрузку подразделений из Excel и строит иерархическое дерево (родитель → дети) на основе полей `DivisionId` и `HigherDivisionId`.

## Файлы проекта

- `быстро.py` — скрипт: загрузка Excel (pandas), очистка, построение словаря «ID → название» и связей «родитель → дети», поиск корневых узлов и сборка дерева.
- `Microsoft Excel Worksheet.xlsx` — исходная таблица подразделений.
- `division_hierarchy.xlsx` — таблица иерархии (вход/результат).

## Технологии

pandas, numpy, openpyxl.

## Запуск

```bash
pip install pandas numpy openpyxl
python быстро.py
```

## Замечания

- Имя `быстро.py` — рабочее; для git стоит переименовать в осмысленное, например `build_division_tree.py`.
- Путь к Excel задан в коде переменной `file_path` — при необходимости поправьте.


## Зависимости

Зависимости проекта вынесены в `requirements.txt`. Установка:

```bash
pip install -r requirements.txt
```
