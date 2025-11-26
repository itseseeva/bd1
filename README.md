# Система управления заказами

Проект включает в себя:
1. Схему базы данных (PostgreSQL)
2. SQL запросы для отчетности
3. REST API сервис на FastAPI для управления заказами

## Структура проекта

```
.
├── app/                    # FastAPI приложение
│   ├── main.py            # Основной файл приложения
│   ├── database.py        # Настройка подключения к БД
│   ├── models.py          # SQLAlchemy модели
│   └── schemas.py         # Pydantic схемы
├── database/              # SQL файлы
│   ├── schema.sql         # Схема БД
│   ├── queries.sql        # SQL запросы
│   └── optimization_analysis.md  # Анализ оптимизации
├── Dockerfile             # Образ для API
├── docker-compose.yml     # Оркестрация сервисов
├── requirements.txt       # Python зависимости
└── README.md             # Документация
```

## Схема базы данных

### Сущности:

1. **categories** - Каталог номенклатуры (дерево категорий с неограниченной вложенностью)
2. **nomenclature** - Номенклатура товаров (наименование, количество, цена)
3. **clients** - Клиенты (наименование, адрес)
4. **orders** - Заказы покупателей
5. **order_items** - Позиции заказа (связь заказов и товаров)

### Особенности:

- Дерево категорий реализовано через `parent_id` (Adjacency List)
- Уникальное ограничение на пару (order_id, nomenclature_id) предотвращает дублирование товаров в заказе
- Цена товара сохраняется в заказе на момент создания позиции

## Запуск проекта

### Требования:

- Docker и Docker Compose
- Или Python 3.11+ и PostgreSQL 15+

### Запуск через Docker Compose:

```bash
# Запуск всех сервисов
docker-compose up -d

# Просмотр логов
docker-compose logs -f api

# Остановка
docker-compose down
```

### Запуск без Docker:

1. Установите PostgreSQL и создайте базу данных:
```sql
CREATE DATABASE order_db;
```

2. Выполните SQL скрипты:
```bash
psql -U postgres -d order_db -f database/schema.sql
psql -U postgres -d order_db -f database/queries.sql
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Настройте переменные окружения:
```bash
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/order_db
```

5. Запустите приложение:
```bash
uvicorn app.main:app --reload
```

## API Документация

После запуска сервиса документация доступна по адресам:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Эндпоинты API

### Добавление товара в заказ

**POST** `/orders/{order_id}/items`

**Параметры пути:**
- `order_id` (int) - ID заказа

**Тело запроса:**
```json
{
  "nomenclature_id": 1,
  "quantity": 5
}
```

**Ответ (успех):**
```json
{
  "success": true,
  "message": "Товар успешно добавлен в заказ",
  "order_item_id": 1,
  "order_id": 1,
  "nomenclature_id": 1,
  "total_quantity": 5,
  "price": "99.99"
}
```

**Ошибки:**
- `404` - Заказ или товар не найден
- `400` - Недостаточно товара на складе
- `500` - Внутренняя ошибка сервера

**Логика работы:**
- Если товар уже есть в заказе - увеличивается его количество
- Если товара нет в наличии - возвращается ошибка 400
- Цена товара сохраняется на момент добавления в заказ

## SQL Запросы

Все SQL запросы находятся в файле `database/queries.sql`:

1. **2.1** - Сумма товаров заказанных под каждого клиента
2. **2.2** - Количество дочерних элементов первого уровня для категорий
3. **2.3.1** - View "Топ-5 самых покупаемых товаров за последний месяц"

### Примеры использования:

```sql
-- Получение суммы заказов по клиентам
SELECT * FROM (
    -- запрос 2.1 из queries.sql
) AS client_totals;

-- Количество дочерних категорий
SELECT * FROM (
    -- запрос 2.2 из queries.sql
) AS category_children;

-- Топ-5 товаров за последний месяц
SELECT * FROM top_5_products_last_month;
```

## Оптимизация

Подробный анализ оптимизации запросов и схемы БД находится в файле `database/optimization_analysis.md`.

Основные рекомендации:
- Использование Materialized View для отчетов
- Денормализация категорий первого уровня
- Партиционирование таблиц по дате
- Closure Table для категорий
- Правильные индексы

## Тестирование API

### Пример запроса через curl:

```bash
# Добавление товара в заказ
curl -X POST "http://localhost:8000/orders/1/items" \
  -H "Content-Type: application/json" \
  -d '{
    "nomenclature_id": 1,
    "quantity": 5
  }'
```

### Пример запроса через Python:

```python
import requests

response = requests.post(
    "http://localhost:8000/orders/1/items",
    json={
        "nomenclature_id": 1,
        "quantity": 5
    }
)
print(response.json())
```

## Заполнение тестовыми данными

Для тестирования можно использовать следующий SQL:

```sql
-- Категории
INSERT INTO categories (name, parent_id) VALUES
('Электроника', NULL),
('Компьютеры', 1),
('Ноутбуки', 2),
('Смартфоны', 1),
('Одежда', NULL),
('Мужская одежда', 5);

-- Номенклатура
INSERT INTO nomenclature (name, quantity, price, category_id) VALUES
('Ноутбук Dell', 10, 50000.00, 3),
('iPhone 15', 5, 80000.00, 4),
('Футболка', 20, 1000.00, 6);

-- Клиенты
INSERT INTO clients (name, address) VALUES
('Иван Иванов', 'Москва, ул. Ленина, 1'),
('Петр Петров', 'СПб, Невский пр., 10');

-- Заказы
INSERT INTO orders (client_id, order_date) VALUES
(1, CURRENT_TIMESTAMP),
(2, CURRENT_TIMESTAMP);
```

## Лицензия

Проект создан в учебных целях.

