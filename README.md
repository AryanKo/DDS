# DDI Platform

Knowledge Graph-based Drug-Drug Interaction (DDI) platform monorepo.

## Structure

- `frontend/`: React + TypeScript application with Vite
- `backend/`: FastAPI backend with REST APIs
- `ml/`: Placeholder for future PyTorch Geometric models
- `infra/`: Infrastructure deployment configurations

## Requirements
- Docker and Docker Compose

## Quickstart

1. Copy `.env` if necessary.
2. Run docker-compose:
   ```bash
   docker-compose up --build
   ```
3. Access the services:
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs
   - Neo4j Browser: http://localhost:7474

## Testing

Backend:
```bash
cd backend
pytest
```
