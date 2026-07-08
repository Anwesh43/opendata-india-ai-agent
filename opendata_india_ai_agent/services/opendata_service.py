from services.base_http_client import BaseHTTPClient
from dotenv import load_dotenv
import os 

load_dotenv()

class OpenDataService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["OPENDATA_INDIA_URL"])
        self.resourceIdMap = {
            "MONTH_WISE_REPORT_OF_BANKS": os.environ["OPENDATA_BANK_DATA_ID"],
            "YEAR_WISE_DETAILS_OF_REVENUE_COLLECTION": os.environ["OPENDATA_REVENUE_DATA_ID"]
        }
    
    def getIndiaOpenDataForResource(self, resourceId : str):
        data = {}
        data["api-key"] = os.environ["OPENDATA_API_KEY"]
        data["format"] = "json"
        headers = {
            "accept": "application/json",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:152.0) Gecko/20100101 Firefox/152.0",
            "Content-type": "application/json"
        }
        try:
            response = self.client.getCall(f"resource/{resourceId}", data = data, headers=headers)
            return response
        except Exception as e:
            print("Error", e)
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
        result = []
        for k, v in self.resourceIdMap.items():
            result.append(k)
        return result 
    
