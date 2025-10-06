"""
Основной файл для запуска всех тестов Petstore API
"""

import pytest
import sys
from petstore_base_request import PetstoreBaseRequest
from user_api import UserAPI
from store_api import StoreAPI


def run_user_tests():
    """Запуск тестов для User API"""
    print("=" * 60)
    print("USER API TESTS")
    print("=" * 60)
    
    api = PetstoreBaseRequest()
    user_api = UserAPI(api)
    
    test_user = {
        "id": 999,
        "username": "testuser999",
        "firstName": "Test",
        "lastName": "User",
        "email": "test999@example.com",
        "password": "password123",
        "phone": "+1234567890",
        "userStatus": 1
    }
    
    try:
        print("\n1. Test user creation:")
        result = user_api.create_user(test_user)
        print(f"User created: {result}")

        print("\n2. Test get user:")
        user = user_api.get_user_by_username(test_user["username"])
        print(f"User retrieved: {user}")

        print("\n3. Test login:")
        login_result = user_api.login_user(test_user["username"], test_user["password"])
        print(f"Login result: {login_result}")

        print("\n4. Test update user:")
        updated_user = test_user.copy()
        updated_user["firstName"] = "UpdatedTest"
        update_result = user_api.update_user(test_user["username"], updated_user)
        print(f"User updated: {update_result}")

        print("\n5. Test logout:")
        logout_result = user_api.logout_user()
        print(f"Logout result: {logout_result}")

        print("\n6. Test delete user:")
        delete_result = user_api.delete_user(test_user["username"])
        print(f"User deleted: {delete_result}")
        
        print("\nALL USER API TESTS PASSED!")
        
    except Exception as e:
        print(f"\nERROR IN USER API TESTS: {e}")
        return False
    
    return True


def run_store_tests():
    """Запуск тестов для Store API"""
    print("\n" + "=" * 60)
    print("STORE API TESTS")
    print("=" * 60)

    api = PetstoreBaseRequest()
    store_api = StoreAPI(api)

    test_order = {
        "id": 999,
        "petId": 1,
        "quantity": 1,
        "shipDate": "2024-01-01T00:00:00.000Z",
        "status": "placed",
        "complete": True
    }
    
    try:
        print("\n1. Test place order:")
        result = store_api.place_order(test_order)
        print(f"Order placed: {result}")

        print("\n2. Test get order:")
        order = store_api.get_order_by_id(test_order["id"])
        print(f"Order retrieved: {order}")

        print("\n3. Test get inventory:")
        inventory = store_api.get_inventory()
        print(f"Inventory retrieved: {inventory}")

        print("\n4. Test delete order:")
        delete_result = store_api.delete_order(test_order["id"])
        print(f"Order deleted: {delete_result}")
        
        print("\nALL STORE API TESTS PASSED!")
        
    except Exception as e:
        print(f"\nERROR IN STORE API TESTS: {e}")
        return False
    
    return True


def main():
    """Основная функция"""
    print("PETSTORE API TESTING")
    print("=" * 60)

    user_success = run_user_tests()
    store_success = run_store_tests()

    print("\n" + "=" * 60)
    print("FINAL RESULT")
    print("=" * 60)
    
    if user_success and store_success:
        print("ALL TESTS PASSED!")
        sys.exit(0)
    else:
        print("SOME TESTS FAILED!")
        sys.exit(1)


if __name__ == "__main__":
    main()
