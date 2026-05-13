from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    POSTGRES_URL: str = "postgresql://postgres:postgres@localhost:5432/ddi"
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "password"
    JWT_SECRET: str = "supersecretjwtkey"

    class Config:
        env_file = ".env"

settings = Settings()
