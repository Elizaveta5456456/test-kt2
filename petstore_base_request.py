import requests
import json
import pprint
from typing import Dict, Any, Optional


class PetstoreBaseRequest:
    """
    Базовый класс для работы с Petstore API
    """
    
    def __init__(self, base_url: str = "https://petstore.swagger.io/v2"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })

    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None, 
                     params: Optional[Dict] = None, expected_error: bool = False) -> requests.Response:
        """
        Выполняет HTTP запрос к API
        
        Args:
            method: HTTP метод (GET, POST, PUT, DELETE)
            endpoint: Эндпоинт API
            data: Данные для отправки
            params: Параметры запроса
            expected_error: Ожидается ли ошибка
            
        Returns:
            Response объект
        """
        url = f"{self.base_url}{endpoint}"
        
        try:
            if method.upper() == 'GET':
                response = self.session.get(url, params=params)
            elif method.upper() == 'POST':
                response = self.session.post(url, json=data, params=params)
            elif method.upper() == 'PUT':
                response = self.session.put(url, json=data, params=params)
            elif method.upper() == 'DELETE':
                response = self.session.delete(url, params=params)
            else:
                raise ValueError(f"Неподдерживаемый HTTP метод: {method}")
            
            # Логирование
            self._log_request(method, url, response, data)
            
            return response
            
        except requests.exceptions.RequestException as e:
            print(f"Request error: {e}")
            raise

    def _log_request(self, method: str, url: str, response: requests.Response, data: Optional[Dict] = None):
        """
        Logs request and response information
        """
        print(f"\n{'='*50}")
        print(f"{method} request")
        print(f"URL: {url}")
        print(f"Status code: {response.status_code}")
        print(f"Reason: {response.reason}")
        
        if data:
            print(f"Request data: {json.dumps(data, indent=2, ensure_ascii=False)}")
        
        try:
            response_json = response.json()
            print(f"Response: {json.dumps(response_json, indent=2, ensure_ascii=False)}")
        except json.JSONDecodeError:
            print(f"Response (text): {response.text}")
        
        print(f"{'='*50}\n")

    def get(self, endpoint: str, params: Optional[Dict] = None, expected_error: bool = False) -> Dict[str, Any]:
        """
        Performs GET request
        
        Args:
            endpoint: API endpoint
            params: Request parameters
            expected_error: Whether error is expected
            
        Returns:
            JSON response
        """
        response = self._make_request('GET', endpoint, params=params, expected_error=expected_error)
        return response.json() if response.status_code == 200 else {}

    def post(self, endpoint: str, data: Dict[str, Any], params: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Performs POST request
        
        Args:
            endpoint: API endpoint
            data: Data to send
            params: Request parameters
            
        Returns:
            JSON response
        """
        response = self._make_request('POST', endpoint, data=data, params=params)
        return response.json() if response.status_code in [200, 201] else {}

    def put(self, endpoint: str, data: Dict[str, Any], params: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Performs PUT request
        
        Args:
            endpoint: API endpoint
            data: Data to send
            params: Request parameters
            
        Returns:
            JSON response
        """
        response = self._make_request('PUT', endpoint, data=data, params=params)
        return response.json() if response.status_code in [200, 201] else {}

    def delete(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Performs DELETE request
        
        Args:
            endpoint: API endpoint
            params: Request parameters
            
        Returns:
            JSON response
        """
        response = self._make_request('DELETE', endpoint, params=params)
        return response.json() if response.status_code == 200 else {}

petstore_api = PetstoreBaseRequest()
