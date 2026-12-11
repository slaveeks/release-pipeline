# API самовывоза

Метод `GET /stores/{store_id}/pickup` сообщает, доступен ли самовывоз. В учебном наборе есть магазины 101 и 205.

## Запуск

```sh
docker compose up -d --build
```

Для проверки откройте [интерактивное описание API](http://127.0.0.1:18082/docs).

## Как проверить самовывоз для магазина 101

```sh
curl -fsS -w '\n' http://127.0.0.1:18082/stores/101/pickup
```

Ответ:

```json
{"pickup_available": true}
```

## Остановка

```sh
docker compose down
```
