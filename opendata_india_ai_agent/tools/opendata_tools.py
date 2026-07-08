from services.opendata_service import OpenDataService 

opendataService = OpenDataService()

def getOpenDataResourceKeys():
    print("Calling getOpenDataResourceKeys tools")
    return opendataService.getResourceKeys()    

def getOpenDataResourceId(resourceKey : str):
    print("Calling getOpenDataResourceId tool")
    return opendataService.getResourceId(key= resourceKey)

def getIndiaOpenDataForResource(resourceId : str):
    print("Calling getOpenDataResource tool")
    return opendataService.getIndiaOpenDataForResource(resourceId=resourceId)

