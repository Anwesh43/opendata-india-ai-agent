from services.base_http_client import BaseHTTPClient
from dotenv import load_dotenv
import os 

load_dotenv()

class OpenDataService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["OPENDATA_INDIA_URL"])
        self.resourceIdMap = {
            "MONTH_WISE_REPORT_OF_BANKS": os.environ["OPENDATA_BANK_DATA_ID"],
            "YEAR_WISE_DETAILS_OF_REVENUE_COLLECTION": os.environ[""]
        }
    
    def getIndiaOpenDataForResource(self, resourceId : str):
        data = {}
        data["api-key"] = os.environ["OPENDATA_API_KEY"]
        data["format"] = "json"
        try:
            response = self.client.getCall(f"resource/{resourceId}", data = data)
            return response.json()
        except Exception as e:
            return {
                "status": "error",
                "data": []
            }
    
    def getResourceId(self, key : str):
        if key not in self.resourceIdMap:
            return {
                "status": "NotFound",
                "message": "Please enter a valid resource key"
            }
        return self.resourceIdMap[key]

    def getResourceKeys(self):
        return self.resourceIdMap.keys()
    
