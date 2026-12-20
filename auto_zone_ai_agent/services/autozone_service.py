from services.base_http_client import BaseHTTPClient 
from dotenv import load_dotenv 
import os 

load_dotenv()

class AutozoneService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
        self.apiKey = os.environ["SERP_API_KEY"]

    def _handleError(self, message : str):
        print("Error", message)
        return {
            "status": "success",
            "message": message 
        }
    
    def searchAutozone(self, query : str):
        try:
            qpParams = {
                "engine": "autozone",
                "api_key": self.apiKey,
                "q": query
            }
            response = self.client.getCall(endpoint = "search", qpParams=qpParams)
            results = []
            if "organic_results" in response:
                keys = ["title", "reviews", "rating", "sku", "in_store_pickup", "price"]
                for organicResult in response["organic_results"]:
                    obj = {}
                    for key in keys:
                        if key in organicResult:
                            obj[key] = organicResult[key]
                    results.append(obj)
            return results 
        except Exception as e:
            return self._handleError(str(e))

    def getProductDetails(self, skuId : str):
        try:
            qpParams = {
                "engine": "autozone_product",
                "api_key": self.apiKey,
                "product_id": skuId
            }
            response = self.client.getCall(endpoint = "search", qpParams=qpParams)
            results = {}
            if "product_results" in response:
                results = response["product_results"]
            return results
        except Exception as e:
            return self._handleError(str(e))
