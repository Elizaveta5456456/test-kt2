import pytest
from petstore_base_request import PetstoreBaseRequest
from user_api import UserAPI


class TestUserAPI:
    """
    Тесты для User API
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Настройка перед каждым тестом"""
        self.api = PetstoreBaseRequest()
        self.user_api = UserAPI(self.api)
        self.test_user = {
            "id": 999,
            "username": "testuser999",
            "firstName": "Test",
            "lastName": "User",
            "email": "test999@example.com",
            "password": "password123",
            "phone": "+1234567890",
            "userStatus": 1
        }
    
    def test_create_user(self):
        """Тест создания пользователя"""
        result = self.user_api.create_user(self.test_user)
        assert result is not None
        print(f"✓ Пользователь создан: {result}")
    
    def test_get_user_by_username(self):
        """Тест получения пользователя по имени"""
        self.user_api.create_user(self.test_user)
        
        user = self.user_api.get_user_by_username(self.test_user["username"])
        assert user is not None
        assert user.get("username") == self.test_user["username"]
        print(f"✓ Пользователь получен: {user}")
    
    def test_login_user(self):
        """Тест авторизации пользователя"""
        self.user_api.create_user(self.test_user)

        login_result = self.user_api.login_user(
            self.test_user["username"], 
            self.test_user["password"]
        )
        assert login_result is not None
        print(f"✓ Авторизация успешна: {login_result}")
    
    def test_update_user(self):
        """Тест обновления пользователя"""
        self.user_api.create_user(self.test_user)

        updated_user = self.test_user.copy()
        updated_user["firstName"] = "UpdatedTest"
        updated_user["lastName"] = "UpdatedUser"
        
        result = self.user_api.update_user(self.test_user["username"], updated_user)
        assert result is not None
        print(f"✓ Пользователь обновлен: {result}")
    
    def test_logout_user(self):
        """Тест выхода из системы"""
        result = self.user_api.logout_user()
        assert result is not None
        print(f"✓ Выход из системы: {result}")
    
    def test_delete_user(self):
        """Тест удаления пользователя"""
        self.user_api.create_user(self.test_user)

        result = self.user_api.delete_user(self.test_user["username"])
        assert result is not None
        print(f"✓ Пользователь удален: {result}")
    
    def test_create_users_with_array(self):
        """Тест создания массива пользователей"""
        users_data = [
            {
                "id": 1001,
                "username": "user1",
                "firstName": "User",
                "lastName": "One",
                "email": "user1@example.com",
                "password": "password123",
                "phone": "+1111111111",
                "userStatus": 1
            },
            {
                "id": 1002,
                "username": "user2",
                "firstName": "User",
                "lastName": "Two",
                "email": "user2@example.com",
                "password": "password123",
                "phone": "+2222222222",
                "userStatus": 1
            }
        ]
        
        result = self.user_api.create_users_with_array(users_data)
        assert result is not None
        print(f"✓ Массив пользователей создан: {result}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
