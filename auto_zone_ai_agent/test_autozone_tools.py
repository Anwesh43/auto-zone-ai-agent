from tools.autozone_tools import searchAutozone, getProductDetails
import json 
from typing import Dict 

def writeFile(fileName : str, data : Dict):
    print(f"Writing data to {fileName}")
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"Written data to {fileName}")

if __name__ == "__main__":
    products = searchAutozone("oil filter")
    writeFile("test_search_oil_filter.json", products)
    if len(products) > 0:
        product = products[0]
        writeFile("test_product_details.json", getProductDetails(product["sku"]))