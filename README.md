# share-service

Веб-часть сервиса музыкальных мультиссылок: отдаёт страницу по UUID и проксирует
запросы к API, чтобы ссылку можно было отправить тем, у кого нет Telegram.

- `GET /share/<uuid>` - страница с обложкой, названием и кнопками на площадки;
- `GET /search` - форма: вставить ссылку или название трека и получить мультиссылку;
- `POST /api/create_link` - прокси к music-api (`/search/front` и `/search/front/query`),
  возвращает мультиссылку, название и обложку, ошибки внешнего API отдаются как 502/504.

## Стек

Python 3.9, Flask, Jinja-шаблоны, Bootstrap, requests.

## Структура

```
main.py           маршруты и прокси-эндпоинт
templates/        index, links, search, search_ru, error
utils/settings.py адрес API из окружения
utils/db.py       клиент к music-api (получение ссылки по id)
```

## Запуск

```bash
cp .env.example .env
pip install -r requirements.txt
python main.py           # http://localhost:5000
```

В общем стеке поднимается как сервис `share-service` из docker-compose в репозитории music-api.

## Переменные окружения

| Переменная | Что это |
|---|---|
| `IS_PROD` | в проде адрес API берётся как http://music-api:8000 |
| `API_URL` | базовый адрес music-api |
| `API_ACCESS_TOKEN` | токен для запросов в API |

## Связанные репозитории

- [music-api](https://github.com/1000MilesAway/music-api) - бэкенд
- [music-tg-bot](https://github.com/1000MilesAway/music-tg-bot) - Telegram-бот
