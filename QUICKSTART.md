# Быстрый старт

## Запуск

```bash
docker-compose up -d
```

## Тестовые данные

```bash
docker exec -i order_db psql -U postgres -d order_db < database/test_data.sql
```

## API

http://localhost:8000/docs

```bash
curl -X POST "http://localhost:8000/orders/1/items" \
  -H "Content-Type: application/json" \
  -d '{"nomenclature_id": 1, "quantity": 2}'
```

## SQL запросы

```bash
docker exec -it order_db psql -U postgres -d order_db
```

```sql
SELECT c.name, COALESCE(SUM(oi.quantity * oi.price), 0) AS total
FROM clients c
LEFT JOIN orders o ON c.id = o.client_id
LEFT JOIN order_items oi ON o.id = oi.order_id
GROUP BY c.id, c.name;

SELECT parent.id, parent.name, COUNT(child.id) AS children_count
FROM categories parent
LEFT JOIN categories child ON child.parent_id = parent.id
GROUP BY parent.id, parent.name;

SELECT * FROM top_5_products_last_month;
```
