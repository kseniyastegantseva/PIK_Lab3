# Лабораторная работа № 3–4

Функциональные возможности языка Python.

В каталоге `lab_python_fp` находятся семь задач из методички. Для запуска из корня проекта используйте:

```text
python -m lab_python_fp.field
python -m lab_python_fp.gen_random
python -m lab_python_fp.unique
python -m lab_python_fp.sort
python -m lab_python_fp.print_result
python -m lab_python_fp.cm_timer
python -m lab_python_fp.process_data
```

Задача 7 читает `data_light.json` из корня проекта. Можно передать путь к другому JSON-файлу:

```text
python -m lab_python_fp.process_data путь/к/файлу.json
```

В `process_data.py` данные проходят цепочку из четырёх функций: уникальные названия профессий сортируются, отбираются названия программистов, добавляется опыт Python и назначается случайная зарплата от 100 000 до 200 000 рублей.
