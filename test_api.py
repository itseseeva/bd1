"""
Примеры использования API для тестирования
"""
import requests
import json

BASE_URL = "http://localhost:8000"


def test_add_item_to_order():
    """Тест добавления товара в заказ"""
    
    # Пример 1: Добавление нового товара в заказ
    print("=== Тест 1: Добавление нового товара в заказ ===")
    response = requests.post(
        f"{BASE_URL}/orders/1/items",
        json={
            "nomenclature_id": 1,
            "quantity": 2
        }
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()
    
    # Пример 2: Увеличение количества существующего товара
    print("=== Тест 2: Увеличение количества существующего товара ===")
    response = requests.post(
        f"{BASE_URL}/orders/1/items",
        json={
            "nomenclature_id": 1,
            "quantity": 3
        }
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()
    
    # Пример 3: Ошибка - недостаточно товара на складе
    print("=== Тест 3: Ошибка - недостаточно товара на складе ===")
    response = requests.post(
        f"{BASE_URL}/orders/1/items",
        json={
            "nomenclature_id": 1,
            "quantity": 1000  # Слишком много
        }
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()
    
    # Пример 4: Ошибка - заказ не найден
    print("=== Тест 4: Ошибка - заказ не найден ===")
    response = requests.post(
        f"{BASE_URL}/orders/999/items",
        json={
            "nomenclature_id": 1,
            "quantity": 1
        }
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()
    
    # Пример 5: Ошибка - товар не найден
    print("=== Тест 5: Ошибка - товар не найден ===")
    response = requests.post(
        f"{BASE_URL}/orders/1/items",
        json={
            "nomenclature_id": 999,
            "quantity": 1
        }
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()


def test_health_check():
    """Тест проверки здоровья сервиса"""
    print("=== Проверка здоровья сервиса ===")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()


if __name__ == "__main__":
    try:
        test_health_check()
        test_add_item_to_order()
    except requests.exceptions.ConnectionError:
        print("Ошибка: Не удалось подключиться к серверу.")
        print("Убедитесь, что сервис запущен: docker-compose up")
    except Exception as e:
        print(f"Ошибка: {e}")

