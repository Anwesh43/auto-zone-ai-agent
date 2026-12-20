from services.autozone_service import AutozoneService

azs = AutozoneService()

def searchAutozone(query : str):
    print(f"Calling searchAutozone tool for {query}")
    return azs.searchAutozone(query=query)

def getProductDetails(productId : str):
    print(f"Calling getProductDetails tool for {productId}")
    return azs.getProductDetails(skuId = productId)

def writeHTML(htmlStr : str, fileName : str):
    print(f"Calling writeHTML tool for {fileName}")
    with open(fileName, "w") as f:
        f.write(htmlStr)
    return {
        "status": "success",
        "message": f"Written html to {fileName}"
    }

def getTools():
    tools = []
    tools.append(searchAutozone)
    tools.append(getProductDetails)
    tools.append(writeHTML)
    return tools 