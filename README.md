# GitHub Repository Metadata Service

## Problem Understanding
This service stores GitHub repository metadata fetched from GitHub’s public API.

## Assumptions
- Public GitHub repos only
- No authentication required
- GitHub API availability assumed

## Design Decisions
- PostgreSQL for persistence
- FastAPI async endpoints
- SQLAlchemy ORM

## Data Flow
1. Client sends repo owner/name
2. Service fetches GitHub API
3. Data validated and stored
4. CRUD operations available

## Error Handling
- 404 for missing resources
- 503 for external API failures

## Running the Project
```bash
uvicorn app.main:app --reload
