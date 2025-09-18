import requests, http
from dotenv import load_dotenv
from models import *
import os
import traceback

load_dotenv()
apiKey= os.getenv('CONGRESS_API')
baseUrl = 'https://api.congress.gov/v3'

def searchBills(congress = None, billType = None, offset = 0, limit = 50):
    session = requests.Session()
    url = f"{baseUrl}/bill"
    params = {
        'api_key': apiKey,
        'offset': offset,
        'limit': limit,
        'format': 'json',
    }

    bills = []
    try:
        print(url)
        response = session.get(url, params=params, timeout=60)
        
        if response.status_code == 200:
            data = response.json()
            bills_data = data.get('bills', {})
            # c = 0
            # for b in bills_data:
            #     print(b)
            #     c = c+1
            #     if c > 3: continue
            bills = [Bill.from_json(bill_data) for bill_data in bills_data]
            print(f"TEST BILL \t\t {bills[0]}")
        else:
            print("failed to return bills from congress API")
            print("code: ", response.status_code)
    except Exception as e:
        print("Exception: ", e)
        return []

    return bills

def getBill(congress = 119, billType = "hr", billNumber = 5342):
    url = f"{baseUrl}/bill/{congress}/{billType}/{billNumber}"
    params = {
        "api_key": apiKey,
        "format": "json"
    }
    session = requests.Session()
    try:
        response = session.get(url=url, params=params, timeout=60)
        if response.status_code == 200:
            data = response.json()
            print(json.dumps(data,indent=4))
            bill_data = data.get("bill", {})
            return Bill.from_json(bill_data) #throws exception: Bill.from_json() takes 2 positional arguments but 3 were given
        else:
            print(f"getBill: No data returned - Status: {response.status_code}")
            return None
    except Exception as e:
        print(f"Exception in getBill - Status {response.status_code}:")
        traceback.print_exc()
        return False
        


def getBillActions(congress = 119, billType = "hr", billNumber = 5342):
    billType = billType.lower()
    url = f"{baseUrl}/bill/{congress}/{billType}/{billNumber}/actions"
    params = {
        "api_key": apiKey,
        "format": "json"
    }
    actions = []
    session = requests.Session()
    try:
        response = session.get(url=url, params=params, timeout = 60)
        if response.status_code == 200 and response.json() is not None:
            actions_data = response.json().get("actions", {})
            actions = [BillAction.from_json(action) for action in actions_data]
        else:
            raise Exception(f"getBillActions: Incorrect status code or empty response - Status Code: {response.status_code}")
    except Exception as e:
        print("Exception thrown in getBillActions:")
        traceback.print_exc()
    
    return actions[0] #BillAction
    
def testService(congress = 117, billType = "hr", billNumber = 3076):
        #print("SAMPLE URL: https://api.congress.gov/v3/bill/117/hr/3076/?api_key=UEhogD6IZQBLsUcJynMpOiZ5cPsvLwvwsAuXlRDe")
    
    try:
        results = []
        functions = [searchBills, getBill, getBillActions]
        for func in functions:
            result = func()
            results.append((result))
        
        for i in range(len(functions)):
            status = "success" if results[i] else "fail"
            print(f"{functions[i].__name__:<15} -- {status}")

    #    # print("="*50)

    #     #test searchBills()
    #     bills = searchBills()
    #     #for b in bills:
    #     #    print(b)
        
    #    # print("="*50)

    #     #getBill Test
    #     testGetBill = getBill(congress, billType, billNumber)
    #    # print(testGetBill)

    #    # print("="*50)

    #     action = getBillActions(congress, billType, billNumber)
    #     #print(action)
        
    #     print("Tests Successful")

    except Exception as e:
        print("Exception in testService")
        traceback.print_exc()
