import pytest
from petstore_base_request import PetstoreBaseRequest
from store_api import StoreAPI


class TestStoreAPI:
    """
    Тесты для Store API
    """
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Настройка перед каждым тестом"""
        self.api = PetstoreBaseRequest()
        self.store_api = StoreAPI(self.api)
        self.test_order = {
            "id": 999,
            "petId": 1,
            "quantity": 1,
            "shipDate": "2024-01-01T00:00:00.000Z",
            "status": "placed",
            "complete": True
        }
    
    def test_place_order(self):
        """Тест размещения заказа"""
        result = self.store_api.place_order(self.test_order)
        assert result is not None
        assert result.get("id") == self.test_order["id"]
        print(f"✓ Заказ размещен: {result}")
    
    def test_get_order_by_id(self):
        """Тест получения заказа по ID"""
        # Сначала размещаем заказ
        self.store_api.place_order(self.test_order)
        
        # Получаем заказ
        order = self.store_api.get_order_by_id(self.test_order["id"])
        assert order is not None
        assert order.get("id") == self.test_order["id"]
        print(f"✓ Заказ получен: {order}")
    
    def test_get_inventory(self):
        """Тест получения инвентаря"""
        inventory = self.store_api.get_inventory()
        assert inventory is not None
        assert isinstance(inventory, dict)
        print(f"✓ Инвентарь получен: {inventory}")
    
    def test_delete_order(self):
        """Тест удаления заказа"""
        self.store_api.place_order(self.test_order)

        result = self.store_api.delete_order(self.test_order["id"])
        assert result is not None
        print(f"✓ Заказ удален: {result}")
    
    def test_order_workflow(self):
        """Тест полного цикла работы с заказом"""
        # 1. Размещаем заказ
        place_result = self.store_api.place_order(self.test_order)
        assert place_result is not None
        print(f"✓ Заказ размещен: {place_result}")

        order = self.store_api.get_order_by_id(self.test_order["id"])
        assert order is not None
        assert order.get("status") == "placed"
        print(f"✓ Заказ получен: {order}")

        inventory = self.store_api.get_inventory()
        assert inventory is not None
        print(f"✓ Инвентарь получен: {inventory}")

        delete_result = self.store_api.delete_order(self.test_order["id"])
        assert delete_result is not None
        print(f"✓ Заказ удален: {delete_result}")
    
    def test_multiple_orders(self):
        """Тест создания нескольких заказов"""
        orders = [
            {
                "id": 1001,
                "petId": 1,
                "quantity": 2,
                "shipDate": "2024-01-01T00:00:00.000Z",
                "status": "placed",
                "complete": True
            },
            {
                "id": 1002,
                "petId": 2,
                "quantity": 1,
                "shipDate": "2024-01-02T00:00:00.000Z",
                "status": "approved",
                "complete": False
            }
        ]
        
        for order in orders:
            result = self.store_api.place_order(order)
            assert result is not None
            print(f"✓ Заказ {order['id']} размещен: {result}")
        
        # Получаем инвентарь
        inventory = self.store_api.get_inventory()
        assert inventory is not None
        print(f"✓ Инвентарь после размещения заказов: {inventory}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
