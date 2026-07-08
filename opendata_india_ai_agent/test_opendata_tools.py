from tools.opendata_tools import getIndiaOpenDataForResource, getOpenDataResourceId, getOpenDataResourceKeys
import time 

def testOpendataTools():
    print("get opendata resource keys")
    opendataKeys = getOpenDataResourceKeys()
    print("OPEN_DATA_KEYS", opendataKeys)
    time.sleep(1)
    print("get opendata resourceid")
    opendataResourceId = getOpenDataResourceId(opendataKeys[0])
    print("OPEN_DATA_RESOURCE_ID", opendataResourceId)
    time.sleep(1)
    openDataResponse = getIndiaOpenDataForResource(opendataResourceId)
    print("OPEN_DATA_RESPONSE", openDataResponse)
    time.sleep(1)


if __name__ == "__main__":
    testOpendataTools()