# importing files and resources
from fastapi import FastAPI, HTTPException
import fastapi
from fastapi import Response
from datetime import datetime
from typing import Any
import random 

app = FastAPI(root_path="/api/v1")

# a simple app made out of FastAPI
# app instance
@app.get("/")

# function
async def root():
    return {"message": "hello world!!"}

# array of dictnaries
data : Any = [
    {
        "campaign_id": 1, 
        "name": "Black Friday", 
        "due_date": datetime.now(),
        "created_at": datetime.now()
    }, 
    {
        "campaign_id": 2,
        "name": "Summer Launch", 
        "due_date": datetime.now(),
        "created_at": datetime.now()
    }
]


# data flow (data structure for copychamp)
"""
campaign:
    - campaign_id
    - due_date
    - created_at
    - name

pieces:
    - piece_id
    - campaign_id
    - created_at
    - name
    - content
    - content_type

"""


# read operations
# app instance for campaigns in copychamp
@app.get("/campaigns/instances")
async def read_campaigns():
    return {"campaigns": data} 

# app instance for getting a single compaigns in copychamp
@app.get("/campaigns/{id}")
async def read_campaign(id: int):
    for compaign in data:
        if compaign.get("campaign_id") == id:
             return {"campaigns": id} 
    raise HTTPException(status_code=404)


# create operations
# app instances to create campaigns in copychamp
@app.post('/campaigns/create', status_code=201) 
async def create_campaign(body: dict[str, Any]):

    new : Any = {
    "campaign_id": random.randint(100, 1000),
    "name": body.get("name"), 
    "due_date": body.get("due_date"),
    "created_at": datetime.now()
    }

    data.append(new)
    return {"campaign": new}

# update operations
# app instances to create campaigns in copychamp
@app.put("/campaign/{id}",)
async def update_campaign(id: int, body: dict[str, Any]):
    for index, campaign in enumerate(data):
        if campaign.get("campaign_id") == id:
            updated : Any = {
                "campaign_id": id,
                "name": body.get("name"), 
                "due_date": body.get("due_date"),
                "created_at": campaign.get("created_at")
            }
            data[index] = updated
            return {"campaign": updated}
        
    raise HTTPException(status_code=404) 

# delete operation
# app instances to delete campaings in copychamp
@app.delete("/campaign/{id}",)
async def delete_campaign(id: int):
    for index, campaign in enumerate(data):
        if campaign.get("campaign_id") == id:
            data.pop(index)
            return Response(status_code=204)
        
    raise HTTPException(status_code=404)     