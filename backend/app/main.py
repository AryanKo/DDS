from fastapi import FastAPI
from app.api import drugs
from app.db.neo4j_session import neo4j_driver
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="DDI Platform API",
    description="Knowledge Graph-based Drug-Drug Interaction Platform",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(drugs.router, prefix="/api/v1/drugs", tags=["drugs"])

@app.on_event("shutdown")
def shutdown_event():
    neo4j_driver.close()

@app.get("/health")
def health_check():
    return {"status": "healthy"}
