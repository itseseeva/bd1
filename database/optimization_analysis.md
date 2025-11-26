# 2.3.2. Анализ оптимизации

## Проблемы производительности

1. Рекурсивный CTE для категорий выполняется для каждой записи
2. Отсутствие индексов на дату заказа
3. View вычисляется каждый раз заново
4. Нет партиционирования при росте данных

## Решения

### 1. Индексы

```sql
CREATE INDEX idx_orders_date_status ON orders(order_date, status);
CREATE INDEX idx_order_items_date_quantity ON order_items(order_id, nomenclature_id, quantity);
CREATE INDEX idx_nomenclature_category_name ON nomenclature(category_id, name);
```

### 2. Денормализация категорий

```sql
ALTER TABLE nomenclature ADD COLUMN first_level_category_id INTEGER;
ALTER TABLE nomenclature ADD COLUMN first_level_category_name VARCHAR(255);
```

### 3. Materialized View

```sql
CREATE MATERIALIZED VIEW mv_top_products_monthly AS
SELECT 
    n.name AS product_name,
    COALESCE(n.first_level_category_name, 'Без категории') AS first_level_category,
    DATE_TRUNC('month', o.order_date) AS order_month,
    SUM(oi.quantity) AS total_sold_quantity
FROM order_items oi
INNER JOIN orders o ON oi.order_id = o.id
INNER JOIN nomenclature n ON oi.nomenclature_id = n.id
GROUP BY n.id, n.name, n.first_level_category_name, DATE_TRUNC('month', o.order_date);

CREATE UNIQUE INDEX idx_mv_top_products ON mv_top_products_monthly(product_name, order_month);
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_top_products_monthly;
```

### 4. Closure Table для категорий

```sql
CREATE TABLE category_closure (
    ancestor_id INTEGER REFERENCES categories(id),
    descendant_id INTEGER REFERENCES categories(id),
    depth INTEGER,
    PRIMARY KEY (ancestor_id, descendant_id)
);
CREATE INDEX idx_closure_ancestor ON category_closure(ancestor_id);
CREATE INDEX idx_closure_descendant ON category_closure(descendant_id);
```

### 5. Партиционирование

```sql
CREATE TABLE orders (
    id SERIAL,
    client_id INTEGER NOT NULL,
    order_date TIMESTAMP NOT NULL,
    status VARCHAR(50),
    PRIMARY KEY (id, order_date)
) PARTITION BY RANGE (order_date);
```

## Приоритеты

Высокий: индексы, денормализация, Materialized View
Средний: Closure Table, партиционирование
Низкий: архивация, шардирование

## Ожидаемый эффект

Materialized View: ускорение в 10-100 раз
Денормализация: ускорение в 5-10 раз
Индексы: улучшение в 2-5 раз
