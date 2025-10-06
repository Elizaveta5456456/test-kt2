from petstore_base_request import PetstoreBaseRequest
from typing import Dict, Any, List


class UserAPI:
    """
    Класс для работы с User API Petstore
    """
    
    def __init__(self, base_request: PetstoreBaseRequest):
        self.api = base_request
        self.base_endpoint = "/user"
    
    def create_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Создает нового пользователя
        
        Args:
            user_data: Данные пользователя (id, username, firstName, lastName, email, password, phone, userStatus)
            
        Returns:
            Ответ API
        """
        return self.api.post(f"{self.base_endpoint}", user_data)
    
    def create_users_with_array(self, users_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Создает массив пользователей
        
        Args:
            users_data: Список данных пользователей
            
        Returns:
            Ответ API
        """
        return self.api.post(f"{self.base_endpoint}/createWithArray", users_data)
    
    def get_user_by_username(self, username: str) -> Dict[str, Any]:
        """
        Получает пользователя по имени пользователя
        
        Args:
            username: Имя пользователя
            
        Returns:
            Данные пользователя
        """
        return self.api.get(f"{self.base_endpoint}/{username}")
    
    def update_user(self, username: str, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Обновляет данные пользователя
        
        Args:
            username: Имя пользователя
            user_data: Новые данные пользователя
            
        Returns:
            Ответ API
        """
        return self.api.put(f"{self.base_endpoint}/{username}", user_data)
    
    def delete_user(self, username: str) -> Dict[str, Any]:
        """
        Удаляет пользователя
        
        Args:
            username: Имя пользователя
            
        Returns:
            Ответ API
        """
        return self.api.delete(f"{self.base_endpoint}/{username}")
    
    def login_user(self, username: str, password: str) -> Dict[str, Any]:
        """
        Авторизация пользователя
        
        Args:
            username: Имя пользователя
            password: Пароль
            
        Returns:
            Токен авторизации
        """
        params = {"username": username, "password": password}
        return self.api.get(f"{self.base_endpoint}/login", params=params)
    
    def logout_user(self) -> Dict[str, Any]:
        """
        Выход пользователя из системы
        
        Returns:
            Ответ API
        """
        return self.api.get(f"{self.base_endpoint}/logout")

if __name__ == "__main__":
    from petstore_base_request import petstore_api
    
    user_api = UserAPI(petstore_api)

    test_user = {
        "id": 1,
        "username": "testuser",
        "firstName": "Test",
        "lastName": "User",
        "email": "test@example.com",
        "password": "password123",
        "phone": "+1234567890",
        "userStatus": 1
    }
    
    print("=== User API Testing ===")

    print("1. Create user:")
    result = user_api.create_user(test_user)
    print(f"Result: {result}")

    print("\n2. Get user:")
    user = user_api.get_user_by_username("testuser")
    print(f"User: {user}")

    print("\n3. Login user:")
    login_result = user_api.login_user("testuser", "password123")
    print(f"Login result: {login_result}")

    print("\n4. Update user:")
    updated_user = test_user.copy()
    updated_user["firstName"] = "UpdatedTest"
    update_result = user_api.update_user("testuser", updated_user)
    print(f"Update result: {update_result}")

    print("\n5. Logout:")
    logout_result = user_api.logout_user()
    print(f"Logout result: {logout_result}")

    print("\n6. Delete user:")
    delete_result = user_api.delete_user("testuser")
    print(f"Delete result: {delete_result}")
