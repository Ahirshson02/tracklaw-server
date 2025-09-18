import firebase_admin
from firebase_admin import credentials, firestore
from service import *
import datetime

def initFirebase():
    try:
        cred = credentials.Certificate("./tracklaw-firebase-key.json")
        firebase_admin.initialize_app(cred)
        db = firestore.client()
        print("firebase connected")
        return db
    except Exception as e:
        print(f"error connecting to firebase: {e}")

def updateFirebase(db):
    bills = searchBills()
    billsRef = db.collection("bills")

    for bill in bills():
        bill.latestAction = getBillActions(congress = bill.congress, billType=bill.billType, billNumber=bill.billNumber)
        docRef = billsRef.document(bill.getId())
        snapshot = docRef.get()

        if not snapshot.exists: #check if empty snapshot
            docRef.set(bill.toJson())
        else:
            data = snapshot.to_dict() #get data from old bill
            oldBill = Bill().from_json(data) #convert JSON from firebase into a Bill object
            oldTime = datetime.strptime(oldBill.latestAction.actionDate, "%Y-%m-%d")
            newTime = datetime.strptime(bill.latestAction.actionDate, "%Y-%m-%d")
            if oldTime < newTime:
                docRef.update(bill.toJson()) #update bills with new actions

    


def main():
    db = initFirebase()
    testService()
    updateFirebase()
    # bills = searchBills() #List<Bill>
    # actions = {}
    # for bill in bills:
    #     action = getBillActions(bill.congress, bill.billType, bill.billNumber)



if __name__ == '__main__':
    main()
