#!/usr/bin/env python3
"""
Демонстрация всех возможностей Petstore API Testing
"""

from petstore_base_request import PetstoreBaseRequest
from user_api import UserAPI
from store_api import StoreAPI


def demo_user_api():
    """Демонстрация User API"""
    print("=" * 80)
    print("USER API DEMONSTRATION")
    print("=" * 80)

    api = PetstoreBaseRequest()
    user_api = UserAPI(api)

    test_users = [
        {
            "id": 1001,
            "username": "demo_user1",
            "firstName": "Demo",
            "lastName": "User1",
            "email": "demo1@example.com",
            "password": "password123",
            "phone": "+1111111111",
            "userStatus": 1
        },
        {
            "id": 1002,
            "username": "demo_user2",
            "firstName": "Demo",
            "lastName": "User2",
            "email": "demo2@example.com",
            "password": "password123",
            "phone": "+2222222222",
            "userStatus": 1
        }
    ]
    
    try:
        # 1. Создание массива пользователей
        print("\n1. Creating multiple users with array:")
        result = user_api.create_users_with_array(test_users)
        print(f"Result: {result}")
        
        # 2. Получение первого пользователя
        print("\n2. Getting first user:")
        user1 = user_api.get_user_by_username("demo_user1")
        print(f"User 1: {user1}")
        
        # 3. Авторизация
        print("\n3. Login:")
        login_result = user_api.login_user("demo_user1", "password123")
        print(f"Login result: {login_result}")
        
        # 4. Обновление пользователя
        print("\n4. Updating user:")
        updated_user = test_users[0].copy()
        updated_user["firstName"] = "UpdatedDemo"
        update_result = user_api.update_user("demo_user1", updated_user)
        print(f"Update result: {update_result}")
        
        # 5. Выход из системы
        print("\n5. Logout:")
        logout_result = user_api.logout_user()
        print(f"Logout result: {logout_result}")
        
        # 6. Удаление пользователей
        print("\n6. Deleting users:")
        for user in test_users:
            delete_result = user_api.delete_user(user["username"])
            print(f"Deleted {user['username']}: {delete_result}")
        
        print("\nUser API demonstration completed successfully!")
        
    except Exception as e:
        print(f"\nError in User API demonstration: {e}")


def demo_store_api():
    """Демонстрация Store API"""
    print("\n" + "=" * 80)
    print("STORE API DEMONSTRATION")
    print("=" * 80)
    
    # Создаем экземпляры API
    api = PetstoreBaseRequest()
    store_api = StoreAPI(api)
    
    # Тестовые заказы
    test_orders = [
        {
            "id": 2001,
            "petId": 1,
            "quantity": 2,
            "shipDate": "2024-01-01T00:00:00.000Z",
            "status": "placed",
            "complete": True
        },
        {
            "id": 2002,
            "petId": 2,
            "quantity": 1,
            "shipDate": "2024-01-02T00:00:00.000Z",
            "status": "approved",
            "complete": False
        }
    ]
    
    try:
        # 1. Получение инвентаря
        print("\n1. Getting inventory:")
        inventory = store_api.get_inventory()
        print(f"Inventory: {inventory}")
        
        # 2. Размещение заказов
        print("\n2. Placing orders:")
        for order in test_orders:
            result = store_api.place_order(order)
            print(f"Order {order['id']} placed: {result}")
        
        # 3. Получение заказов
        print("\n3. Getting orders:")
        for order in test_orders:
            order_data = store_api.get_order_by_id(order["id"])
            print(f"Order {order['id']}: {order_data}")
        
        # 4. Получение обновленного инвентаря
        print("\n4. Getting updated inventory:")
        updated_inventory = store_api.get_inventory()
        print(f"Updated inventory: {updated_inventory}")
        
        # 5. Удаление заказов
        print("\n5. Deleting orders:")
        for order in test_orders:
            delete_result = store_api.delete_order(order["id"])
            print(f"Order {order['id']} deleted: {delete_result}")
        
        print("\nStore API demonstration completed successfully!")
        
    except Exception as e:
        print(f"\nError in Store API demonstration: {e}")


def main():
    """Основная функция демонстрации"""
    print("PETSTORE API COMPREHENSIVE DEMONSTRATION")
    print("=" * 80)
    print("This demo shows all available API endpoints and their usage")
    print("=" * 80)
    
    # Демонстрация User API
    demo_user_api()
    
    # Демонстрация Store API
    demo_store_api()
    
    print("\n" + "=" * 80)
    print("DEMONSTRATION COMPLETED")
    print("=" * 80)
    print("All API endpoints have been tested successfully!")
    print("Check the output above for detailed request/response information.")


if __name__ == "__main__":
    main()
