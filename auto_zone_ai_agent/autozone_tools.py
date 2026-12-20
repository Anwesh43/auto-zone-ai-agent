from services.autozone_service import AutozoneService

azs = AutozoneService()

def searchAutozone(query : str):
    print(f"Calling searchAutozone tool for {query}")
    return azs.searchAutozone(query=query)

def getProductDetails(productId : str):
    print(f"Calling getProductDetails tool for {productId}")
    return azs.getProductDetails(productId = productId)