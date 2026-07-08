import requests 
from typing import Dict 

class BaseHTTPClient:
    def __init__(self, baseURL : str):
        self.baseURL = baseURL 

    def getCall(self, endpoint : str, data : Dict):
        response = requests.get(f"{self.baseURL}/{endpoint}", data=data) 
        response.raise_for_status()
        return response.json()
