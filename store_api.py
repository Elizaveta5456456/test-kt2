from petstore_base_request import PetstoreBaseRequest
from typing import Dict, Any, List


class StoreAPI:
    """
    Класс для работы с Store API Petstore
    """
    
    def __init__(self, base_request: PetstoreBaseRequest):
        self.api = base_request
        self.base_endpoint = "/store"
    
    def place_order(self, order_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Размещает заказ в магазине
        
        Args:
            order_data: Данные заказа (id, petId, quantity, shipDate, status, complete)
            
        Returns:
            Ответ API с данными заказа
        """
        return self.api.post(f"{self.base_endpoint}/order", order_data)
    
    def get_order_by_id(self, order_id: int) -> Dict[str, Any]:
        """
        Получает заказ по ID
        
        Args:
            order_id: ID заказа
            
        Returns:
            Данные заказа
        """
        return self.api.get(f"{self.base_endpoint}/order/{order_id}")
    
    def delete_order(self, order_id: int) -> Dict[str, Any]:
        """
        Удаляет заказ
        
        Args:
            order_id: ID заказа
            
        Returns:
            Ответ API
        """
        return self.api.delete(f"{self.base_endpoint}/order/{order_id}")
    
    def get_inventory(self) -> Dict[str, Any]:
        """
        Получает инвентарь магазина
        
        Returns:
            Инвентарь магазина
        """
        return self.api.get(f"{self.base_endpoint}/inventory")


if __name__ == "__main__":
    from petstore_base_request import petstore_api
    
    store_api = StoreAPI(petstore_api)
    test_order = {
        "id": 1,
        "petId": 1,
        "quantity": 1,
        "shipDate": "2024-01-01T00:00:00.000Z",
        "status": "placed",
        "complete": True
    }
    
    print("=== Store API Testing ===")

    print("1. Place order:")
    result = store_api.place_order(test_order)
    print(f"Result: {result}")

    print("\n2. Get order by ID:")
    order = store_api.get_order_by_id(1)
    print(f"Order: {order}")

    print("\n3. Get inventory:")
    inventory = store_api.get_inventory()
    print(f"Inventory: {inventory}")

    print("\n4. Delete order:")
    delete_result = store_api.delete_order(1)
    print(f"Delete result: {delete_result}")
