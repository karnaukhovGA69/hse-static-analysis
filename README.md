# Домашнее задание 6. Статический анализ и CI

Учебный Python-клиент для работы со счетами. В проект входят тесты с моками и два системных теста с Java-сервером из исходного архива.

## Локальный запуск

Понадобятся Python 3.12 и Java 17 или новее. Из корня проекта установите зависимости и запустите проверки.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-analysis.txt
python scripts/run_static_analysis.py
```

Скрипт записывает результаты в `static-analysis-report.md`. В GitHub Actions этот же файл доступен в артефакте `static-analysis-report` на странице запуска. Сводка проверок появляется на вкладке Summary.

Разбор ошибок и вывод инструментов до исправлений собраны в [аналитическом отчёте](REPORT.md).
