# importing files and resources
from fastapi import FastAPI, HTTPException
from fastapi import Depends
from fastapi import Response
from datetime import datetime, timezone
from typing import Any
from typing import Annotated
from sqlmodel import create_engine
from sqlmodel import SQLModel
from sqlmodel import Session
from contextlib import asynccontextmanager
from sqlmodel import select
from sqlmodel import Field
from pydantic import BaseModel
from typing import Generic, TypeVar

class Campaign(SQLModel, table=True):
    campaign_id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    due_date: datetime | None = Field(default=None, index=True) 
    created_date: datetime = Field(default_factory=lambda:datetime.now(timezone.utc), nullable=True, index=True)

class CampaignCreate(SQLModel):
    name: str
    due_date: datetime | None = None

sqllite_file_name = "database.db"
squlite_url = f"sqlite:///{sqllite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(squlite_url, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

sessionDep = Annotated[Session, Depends(get_session)]

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    with Session(engine) as session:
        if not session.exec(select(Campaign)).first():
            session.add_all([
                Campaign(name="sugar launch", due_date=datetime.now()),
                Campaign(name="cyber monday", due_date=datetime.now())
            ])
        session.commit()
    yield


app = FastAPI(root_path="/api/v1", lifespan=lifespan)

# a simple app made out of FastAPI
# app instance
@app.get("/")

# function
async def root():
    return {"message": "hello world!!"}


T = TypeVar("T")

class Response(BaseModel, Generic[T]): 
    data: T

# app instances for getting campaigns
@app.get("/campaigns", response_model=Response[list[Campaign]])
async def read_campaigns(session: sessionDep):
    data = session.exec(select(Campaign)).all()
    return {"data":data} 


# app instance for getting a single compaigns in copychamp
@app.get("/campaigns/{id}", response_model=Response[Campaign])
async def read_campaign(id: int, session:sessionDep):
    data = session.get(Campaign, id)
    if not data:
        raise HTTPException(status_code=404)
    return {"data": data}


# create operations
# app instances to create campaigns in copychamp
@app.post('/campaigns/create', status_code=201, response_model=Response[Campaign]) 
async def create_campaign(campaign: CampaignCreate, session: sessionDep):
    db_campaign = Campaign.model_validate(campaign)
    session.add(db_campaign)
    session.commit()
    session.refresh(db_campaign)
    return {"data": db_campaign}

# update operations
# app instances to create campaigns in copychamp
@app.put("/campaign/{id}", response_model=Response[Campaign])
async def update_campaign(id: int, campaign: CampaignCreate, session: sessionDep):
        data = session.get(Campaign, id)
        if not data:
            raise HTTPException(status_code=404)
        data.name = campaign.name
        data.due_date = campaign.due_date 
        session.add(data)
        session.commit() 
        session.refresh(data) 
        return {"data": data} 

# delete operation
# app instances to delete campaings in copychamp
@app.delete("/campaign/{id}", status_code=204)
async def delete_campaign(id: int, session: sessionDep):
    data = session.get(Campaign, id)
    if not data:
        raise HTTPException(status_code=404)
    session.delete(data)
    session.commit() 