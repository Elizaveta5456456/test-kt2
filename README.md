# Petstore API Testing

Тесты для API Petstore (https://petstore.swagger.io/)

## Файлы проекта

- `petstore_base_request.py` - базовый класс для API запросов
- `user_api.py` - работа с пользователями
- `store_api.py` - работа с заказами
- `test_user_api.py` - тесты пользователей
- `test_store_api.py` - тесты заказов
- `run_tests.py` - запуск всех тестов
- `demo.py` - демонстрация

## Установка

```bash
pip install -r requirements.txt
```

## Запуск

```bash
# Все тесты
python run_tests.py

# Демонстрация
python demo.py

# Отдельные API
python user_api.py
python store_api.py
```

## API Endpoints

### User
- POST /user - создать пользователя
- GET /user/{username} - получить пользователя
- PUT /user/{username} - обновить пользователя
- DELETE /user/{username} - удалить пользователя
- GET /user/login - авторизация
- GET /user/logout - выход

### Store
- POST /store/order - создать заказ
- GET /store/order/{id} - получить заказ
- DELETE /store/order/{id} - удалить заказ
- GET /store/inventory - получить инвентарь
