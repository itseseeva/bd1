INSERT INTO categories (name, parent_id) VALUES
('Электроника', NULL),
('Одежда', NULL),
('Мебель', NULL),
('Компьютеры', 1),
('Смартфоны', 1),
('Планшеты', 1),
('Мужская одежда', 2),
('Женская одежда', 2),
('Ноутбуки', 4),
('Настольные компьютеры', 4),
('Периферия', 4),
('Apple', 5),
('Samsung', 5),
('Xiaomi', 5),
('Игровые ноутбуки', 9),
('Офисные ноутбуки', 9);

INSERT INTO nomenclature (name, quantity, price, category_id) VALUES
('Ноутбук Dell XPS 15', 10, 120000.00, 9),
('Ноутбук ASUS ROG', 5, 150000.00, 15),
('Ноутбук Lenovo ThinkPad', 8, 80000.00, 16),
('ПК игровой', 3, 200000.00, 10),
('ПК офисный', 12, 50000.00, 10),
('iPhone 15 Pro', 15, 100000.00, 12),
('iPhone 14', 20, 80000.00, 12),
('Samsung Galaxy S24', 18, 90000.00, 13),
('Xiaomi 13', 25, 60000.00, 14),
('iPad Pro', 7, 90000.00, 6),
('Samsung Galaxy Tab', 10, 50000.00, 6),
('Клавиатура механическая', 30, 5000.00, 11),
('Мышь игровая', 40, 3000.00, 11),
('Футболка мужская', 50, 1500.00, 7),
('Джинсы мужские', 30, 4000.00, 7),
('Платье женское', 25, 6000.00, 8),
('Куртка женская', 20, 8000.00, 8),
('Стул офисный', 15, 5000.00, 3),
('Стол письменный', 10, 15000.00, 3);

INSERT INTO clients (name, address) VALUES
('Иван Иванов', 'Москва, ул. Ленина, д. 1, кв. 10'),
('Петр Петров', 'Санкт-Петербург, Невский проспект, д. 10'),
('Мария Сидорова', 'Казань, ул. Баумана, д. 5'),
('Алексей Смирнов', 'Новосибирск, ул. Красный проспект, д. 20'),
('Елена Козлова', 'Екатеринбург, ул. Ленина, д. 50');

INSERT INTO orders (client_id, order_date, status) VALUES
(1, CURRENT_TIMESTAMP - INTERVAL '5 days', 'completed'),
(1, CURRENT_TIMESTAMP - INTERVAL '2 days', 'pending'),
(2, CURRENT_TIMESTAMP - INTERVAL '10 days', 'completed'),
(2, CURRENT_TIMESTAMP - INTERVAL '1 day', 'pending'),
(3, CURRENT_TIMESTAMP - INTERVAL '20 days', 'completed'),
(4, CURRENT_TIMESTAMP - INTERVAL '3 days', 'completed'),
(5, CURRENT_TIMESTAMP - INTERVAL '15 days', 'completed');

INSERT INTO order_items (order_id, nomenclature_id, quantity, price) VALUES
(1, 1, 1, 120000.00),
(1, 13, 2, 5000.00),
(2, 6, 1, 100000.00),
(2, 14, 1, 3000.00),
(3, 7, 2, 80000.00),
(3, 8, 1, 90000.00),
(4, 15, 3, 1500.00),
(4, 16, 1, 4000.00),
(5, 17, 2, 6000.00),
(5, 18, 1, 8000.00),
(6, 2, 1, 150000.00),
(6, 4, 1, 200000.00),
(7, 10, 1, 90000.00),
(7, 19, 2, 5000.00);

