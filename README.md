# API интерактивной нарративной системы «Тринадцатый»

REST API на базе **FastAPI** и **SQLModel** для работы с базой данных альтер-личностей и игровых предметов (`thirteenth_db.db`).

## Структура проекта
- `models.py` — ORM-модели таблиц `Alter` и `Item` (SQLModel).
- `requests.py` — инициализация БД SQLite, заполнение тестовыми данными и функции выборки.
- `main.py` — веб-приложение FastAPI с REST-эндпоинтами.
- `thirteenth_db.db` — файл базы данных SQLite 3.
- `requirements.txt` — список необходимых библиотек.

## Установка и запуск
1. Установите зависимости:
   ```bash
   pip install -r requirements.txt