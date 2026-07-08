import requests 
from typing import Dict 
from urllib.parse import urlencode 
class BaseHTTPClient:
    def __init__(self, baseURL : str):
        self.baseURL = baseURL 

    def getCall(self, endpoint : str, data : Dict, headers: Dict):
        queryParameters = urlencode(data)
        print("QueryParameters", queryParameters)
        response = requests.get(f"{self.baseURL}/{endpoint}?{queryParameters}", headers=headers) 
        response.raise_for_status()
        print("RESPONSE", response.text)
        return response.json()
