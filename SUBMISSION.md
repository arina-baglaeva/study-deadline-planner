# Сдача итогового проекта

**Проект:** Study Deadline Planner — планировщик учебных задач с дедлайнами, приоритетами и дневным лимитом часов.

[Репозиторий](https://github.com/arina-baglaeva/study-deadline-planner) · [Инструкция по запуску](README.md) · [Декларация моделей ИИ](AI_MODELS.md)

В рамках практики реализованы программа на Python, тесты и два workflow GitHub Actions. Программа читает CSV и создаёт отчёт с планом по дням, просроченными задачами и часами, которые не удалось разместить до срока.

## Quality CI

- [Конфигурация workflow](.github/workflows/01-quality.yml)
- [Успешный запуск № 2 на коммите `441923e`](https://github.com/arina-baglaeva/study-deadline-planner/actions/runs/47668626066)
- [Последние запуски Quality CI](https://github.com/arina-baglaeva/study-deadline-planner/actions/workflows/01-quality.yml)

В задании **Анализ кода и тесты планировщика** видны два шага проверки. Ruff выполняет статический анализ, а четыре unit-теста проверяют приоритет при одинаковом дедлайне, разбиение задачи по дням, обработку просрочки и отклонение нулевого дневного лимита. Первый и второй запуски Quality CI завершились успешно.

## Project CI

- [Конфигурация workflow](.github/workflows/02-project.yml)
- [Успешный запуск № 1 и сформированный отчёт](https://github.com/arina-baglaeva/study-deadline-planner/actions/runs/47668626005)
- [Скачать ZIP с отчётом](https://github.com/arina-baglaeva/study-deadline-planner/actions/runs/47668626005/artifacts/15995717767)

Workflow запускает `planner.py` на `data/tasks.csv` с датой начала 7 декабря 2026 года и лимитом 3 часа в день. Полученный отчёт виден на странице запуска. В разделе **Artifacts** находится ZIP `study-plan` с файлом `study-plan.md`. Для скачивания нужно войти в GitHub. ZIP хранится 30 дней.

## Проверка версии с полной документацией

- [Коммит `d686591`](https://github.com/arina-baglaeva/study-deadline-planner/commit/d68659105f683a45d6e82544ba76de312060d3d3)
- [Quality CI № 5 — Ruff и четыре теста прошли](https://github.com/arina-baglaeva/study-deadline-planner/actions/runs/47669225000)
- [Project CI № 4 — готовый отчёт на странице запуска](https://github.com/arina-baglaeva/study-deadline-planner/actions/runs/47669224950)
- [Скачать ZIP с отчётом этого запуска](https://github.com/arina-baglaeva/study-deadline-planner/actions/runs/47669224950/artifacts/15996135590)

В журналах есть предупреждения о том, что `actions/setup-python@v5` и `actions/upload-artifact@v4` рассчитаны на Node.js 20. GitHub запустил эти действия на Node.js 24. Установка Python, статический анализ, четыре теста, генерация и загрузка отчёта завершились успешно. Все проверки включены.
