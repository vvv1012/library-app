# Library API

REST API для управления библиотекой книг. Реализовано на FastAPI + PostgreSQL, развёрнуто в Docker.

## Стек

- Python 3.11 + FastAPI
- PostgreSQL 16
- Docker + Docker Compose

## Структура проекта

library-app/

├── app/

│   ├── Dockerfile

│   └── src/

│       ├── main.py

│       └── requirements.txt

├── db/

│   ├── Dockerfile

│   └── init.sql

├── .env

├── .gitignore

├── docker-compose.yml

└── README.md

## Запуск

1. Клонировать репозиторий
2. Создать файл `.env` по образцу `.env.example`
3. Выполнить команду:

```bash
docker compose up --build
```

4. API доступно по адресу: `http://localhost:8000`
5. Документация: `http://localhost:8000/docs`

## Эндпоинты

| Метод | URL | Описание |
|---|---|---|
| GET | /books | Получить список всех книг |
| POST | /books | Добавить книгу |
| PUT | /books/{id} | Обновить книгу |
| DELETE | /books/{id} | Удалить книгу |

## Пример запроса

```json
POST /books
{
  "title": "Мастер и Маргарита",
  "author": "Булгаков",
  "year": 1967
}
```

## Архитектура

- Два контейнера в изолированной Docker-сети `library-network`
- База данных не имеет проброса портов наружу
- Данные БД сохраняются через volume `db_data`
- Конфигурация и пароли передаются через переменные окружения