from neo4j import GraphDatabase
from app.core.config import settings

class Neo4jDriver:
    def __init__(self):
        self._driver = GraphDatabase.driver(
            settings.NEO4J_URI, 
            auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
        )
    
    def close(self):
        if self._driver is not None:
            self._driver.close()
            
    def verify_connectivity(self):
        self._driver.verify_connectivity()

    def get_session(self):
        return self._driver.session()

neo4j_driver = Neo4jDriver()

def get_neo4j():
    session = neo4j_driver.get_session()
    try:
        yield session
    finally:
        session.close()
