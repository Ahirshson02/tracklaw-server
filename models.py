import requests
import json
from typing import List, Optional

class Bill:
    def __init__(self, congress = None, latestAction = None, billNumber = None, originChamber = None,
            chamberCode = None, title = None, billType = None, introducedDate = None, url = None, updateDate = None, dbUpdateTime = None):
        self.congress = congress
        self.originChamber = originChamber
        self.latestAction = latestAction #BillAction
        self.billNumber = billNumber
        self.chamberCode = chamberCode
        self.title = title
        self.billType = billType
        self.introducedDate = introducedDate
        self.url = url
        self.updateDate = updateDate
        self.dbUpdateTime = None
    def to_json(self) -> dict:
        return{
            'congress': self.congress,
            'latestAction': self.latestAction.to_json() if self.latestAction else None,
            'billNumber': self.billNumber,
            'chamberCode': self.chamberCode,
            'title': self.title,
            'billType': self.billType,
            'introducedDate': self.introducedDate,
            'url': self.url,
            'updateDate': self.updateDate,
            'dbUpdateTime': self.dbUpdateTime
        }
    @classmethod
    def from_json(cls, data: dict) -> 'Bill':
        latest_action = None
        if data.get('latestAction'):
            latest_action = BillAction.from_json(data['latestAction'])
        return cls(
            congress = data.get('congress'),
            originChamber = data.get('originChamber'),
            latestAction = latest_action,
            billNumber = data.get('number'),
            chamberCode = data.get('originChamberCode'),
            title = data.get('title'),
            billType = data.get('type'),
            introducedDate = data.get('introducedDate'),
            url = data.get('url'),
            updateDate = data.get('updateDate'),
            dbUpdateTIme = data.get('dbUpdateTime')
        )
    @classmethod
    def getId(self):
        return f"{self.congress}-{self.billType}-{self.billNumber}"

    def __str__(self):
        return json.dumps(self.to_json(), indent=2)
        
class BillAction:
    def __init__(self, actionCode = None, actionDate = None, committees = None, text = None, type = None): # type: ignore
        self.actionCode = actionCode
        self.actionDate = actionDate
        self.committees = committees or []#List<Committee>
        self.text = text
        self.type = type

        
    def to_json(self) -> dict:
        return {
            'actionCode': self.actionCode,
            'actionDate': self.actionDate,
            'committees': [committee.to_json() for committee in self.committees],  # Recursive call
            'text': self.text,
            'type': self.type
        }
    
    @classmethod
    def from_json(cls, data: dict) -> 'BillAction':
        # Convert list of committee dicts back to Committee objects
        committees = []
        if data.get('committees'):
            committees = [Committee.from_json(committee_data) for committee_data in data['committees']]
        
        return cls(
            actionCode=data.get('actionCode'),
            actionDate=data.get('actionDate'),
            committees=committees,  # List of Committee objects
            text=data.get('text'),
            type=data.get('type')
        )
    def __str__(self):
        return json.dumps(self.to_json(), indent=2)
    def __repr__(self):
        return f"BillAction(actionCode='{self.actionCode}', committees_count={len(self.committees)})"
    

class Committee:
    def __init__(self, name = None, systemCode = None, url = None):
        self.name = name
        self.systemCode = systemCode
        self.url = url

    def to_json(self) -> dict:
        return {
            'name': self.name,
            'systemCode': self.systemCode,
            'url': self.url
        }
    
    @classmethod
    def from_json(cls, data: dict) -> 'Committee':
        return cls(
            name=data.get('name'),
            systemCode=data.get('systemCode'),
            url=data.get('url')
        )
    
    def __str__(self):
        return json.dumps(self.to_json(), indent=2)
    def __repr__(self):
        return f"Committee(name='{self.name}', code='{self.code}')"