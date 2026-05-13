from fastapi import APIRouter, Depends
from typing import Dict
from app.db.neo4j_session import get_neo4j

router = APIRouter()

@router.get("/")
def get_drugs():
    return {"message": "Drug API is working"}

@router.get("/interactions/{drug_id}")
def get_drug_interactions(drug_id: str, session=Depends(get_neo4j)):
    # Placeholder for actual Neo4j query
    return {"drug_id": drug_id, "interactions": []}
