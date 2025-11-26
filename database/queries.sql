SELECT 
    c.name AS client_name,
    COALESCE(SUM(oi.quantity * oi.price), 0) AS total_amount
FROM clients c
LEFT JOIN orders o ON c.id = o.client_id
LEFT JOIN order_items oi ON o.id = oi.order_id
GROUP BY c.id, c.name
ORDER BY total_amount DESC;

SELECT 
    parent.id AS category_id,
    parent.name AS category_name,
    COUNT(child.id) AS first_level_children_count
FROM categories parent
LEFT JOIN categories child ON child.parent_id = parent.id
GROUP BY parent.id, parent.name
ORDER BY parent.id;

CREATE OR REPLACE VIEW top_5_products_last_month AS
WITH category_hierarchy AS (
    WITH RECURSIVE category_path AS (
        SELECT id, name, id AS root_category_id, name AS root_category_name, 0 AS level
        FROM categories
        WHERE parent_id IS NULL
        UNION ALL
        SELECT c.id, c.name, cp.root_category_id, cp.root_category_name, cp.level + 1
        FROM categories c
        INNER JOIN category_path cp ON c.parent_id = cp.id
    )
    SELECT * FROM category_path
)
SELECT 
    n.name AS product_name,
    COALESCE(ch.root_category_name, 'Без категории') AS first_level_category,
    SUM(oi.quantity) AS total_sold_quantity
FROM order_items oi
INNER JOIN orders o ON oi.order_id = o.id
INNER JOIN nomenclature n ON oi.nomenclature_id = n.id
LEFT JOIN category_hierarchy ch ON n.category_id = ch.id
WHERE o.order_date >= DATE_TRUNC('month', CURRENT_DATE - INTERVAL '1 month')
    AND o.order_date < DATE_TRUNC('month', CURRENT_DATE)
GROUP BY n.id, n.name, ch.root_category_name
ORDER BY total_sold_quantity DESC
LIMIT 5;

